import json
import os
import tempfile
import unittest

from pipeline import qualitaet

FUSS = "*Rein rechnerische Wahrscheinlichkeiten · keine Wettempfehlung · 18+ · Glücksspiel kann süchtig machen · Hilfe: check-dein-spiel.de*"


class Qualitaet(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.w = self.tmp.name
        os.makedirs(os.path.join(self.w, "entwuerfe", "redaktion"))
        os.makedirs(os.path.join(self.w, "website", "src", "pages"))
        os.makedirs(os.path.join(self.w, "data", "spieltage", "2026-27"))
        paket = {"saison": "2026-27", "spieltag": 11, "spiele": [
            {"modell": {"p_heim": 0.5, "p_remis": 0.27, "p_gast": 0.23}, "markt": {"p_heim": 0.55, "p_remis": 0.25, "p_gast": 0.2}}]}
        with open(os.path.join(self.w, "data", "spieltage", "2026-27", "11.json"), "w", encoding="utf-8") as f:
            json.dump(paket, f)

    def tearDown(self):
        self.tmp.cleanup()

    def pruefe(self, rel, text):
        with open(os.path.join(self.w, rel), "w", encoding="utf-8") as f:
            f.write(text)
        return [b for b in qualitaet.pruefe_datei(rel, self.w) if b.fehler]

    def vb(self, text):
        return self.pruefe("entwuerfe/redaktion/vorbericht-2026-27-11.md", text + "\n\n" + FUSS + "\n")

    def test_sauberer_text(self):
        self.assertEqual(self.vb("Die Formel sieht 50 % für den Heimsieg, der Markt 55 %."), [])

    def test_buchmacher(self):
        self.assertTrue(self.vb("Bei Tipico steht das Spiel anders."))

    def test_wett_link(self):
        self.assertTrue(self.vb("Mehr unter https://www.sportwetten-vergleich.example/heute"))

    def test_versprechen(self):
        self.assertTrue(self.vb("Das ist der sichere Tipp des Wochenendes."))
        self.assertTrue(self.vb("Unser Tipp des Tages: Heimsieg."))

    def test_verneinung_erlaubt(self):
        self.assertEqual(self.vb("Hier gibt es keine Wett-Tipps, nur Wahrscheinlichkeiten."), [])
        self.assertEqual(self.pruefe("website/src/pages/newsletter.astro",
                                     "<h2>Was nicht drinsteht</h2>\n<p>Wett-Tipps und Gewinnversprechen.</p>"), [])

    def test_trefferquote_kein_alarm(self):
        self.assertEqual(self.vb("Die Trefferquote der Formel liegt bei 50 %."), [])

    def test_pflichthinweis_fehlt(self):
        self.assertTrue(self.pruefe("entwuerfe/redaktion/vorbericht-2026-27-11.md", "Die Formel sagt 50 %.\n"))

    def test_social_ohne_experiment_braucht_keinen_hinweis(self):
        self.assertEqual(self.pruefe("entwuerfe/redaktion/social-vorbericht-2026-27-11.md", "Die Formel sagt 50 %.\n"), [])

    def test_social_mit_kontostand_braucht_hinweis(self):
        self.assertTrue(self.pruefe("entwuerfe/redaktion/social-nachbericht-2026-27-11.md", "Kontostand: 104 €\n"))

    def test_erfundene_zahl(self):
        fehler = self.vb("Die Formel sieht 61 % für den Heimsieg.")
        self.assertTrue(any("61 %" in b.text for b in fehler))

    def test_platzhalter_auf_website(self):
        self.assertTrue(self.pruefe("website/src/pages/modell.astro", "<p>[AUS DER REDAKTION: Text]</p>"))

    def test_platzhalter_im_entwurf_nur_hinweis(self):
        self.assertEqual(self.vb("[PRÜFEN: Sender]"), [])


if __name__ == "__main__":
    unittest.main()


class TestNewsletterUndExport(unittest.TestCase):
    """Seit 30.11.2026: Newsletter-Entwürfe für Kit und HTML-Export für Google Docs."""

    def test_newsletter_braucht_hinweis_nur_beim_experiment(self):
        import tempfile
        from pipeline.qualitaet import pruefe_datei
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "entwuerfe", "newsletter"))
            p = os.path.join(d, "entwuerfe", "newsletter", "nachspielzeit-2026-27-11.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("---\nbetreff: Test\nvorschau: Test\n---\nDer Kontostand im 100-€-Experiment.\n")
            fehler = [b for b in pruefe_datei(p, wurzel=d) if b.fehler]
            self.assertTrue(any("Pflichthinweis" in b.text for b in fehler))
            with open(p, "w", encoding="utf-8") as f:
                f.write("---\nbetreff: Test\nvorschau: Test\n---\nDie Zahl der Woche.\n")
            self.assertFalse([b for b in pruefe_datei(p, wurzel=d) if b.fehler])

    def test_html_export_ohne_front_matter_und_kommentare(self):
        from pipeline.html_export import md_zu_html, front_matter
        text = "---\nbetreff: \"Hallo\"\nvorschau: Kurz\n---\n<!-- intern -->\n# Titel\n\n| a | b |\n|---|---|\n| 1 | 2 |\n"
        self.assertEqual(front_matter(text)[0]["betreff"], "Hallo")
        html = md_zu_html(text, ohne_h1=True)
        self.assertNotIn("intern", html)
        self.assertNotIn("<h1>", html)
        self.assertIn("<table>", html)

    def test_kit_nutzlast_ist_immer_entwurf(self):
        from pipeline.kit_entwurf import test_nutzlast
        n = test_nutzlast()
        self.assertIsNone(n["send_at"])
        self.assertFalse(n["public"])


class TestRatgeberOhneExperiment(unittest.TestCase):
    def test_ratgeber_braucht_keinen_hinweis(self):
        import tempfile, os
        from pipeline import qualitaet
        with tempfile.TemporaryDirectory() as w:
            d = os.path.join(w, "entwuerfe", "redaktion")
            os.makedirs(d)
            p = os.path.join(d, "ratgeber-test.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("# Ratgeber\n\nWOW kostet 29,99 € im Monat.\n")
            self.assertFalse([b for b in qualitaet.pruefe_datei(p) if "Pflichthinweis" in b.text])
            with open(p, "a", encoding="utf-8") as f:
                f.write("\nDazu läuft das 100-€-Experiment.\n")
            self.assertTrue([b for b in qualitaet.pruefe_datei(p) if "Pflichthinweis" in b.text])
