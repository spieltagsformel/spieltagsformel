"""100-€-Experiment: Regeln der fünf Konten, Abrechnung, Kennzahlen und verschlüsselte Quoten."""
import importlib.util
import os
import tempfile
import unittest

from pipeline import experiment as ex


def spiel(i, ph, pr, pg, tab="heim", com=None, zeit="2027-01-08T19:30:00Z"):
    return {"id": i, "anstoss_utc": zeit, "modell": {"p_heim": ph, "p_remis": pr, "p_gast": pg},
            "vergleich": {"tabellenplatz": tab, "community": com}}


def start():
    return {k: {"stand": 100.0, "pleite_spieltag": None} for k, _, _ in ex.KONTEN}


class TestRegeln(unittest.TestCase):
    def test_a_und_b_setzen_auf_den_favoriten(self):
        s = spiel(1, 0.2, 0.25, 0.55)
        q = {"heim": 4.0, "remis": 3.6, "gast": 1.7}
        self.assertEqual(ex.wunsch("A", s, q, 100.0), ("gast", 10.0))
        self.assertEqual(ex.wunsch("B", s, q, 80.0), ("gast", 4.0))

    def test_c_nur_mit_vorteil_und_viertel_kelly(self):
        s = spiel(1, 0.5, 0.3, 0.2)
        self.assertIsNone(ex.wunsch("C", s, {"heim": 2.0, "remis": 3.3, "gast": 5.0}, 100.0))  # 1,0 / 0,99 / 1,0
        w = ex.wunsch("C", s, {"heim": 2.4, "remis": 3.3, "gast": 5.0}, 100.0)  # 0,5 × 2,4 = 1,2
        kelly = (0.5 * 2.4 - 1) / (2.4 - 1)
        self.assertEqual(w, ("heim", ex.cent(100 * kelly / 4)))

    def test_vergleichskonten(self):
        s = spiel(1, 0.5, 0.3, 0.2, tab="remis", com=None)
        q = {"heim": 2.0, "remis": 3.3, "gast": 5.0}
        self.assertEqual(ex.wunsch("T", s, q, 100.0), ("remis", 10.0))
        self.assertIsNone(ex.wunsch("G", s, q, 100.0))  # keine Community-Wertung → kein Einsatz


