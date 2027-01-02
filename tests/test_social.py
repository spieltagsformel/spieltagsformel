"""Social-Posts: Reel-Inhalt, Zahl der Woche und Begleittexte aus echten Daten."""
import importlib.util
import json
import os
import re
import tempfile
import unittest

from grafik import reel, texte

BERICHT = "data/nachberichte/2026-27/14.json"
PAKET = "data/spieltage/2026-27/15.json"
ZDW = "data/zahl-der-woche/2026-27/14.json"
VERBOTEN = re.compile(r"\b(tipp\w*|quoten?|sicher\w*|wette(n)?|gewinn\w*)\b", re.I)


def lade(pfad):
    with open(pfad, encoding="utf-8") as f:
        return json.load(f)


class TestReelInhalt(unittest.TestCase):
    def test_zahlen_aus_dem_nachbericht(self):
        b = lade(BERICHT)
        d = reel.inhalt(b)
        z = b["zusammenfassung"]
        self.assertEqual(d["formel"], (z["formel"]["treffer"], z["formel"]["n"]))
        self.assertEqual(len(d["spiele"]), len(b["spiele"]))
        self.assertEqual(sum(s["richtig"] for s in d["spiele"]), z["formel"]["treffer"])
        self.assertEqual(d["daneben"]["paarung"], "Mainz – Köln")
        self.assertIsNone(d["kontostand"])

    def test_ohne_kontostand_keine_experiment_szene(self):
        namen = [n for n, _, _ in reel.szenen(reel.inhalt(lade(BERICHT)))]
        self.assertNotIn("kontostand", namen)
        mit = reel.szenen(reel.inhalt(lade(BERICHT), {"strategien": [("A", "100,00 €")]}))
        self.assertIn("kontostand", [n for n, _, _ in mit])

    @unittest.skipUnless(importlib.util.find_spec("cairocffi"), "cairocffi fehlt")
    def test_jede_szene_laesst_sich_zeichnen(self):
        reel.schriften_einrichten()
        for name, dauer, f in reel.szenen(reel.inhalt(lade(BERICHT))):
            for t in (0, dauer / 2, dauer - 1 / reel.FPS):
                flaeche = reel._bild(f, t)
                self.assertEqual((flaeche.get_width(), flaeche.get_height()), (reel.W, reel.H))


class TestTexte(unittest.TestCase):
    def alle(self):
        from grafik import zahl
        zdw = lade(ZDW)
        return {"reel": texte.reel(lade(BERICHT)), "vorbericht": texte.vorbericht(lade(PAKET)),
                **{f"zahl-{k['typ']}": texte.zahl(zdw, k) for k in zdw["kandidaten"]},
                "zahl-empfehlung": texte.zahl(zdw, zahl.kandidat(zdw))}

    def test_x_passt_in_280_zeichen(self):
        for name, t in self.alle().items():
            self.assertLessEqual(texte.x_laenge(t["x"]), 280, name)

    def test_keine_wett_sprache(self):
        for name, t in self.alle().items():
            for kanal, s in t.items():
                self.assertIsNone(VERBOTEN.search(s.replace("Wettempfehlung", "")), f"{name}/{kanal}: {s}")

    def test_reel_mit_kontostand_hat_pflichthinweis(self):
        konto = {"strategien": [["A · Favoritenfan", "112,60 €"], ["B · Der Vorsichtige", "106,30 €"], ["C · Value-Jäger", "87,89 €"]]}
        for nr in range(15, 35):
            x = texte.reel({**lade(BERICHT), "spieltag": nr}, konto)["x"]
            self.assertIn("?", x, nr)
            self.assertIn("18+", x, nr)
            self.assertLessEqual(texte.x_laenge(x), 280, nr)
        t = texte.reel(lade(BERICHT), konto)
        self.assertIn("18+ · Glücksspiel kann süchtig machen", t["instagram"])
        self.assertIn("112,60 €", t["instagram"])
        self.assertIn("18+", t["x"])
        self.assertIn("?", t["x"])
        self.assertLessEqual(texte.x_laenge(t["x"]), 280)

    def saison(self):
        """Dieselben Daten, als lägen sie an zehn verschiedenen Spieltagen."""
        for nr in range(15, 25):
            zdw = {**lade(ZDW), "spieltag": nr}
            yield nr, {"reel": texte.reel({**lade(BERICHT), "spieltag": nr}),
                       "vorbericht": texte.vorbericht({**lade(PAKET), "spieltag": nr}),
                       **{f"zahl-{k['typ']}": texte.zahl(zdw, k) for k in zdw["kandidaten"]}}

    def test_jede_variante_haelt_die_regeln(self):
        for nr, alle in self.saison():
            for name, t in alle.items():
                self.assertLessEqual(texte.x_laenge(t["x"]), 280, (nr, name))
                self.assertIn("spieltagsformel.de", t["x"], (nr, name))
                self.assertIn("Link im Profil", t["instagram"], (nr, name))
                for s in t.values():
                    self.assertIn("?", s, (nr, name))
                    self.assertLessEqual(s.count("!"), 1, (nr, name))
                    self.assertIsNone(VERBOTEN.search(s.replace("Wettempfehlung", "")), (nr, name, s))

    def test_abwechslung_von_woche_zu_woche(self):
        """Aus STIL.md: kein Satz steht zwei Wochen in Folge da (außer Zahlen-, Pflicht- und Tag-Zeilen)."""
        fest = ("Richtig heißt", "Wahrscheinlichkeiten, keine", "#", "Alle Spiele des")
        vorher = None
        for nr, alle in self.saison():
            saetze = {name: {z for z in t["instagram"].split("\n\n") if not z.startswith(fest)}
                      for name, t in alle.items() if name in ("reel", "vorbericht")}
            if vorher:
                for name in saetze:
                    self.assertFalse(saetze[name] & vorher[name], (nr, name))
            vorher = saetze

    def test_reel_und_zahl_laden_verschieden_ein(self):
        for nr in range(15, 25):
            self.assertNotEqual(texte._einladung(nr), texte._einladung(nr + 2))

    def test_frage_passt_zum_ergebnis(self):
        d = {"heim": "RB Leipzig", "gast": "Borussia Dortmund", "ergebnis": "heim"}
        for nr in range(4):
            self.assertIn("Leipzig", texte._frage(d, nr))
            self.assertIn("Dortmund", texte._frage({**d, "ergebnis": "gast"}, nr))
            self.assertNotIn("Leipzig", texte._frage({**d, "ergebnis": "remis"}, nr))

    def test_link_und_einordnung(self):
        for name, t in self.alle().items():
            self.assertIn("spieltagsformel.de", t["x"], name)
            self.assertIn("Link im Profil", t["instagram"], name)
        self.assertIn("keine Wettempfehlung", texte.vorbericht(lade(PAKET))["instagram"])


@unittest.skipUnless(importlib.util.find_spec("matplotlib"), "matplotlib fehlt")
class TestZahlGrafik(unittest.TestCase):
    def test_alle_kandidaten_zeichnen(self):
        from grafik import zahl
        zdw = lade(ZDW)
        with tempfile.TemporaryDirectory() as tmp:
            for k in zdw["kandidaten"]:
                pfad = zahl.zeichne(zdw, k["typ"], pfad=os.path.join(tmp, f"{k['typ']}.png"))
                self.assertTrue(os.path.getsize(pfad) > 10_000)

    def test_unbekannter_typ(self):
        from grafik import zahl
        with self.assertRaises(ValueError):
            zahl.kandidat(lade(ZDW), "gibt_es_nicht")


if __name__ == "__main__":
    unittest.main()
