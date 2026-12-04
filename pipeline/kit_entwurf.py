"""Newsletter „Nachspielzeit“ als ENTWURF in Kit anlegen (nie versenden).

Aufruf (in GitHub Actions, Schlüssel als Secret KIT_API_KEY):
    python -m pipeline.kit_entwurf entwuerfe/newsletter/nachspielzeit-2026-12-09.md
    python -m pipeline.kit_entwurf --test        # kleiner Testentwurf

Die Datei beginnt mit Front-Matter:
    ---
    betreff: "…"          (höchstens 60 Zeichen)
    vorschau: "…"         (Vorschautext, höchstens 120 Zeichen)
    ---
Der Rumpf ist Markdown. send_at bleibt leer → Kit speichert einen Entwurf; gesendet wird nur von Hand in Kit.
"""
import json
import os
import sys
import urllib.error
import urllib.request

from .html_export import front_matter, md_zu_html

API = "https://api.kit.com/v4/broadcasts"


def nutzlast(betreff, vorschau, html, beschreibung):
    return {
        "subject": betreff,
        "preview_text": vorschau,
        "description": beschreibung,
        "content": html,
        "public": False,
        "published_at": None,
        "send_at": None,              # None = Entwurf, NICHT senden
        "email_address": None,        # Standard-Absender des Kontos
        "subscriber_filter": [],      # leer = alle Abonnenten (Kit-Standard); Empfänger vor dem Senden in Kit prüfen
    }


def aus_datei(pfad):
    with open(pfad, encoding="utf-8") as f:
        text = f.read()
    felder, _ = front_matter(text)
    betreff = felder.get("betreff", "").strip()
    vorschau = felder.get("vorschau", "").strip()
    if not betreff or not vorschau:
        raise SystemExit(f"{pfad}: Front-Matter braucht „betreff“ und „vorschau“.")
    if len(betreff) > 60 or len(vorschau) > 120:
        raise SystemExit(f"{pfad}: Betreff max. 60, Vorschau max. 120 Zeichen.")
    name = os.path.basename(pfad).removesuffix(".md")
    return nutzlast(betreff, vorschau, md_zu_html(text, ohne_h1=True), f"Autopilot-Entwurf {name}")


def test_nutzlast():
    html = ("<p>Testentwurf der Spieltagsformel. Er prüft nur, ob der Autopilot Entwürfe in Kit anlegen kann.</p>"
            "<p><strong>Bitte nicht senden</strong> – einfach löschen.</p>")
    return nutzlast("Test: Autopilot-Entwurf – bitte nicht senden", "Nur ein technischer Test.", html, "Autopilot-Test")


def senden(daten, schluessel):
    anfrage = urllib.request.Request(API, data=json.dumps(daten).encode(), method="POST",
                                     headers={"X-Kit-Api-Key": schluessel, "Content-Type": "application/json",
                                              "Accept": "application/json", "User-Agent": "spieltagsformel-autopilot"})
    with urllib.request.urlopen(anfrage, timeout=30) as r:
        return json.load(r)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    schluessel = os.environ.get("KIT_API_KEY", "").strip()
    if not schluessel:
        raise SystemExit("KIT_API_KEY fehlt (GitHub-Secret anlegen).")
    daten = test_nutzlast() if "--test" in argv else aus_datei(argv[0])
    try:
        antwort = senden(daten, schluessel)
    except urllib.error.HTTPError as e:
        text = e.read().decode(errors="replace")[:500]
        if e.code == 422 and daten.get("subscriber_filter") == []:
            daten.pop("subscriber_filter")          # manche Konten lehnen eine leere Liste ab
            antwort = senden(daten, schluessel)
        else:
            raise SystemExit(f"Kit antwortet {e.code}: {text}")
    b = antwort.get("broadcast", {})
    if b.get("send_at"):
        raise SystemExit("Abbruch: Kit meldet einen Versandzeitpunkt – das darf nicht sein. Bitte in Kit prüfen.")
    zeile = f"Kit-Entwurf angelegt: #{b.get('id')} · Status {b.get('status')} · Betreff „{b.get('subject')}“"
    print(zeile)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(f"### {zeile}\n\nÖffnen: https://app.kit.com/campaigns – Entwurf lesen, Empfänger prüfen, dann von Hand senden.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
