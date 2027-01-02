import os
import tempfile
import unittest

from pipeline import qualitaet
from pipeline.veroeffentlichen import NichtFreigegeben, bereinigen, veroeffentlichen

# So liefert Google Drive ein Doc: fette Überschriften, keine Leerzeilen, maskierte Klammern
DOC = """**Zum Prüfen**
  - **Offene Stellen:** 1 \\[PRÜFEN\\] im Text
# **Ein klarer Favorit und ein offenes Spiel**
*Vorbericht zum 40. Spieltag 2026/27*
Die Formel rechnet an diesem Wochenende mit einem klaren Favoriten.
## **Auf einen Blick**
  - Erster Punkt
  - Zweiter Punkt
Danach folgt Text.
*18+ · Glücksspiel kann süchtig machen · Hilfe: check-dein-spiel.de*
Mehr: spieltagsformel.de/newsletter
-----
# **Social-Paket**
Hook: nur für Social
"""


class Veroeffentlichen(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.w = self.tmp.name

    def los(self, text, **kw):
        return veroeffentlichen("vorbericht", "2026-27", 40, text, wurzel=self.w, heute=kw.get("heute", "2027-01-07"))

    def lies(self, rel):
        with open(os.path.join(self.w, rel), encoding="utf-8") as f:
            return f.read()

    def test_nur_der_bericht(self):
        titel, rumpf = bereinigen(DOC)
        self.assertEqual(titel, "Ein klarer Favorit und ein offenes Spiel")
        for weg in ("Zum Prüfen", "Social", "Hook", "-----"):
            self.assertNotIn(weg, rumpf)
        self.assertIn("\n## Auf einen Blick\n\n- Erster Punkt\n- Zweiter Punkt\n\nDanach folgt Text.\n", rumpf)
        self.assertIn("(https://spieltagsformel.de/newsletter)", rumpf)

    def test_schreibt_datei(self):
        rel = self.los(DOC)
        self.assertEqual(rel, "website/src/berichte/vorbericht-2026-27-40.md")
        self.assertIn('veroeffentlicht: "2027-01-07"', self.lies(rel))

    def test_korrektur_behaelt_erstes_datum(self):
        self.los(DOC)
        t = self.lies(self.los(DOC.replace("Danach", "Dann"), heute="2027-01-08"))
        self.assertIn('veroeffentlicht: "2027-01-07"', t)
        self.assertIn('geaendert: "2027-01-08"', t)

    def test_offene_stelle_sperrt(self):
        for stelle in ("\\[PRÜFEN: Sender\\]", "[AUS DER REDAKTION: Satz]"):
            with self.assertRaises(NichtFreigegeben):
                self.los(DOC.replace("Danach folgt Text.", stelle))
        self.assertFalse(os.path.exists(os.path.join(self.w, "website/src/berichte/vorbericht-2026-27-40.md")))

    def test_pflichthinweis_und_wettsprache_sperren(self):
        with self.assertRaises(NichtFreigegeben):
            self.los(DOC.replace("18+ ·", ""))
        self.los(DOC)
        vorher = self.lies("website/src/berichte/vorbericht-2026-27-40.md")
        with self.assertRaises(NichtFreigegeben):
            self.los(DOC.replace("Danach folgt Text.", "Das ist ein sicherer Tipp."))
        self.assertEqual(self.lies("website/src/berichte/vorbericht-2026-27-40.md"), vorher)

    def test_echte_berichte_ohne_fehler(self):
        for d in qualitaet.alle_dateien("."):
            if d.startswith("website/src/berichte/"):
                self.assertEqual([b.text for b in qualitaet.pruefe_datei(d) if b.fehler], [])


if __name__ == "__main__":
    unittest.main()
