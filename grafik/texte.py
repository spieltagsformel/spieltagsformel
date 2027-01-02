"""Begleittexte für die drei wöchentlichen Social-Posts (Instagram und X).

Alle Zahlen kommen aus denselben Dateien wie die Grafiken. Keine Wett-Sprache
(„Tipp“, „Quote“, „sicher“); das prüft auch der Test.
Schreibstil von Reel und Zahl der Woche: STIL.md.
"""
import re

from .namen import kurz
from .spieltag import aussage

URL = "spieltagsformel.de"
TAGS = "#Bundesliga #Fußball #Statistik #Datenanalyse #Spieltagsformel"
WORT = {"heim": "Heimsieg", "remis": "Remis", "gast": "Auswärtssieg"}
X_GRENZE = 280


def x_laenge(text):
    """Zeichen wie X sie zählt: jeder Link zählt 23 Zeichen."""
    return len(re.sub(r"(https?://)?spieltagsformel\.de\S*", "x" * 23, text))


def _pz(p):
    return f"{round(p * 100)} %"


def vorbericht(paket):
    titel, unter = aussage(paket)
    ig = (f"{titel}.\n\n{unter}\n\n"
          f"Alle {len(paket['spiele'])} Spiele des {paket['spieltag']}. Spieltags mit Wahrscheinlichkeiten, "
          f"Form und Marktvergleich: Link im Profil.\n\n"
          f"Wahrscheinlichkeiten, keine Wettempfehlung.\n\n{TAGS}")
    x = f"{titel}.\n\n{unter}\n\nAlle Spiele des {paket['spieltag']}. Spieltags: {URL}"
    return {"instagram": ig, "x": x}


PFLICHT = "Rechnerisches Experiment, kein echtes Geld · 18+ · Glücksspiel kann süchtig machen · check-dein-spiel.de"


def _erster_passender(*varianten):
    """Die erste Fassung, die in einen X-Post passt (von ausführlich nach kurz)."""
    for v in varianten:
        if x_laenge(v) <= X_GRENZE:
            return v
    return varianten[-1]


def _frage(d):
    """Offene Frage an die Community zur größten Fehlprognose (STIL.md, Regel 2)."""
    if not d:
        return "Wie viele hättet ihr richtig gehabt?"
    if d["ergebnis"] == "remis":
        return "Hättet ihr das Remis kommen sehen?"
    return f"Hättet ihr {kurz(d[d['ergebnis']])} den Sieg zugetraut?"


def reel(bericht, konto=None):
    z = bericht["zusammenfassung"]
    f, m = z["formel"], z.get("markt")
    tag = bericht["spieltag"]
    kopf = f"{f['treffer']} von {f['n']}: So oft lag die Formel am {tag}. Spieltag richtig."
    markt = f" Der Markt kam auf {m['treffer']}." if m else ""
    d = z.get("daneben")
    if not (d and d.get("formel") and not d["formel"]["treffer"]):
        d = None
    daneben = ""
    if d:
        daneben = (f"Am weitesten daneben: {kurz(d['heim'])} – {kurz(d['gast'])} ({d['tore']}). "
                   f"{WORT[d['ergebnis']]} hatte die Formel nur bei {_pz(d['formel']['p_ergebnis'])}.")
    frage = _frage(d)
    stand = ""
    if konto:
        stand = "Kontostand im 100-€-Experiment: " + ", ".join(f"{n} {w}" for n, w in konto["strategien"]) + "."
    ig = "\n\n".join(t for t in (
        f"{kopf}{markt}", f"{daneben} {frage}".strip(), stand,
        "Richtig heißt: Der wahrscheinlichste Ausgang der Formel ist eingetreten.",
        "Du willst die ganze Abrechnung mit allen Zahlen lesen? Link im Profil.",
        PFLICHT if konto else "", TAGS) if t)
    schluss = f"Erfahre mehr unter: {URL}"
    if konto:
        schluss += "\n\nIm Video auch der Kontostand unseres Rechenexperiments (kein echtes Geld, 18+)."
    x = _erster_passender(
        "\n\n".join((f"{kopf}{markt}", f"{daneben} {frage}".strip(), schluss)),
        f"{kopf}{markt} {_frage(None)}\n\n{schluss}",
        f"{kopf}{markt}\n\n{schluss}")
    return {"instagram": ig, "x": x}


def zahl(zdw, k):
    satz = k["satz"][0].upper() + k["satz"][1:]
    hook, frage = f"{k['zahl']}!", "Hättet ihr das gedacht?"
    ig = (f"{hook}\n\n{satz} {frage}\n\nJeden Mittwoch eine Zahl aus dem Spieltag, mit Rechenweg. "
          f"Du willst mehr davon? Hol dir unseren kostenlosen Newsletter „Nachspielzeit“: Link im Profil.\n\n{TAGS}")
    schluss = f"Erfahre mehr unter: {URL}"
    x = _erster_passender(f"{hook}\n\n{satz} {frage}\n\n{schluss}", f"{hook}\n\n{satz}\n\n{schluss}",
                          f"Die Zahl der Woche: {hook}\n\n{schluss}")
    return {"instagram": ig, "x": x}


def als_datei(texte, pfad):
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(f"## Instagram\n\n{texte['instagram']}\n\n## X ({x_laenge(texte['x'])}/{X_GRENZE} Zeichen)\n\n{texte['x']}\n")
    return pfad
