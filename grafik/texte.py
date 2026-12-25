"""Begleittexte für die drei wöchentlichen Social-Posts (Instagram und X).

Alle Zahlen kommen aus denselben Dateien wie die Grafiken. Keine Wett-Sprache
(„Tipp“, „Quote“, „sicher“); das prüft auch der Test.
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


def reel(bericht, konto=None):
    z = bericht["zusammenfassung"]
    f, m = z["formel"], z.get("markt")
    tag = bericht["spieltag"]
    kopf = f"{f['treffer']} von {f['n']}: So oft lag die Formel am {tag}. Spieltag richtig."
    markt = f" Der Markt kam auf {m['treffer']}." if m else ""
    d = z.get("daneben")
    daneben = ""
    if d and d.get("formel") and not d["formel"]["treffer"]:
        daneben = (f"Am weitesten daneben: {kurz(d['heim'])} – {kurz(d['gast'])} ({d['tore']}). "
                   f"{WORT[d['ergebnis']]} hatte die Formel nur bei {_pz(d['formel']['p_ergebnis'])}.")
    stand = ""
    if konto:
        stand = ("Kontostand im 100-€-Experiment: " + ", ".join(f"{n} {w}" for n, w in konto["strategien"]) + ".\n\n")
    ig = (f"{kopf}{markt}\n\n" + (f"{daneben}\n\n" if daneben else "") + stand +
          "Richtig heißt: Der wahrscheinlichste Ausgang der Formel ist eingetreten. "
          "Die ganze Abrechnung mit allen Zahlen: Link im Profil.\n\n" + (f"{PFLICHT}\n\n" if konto else "") + TAGS)
    schluss = (f"Ganze Abrechnung: {URL}" + ("\n\nIm Video auch der Kontostand unseres Rechenexperiments (kein echtes Geld, 18+)."
                                             if konto else ""))
    x = f"{kopf}{markt}\n\n" + (f"{daneben}\n\n" if daneben else "") + schluss
    if x_laenge(x) > X_GRENZE:
        x = f"{kopf}{markt}\n\n{schluss}"
    return {"instagram": ig, "x": x}


def zahl(zdw, k):
    satz = k["satz"]
    ig = (f"{k['zahl']} – {satz}\n\nJeden Mittwoch eine Zahl aus dem Spieltag, mit Rechenweg. "
          f"Mehr davon im Newsletter „Nachspielzeit“: Link im Profil.\n\n{TAGS}")
    x = f"Die Zahl der Woche: {k['zahl']} – {satz}\n\n{URL}"
    if x_laenge(x) > X_GRENZE:
        x = f"Die Zahl der Woche: {k['zahl']}.\n\n{URL}"
    return {"instagram": ig, "x": x}


def als_datei(texte, pfad):
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(f"## Instagram\n\n{texte['instagram']}\n\n## X ({x_laenge(texte['x'])}/{X_GRENZE} Zeichen)\n\n{texte['x']}\n")
    return pfad