class TestAbrechnung(unittest.TestCase):
    def test_spieltag(self):
        paket = {"spiele": [spiel(1, 0.6, 0.25, 0.15, tab="heim", com="gast"), spiel(2, 0.3, 0.3, 0.4, tab="gast")]}
        quoten = {"1": {"heim": 1.8, "remis": 3.8, "gast": 5.0}, "2": {"heim": 2.9, "remis": 3.3, "gast": 2.5}}
        erg = {1: "heim", 2: "remis"}
        a = ex.abrechnen(paket, quoten, erg, start())
        self.assertEqual(a["A"], {"vorher": 100.0, "einsatz": 20.0, "auszahlung": 18.0, "nachher": 98.0,
                                  "einsaetze": 2, "treffer": 1})
        self.assertEqual(a["G"]["einsaetze"], 1)  # nur Spiel 1 hat eine Community-Wertung
        self.assertEqual(a["G"]["nachher"], 90.0)

    def test_ohne_quote_kein_einsatz(self):
        paket = {"spiele": [spiel(1, 0.6, 0.25, 0.15)]}
        a = ex.abrechnen(paket, {}, {1: "heim"}, start())
        self.assertTrue(all(k["einsatz"] == 0 and k["nachher"] == 100.0 for k in a.values()))

    def test_nie_mehr_als_der_kontostand(self):
        paket = {"spiele": [spiel(i, 0.6, 0.25, 0.15) for i in range(1, 10)]}
        quoten = {str(i): {"heim": 1.5, "remis": 4.0, "gast": 6.0} for i in range(1, 10)}
        vorher = start()
        vorher["A"]["stand"] = 25.0
        a = ex.abrechnen(paket, quoten, {i: "gast" for i in range(1, 10)}, vorher)
        self.assertEqual(a["A"]["einsatz"], 25.0)
        self.assertEqual(a["A"]["nachher"], 0.0)

    def test_pleite_und_verlauf(self):
        paket = {"spiele": [spiel(i, 0.6, 0.25, 0.15) for i in range(1, 10)]}
        quoten = {str(i): {"heim": 1.5, "remis": 4.0, "gast": 6.0} for i in range(1, 10)}
        verloren = {i: "gast" for i in range(1, 10)}
        d1 = ex.spieltag_datei("2026-27", 15, paket, quoten, verloren, None, "x")
        self.assertEqual(d1["konten"]["A"]["nachher"], 10.0)
        self.assertIsNone(d1["konten"]["A"]["pleite_spieltag"])
        d2 = ex.spieltag_datei("2026-27", 16, paket, quoten, verloren, d1, "x")
        self.assertEqual(d2["konten"]["A"]["pleite_spieltag"], 16)
        d3 = ex.spieltag_datei("2026-27", 17, paket, quoten, {i: "heim" for i in range(1, 10)}, d2, "x")
        self.assertEqual(d3["konten"]["A"]["einsaetze"], 0)  # pleite setzt nicht mehr
        self.assertEqual([v["spieltag"] for v in d3["konten"]["A"]["verlauf"]], [15, 16, 17])
        self.assertEqual(d3["konten"]["A"]["max_rueckgang"], 1.0)
        self.assertEqual(d3["reel"]["strategien"][0][0], "A · Favoritenfan")
        self.assertNotIn("quote", str(d3).lower().replace("einsatz", ""))  # keine Quoten im öffentlichen Datensatz

    def test_kennzahlen(self):
        k = ex.kennzahlen([110.0, 88.0, 99.0], 60.0)
        self.assertEqual(k["rendite"], -0.01)
        self.assertEqual(k["roi"], round(-1 / 60, 4))
        self.assertEqual(k["max_rueckgang"], 0.2)

    def test_textblock_mit_pflichtangaben(self):
        paket = {"spiele": [spiel(1, 0.6, 0.25, 0.15)]}
        d = ex.spieltag_datei("2026-27", 15, paket, {"1": {"heim": 1.8, "remis": 3.8, "gast": 5.0}}, {1: "heim"}, None, "x")
        t = ex.textblock(d)
        self.assertIn("| A · Favoritenfan | 10,00 € | 1 von 1 | 108,00 € | +8,00 € |", t)
        self.assertIn("rechnerisch", d["hinweis"].lower())


@unittest.skipUnless(importlib.util.find_spec("cryptography"), "cryptography fehlt")
class TestTresor(unittest.TestCase):
    def test_hin_und_zurueck(self):
        from cryptography.fernet import Fernet
        from pipeline import tresor
        schluessel = Fernet.generate_key()
        with tempfile.TemporaryDirectory() as tmp:
            datei = os.path.join(tmp, "q.enc")
            tresor.schreiben(datei, {"1": {"heim": 1.8}}, schluessel)
            with open(datei, "rb") as f:
                self.assertNotIn(b"1.8", f.read())
            self.assertEqual(tresor.lesen(datei, schluessel), {"1": {"heim": 1.8}})
            self.assertEqual(tresor.lesen(os.path.join(tmp, "fehlt.enc"), schluessel), {})

    def test_sammler_bekommt_quoten_paket_nicht(self):
        from pipeline import quoten
        paket = {"spiele": [{"id": 7, "heim": "FC Bayern München", "gast": "SV Werder Bremen",
                             "anstoss_utc": "2030-01-01T15:30:00Z"}], "quellen": [], "hinweise": []}
        ereignis = {"home_team": "Bayern Munich", "away_team": "Werder Bremen", "commence_time": "2030-01-01T15:30:00Z",
                    "bookmakers": [{"markets": [{"key": "h2h", "outcomes": [
                        {"name": "Bayern Munich", "price": 1.5}, {"name": "Werder Bremen", "price": 6.0},
                        {"name": "Draw", "price": 4.5}]}]}]}
        sammler = {}
        quoten.ergaenze_paket(paket, [ereignis], "2029-12-31T10:00:00+00:00", sammler)
        self.assertEqual(sammler["7"]["heim"], 1.5)
        self.assertNotIn("quote_mittel", paket["spiele"][0]["markt"])


if __name__ == "__main__":
    unittest.main()
