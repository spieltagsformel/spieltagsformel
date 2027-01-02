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
        t = texte.reel(lade(BERICHT), konto)
        self.assertIn("18+ · Glücksspiel kann süchtig machen", t["instagram"])
        self.assertIn("112,60 €", t["instagram"])
        self.assertIn("18+", t["x"])
        self.assertIn("hättet ihr", t["x"])
        self.assertLessEqual(texte.x_laenge(t["x"]), 280)

    def test_stil_frage_und_einladung(self):
        """STIL.md: eine Frage an die Community, höchstens ein Ausrufezeichen, klare Einladung."""
        for name, t in self.alle().items():
            if name == "vorbericht":
                continue
            self.assertIn("Hättet ihr", t["instagram"], name)
            self.assertIn("Erfahre mehr unter: spieltagsformel.de", t["x"], name)
            for s in t.values():
                self.assertLessEqual(s.count("!"), 1, name)

    def test_frage_passt_zum_ergebnis(self):
        d = {"heim": "RB Leipzig", "gast": "Borussia Dortmund", "ergebnis": "heim"}
        self.assertEqual(texte._frage(d), "Hättet ihr Leipzig den Sieg zugetraut?")
        self.assertEqual(texte._frage({**d, "ergebnis": "gast"}), "Hättet ihr Dortmund den Sieg zugetraut?")
        self.assertIn("Remis", texte._frage({**d, "ergebnis": "remis"}))
        self.assertIn("Wie viele", texte._frage(None))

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
