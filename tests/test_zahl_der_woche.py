import json
import os
import tempfile
import unittest

from pipeline import zahl_der_woche as z


def zeile(id_, ergebnis, tore, pf, pm=None):
    erg = ("heim", "remis", "gast")
    tipp = erg[max(range(3), key=lambda i: pf[i])]
    out = {"id": id_, "heim": f"Heim{id_}", "gast": f"Gast{id_}", "tore": tore, "ergebnis": ergebnis,
           "formel": {"p": pf, "tipp": tipp, "treffer": tipp == ergebnis, "p_ergebnis": pf[erg.index(ergebnis)]}}
    if pm:
        t = erg[max(range(3), key=lambda i: pm[i])]
        out["markt"] = {"p": pm, "tipp": t, "treffer": t == ergebnis, "p_ergebnis": pm[erg.index(ergebnis)]}
    return out


def bericht(nr, zeilen, rps_f=0.19, rps_m=0.19):
    daneben = min(zeilen, key=lambda x: x["formel"]["p_ergebnis"])
    n = len(zeilen) * nr
    return {"saison": "2026-27", "spieltag": nr, "spiele": zeilen,
            "zusammenfassung": {"daneben": daneben},
            "bilanz_seit_start": {"formel": {"n": n, "rps": rps_f}, "markt": {"n": n, "rps": rps_m}}}


def spieltag(nr):
    return [
        zeile(nr * 10 + 1, "heim", "2:0", [0.70, 0.20, 0.10], [0.72, 0.18, 0.10]),
        zeile(nr * 10 + 2, "gast", "0:3", [0.60, 0.25, 0.15], [0.40, 0.30, 0.30]),
        zeile(nr * 10 + 3, "remis", "1:1", [0.55, 0.27, 0.18], [0.50, 0.28, 0.22]),
        zeile(nr * 10 + 4, "heim", "4:2", [0.45, 0.30, 0.25], [0.46, 0.29, 0.25]),
        zeile(nr * 10 + 5, "remis", "0:0", [0.40, 0.30, 0.30], [0.38, 0.31, 0.31]),
        zeile(nr * 10 + 6, "gast", "1:2", [0.30, 0.30, 0.40], [0.31, 0.29, 0.40]),
    ]


def paket(zeilen, xt=(1.5, 1.0)):
    return {"spiele": [{"id": x["id"], "erwartete_tore": {"heim": xt[0], "gast": xt[1]}} for x in zeilen]}


class ZahlDerWoche(unittest.TestCase):
    def setUp(self):
        self.berichte = [bericht(t, spieltag(t)) for t in (1, 2, 3, 4)]
        self.b = self.berichte[-1]

    def test_drei_kandidaten_mit_quelle_und_rechenweg(self):
        d = z.auswahl(self.b, self.berichte, paket(self.b["spiele"]))
        self.assertEqual(len(d["kandidaten"]), 3)
        for k in d["kandidaten"]:
            self.assertTrue(k["quelle"].startswith("data/"))
            self.assertTrue(k["rechenweg"])
            self.assertTrue(0 <= k["auffaelligkeit"] <= 1)
        self.assertEqual(d["empfehlung"], d["kandidaten"][0]["typ"])
        auff = [k["auffaelligkeit"] for k in d["kandidaten"]]
        self.assertEqual(auff, sorted(auff, reverse=True))

    def test_zahlen_stimmen(self):
        alle = {k["typ"]: k for k in z.kandidaten(self.b, self.berichte, paket(self.b["spiele"]))}
        self.assertEqual(alle["tore"]["werte"]["tore"], 2 + 3 + 2 + 6 + 0 + 3)
        self.assertAlmostEqual(alle["tore"]["werte"]["erwartet"], 6 * 2.5)
        self.assertEqual(alle["daneben"]["zahl"], "15 %")
        self.assertEqual(alle["rps_duell"]["zahl"], "0,190 zu 0,190")
        self.assertEqual(alle["remis_luecke"]["werte"], {**alle["remis_luecke"]["werte"], "getippt": 0, "real": 8, "n": 24})
        self.assertEqual(alle["formel_markt"]["zahl"], "20 Prozentpunkte")
        self.assertIn("der Markt näher dran", alle["formel_markt"]["satz"])

    def test_vorwoche_zaehlt_weniger(self):
        ohne = {k["typ"]: k["auffaelligkeit"] for k in z.kandidaten(self.b, self.berichte, paket(self.b["spiele"]))}
        mit = {k["typ"]: k for k in z.kandidaten(self.b, self.berichte, paket(self.b["spiele"]),
                                                  vorwoche_typ="rps_duell", vorwoche_gezeigt=("rps_duell", "tore"))}
        self.assertAlmostEqual(mit["rps_duell"]["auffaelligkeit"], round(ohne["rps_duell"] * 0.5, 3))
        self.assertAlmostEqual(mit["tore"]["auffaelligkeit"], round(ohne["tore"] * 0.8, 3))
        self.assertIn("hinweis", mit["rps_duell"])

    def test_lauf_schreibt_datei_und_markdown(self):
        with tempfile.TemporaryDirectory() as w:
            os.makedirs(os.path.join(w, "data", "nachberichte", "2026-27"))
            os.makedirs(os.path.join(w, "data", "spieltage", "2026-27"))
            for b in self.berichte:
                with open(os.path.join(w, "data", "nachberichte", "2026-27", f"{b['spieltag']:02d}.json"), "w") as f:
                    json.dump(b, f)
                with open(os.path.join(w, "data", "spieltage", "2026-27", f"{b['spieltag']:02d}.json"), "w") as f:
                    json.dump(paket(b["spiele"]), f)
            z.lauf("2026-27", 3, wurzel=w)
            d = z.lauf("2026-27", 4, wurzel=w)
            self.assertTrue(os.path.exists(os.path.join(w, "data", "zahl-der-woche", "2026-27", "04.json")))
            md = z.als_markdown(d)
            self.assertIn("## Kandidaten „Zahl der Woche“", md)
            self.assertIn("Rechenweg:", md)
            self.assertIn("[AUS DER REDAKTION:", md)

    def test_zu_wenig_daten(self):
        b = bericht(1, spieltag(1)[:2])
        d = z.auswahl(b, [b], {"spiele": []})
        typen = {k["typ"] for k in d["kandidaten"]}
        self.assertNotIn("remis_luecke", typen)
        self.assertNotIn("tore", typen)


if __name__ == "__main__":
    unittest.main()
