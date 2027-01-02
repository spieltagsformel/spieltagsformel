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


def _wahl(nr, *varianten):
    """Wechselt mit dem Spieltag durch die Formulierungen (STIL.md: Abwechslung geht vor Baustein)."""
    return varianten[nr % len(varianten)]


def _einladung(nr):
    """Einladung zur Website für X."""
    return _wahl(nr, f"Erfahre mehr unter: {URL}", f"Alle Zahlen dazu findest du auf {URL}",
                 f"Neugierig, wie das zustande kommt? {URL}", f"Die Details liest du hier: {URL}",
                 f"Schau dir die Rechnung an: {URL}")


def vorbericht(paket):
    nr, n = paket["spieltag"], len(paket["spiele"])
    titel, unter = aussage(paket)
    frage = _wahl(nr, "Seht ihr das auch so?", "Welches Ergebnis habt ihr im Kopf?", "Bei welchem Spiel haltet ihr dagegen?",
                  "Auf welches Spiel freut ihr euch am meisten?", "Wo liegt die Formel diesmal daneben?")
    alle = _wahl(nr, f"Alle {n} Spiele des {nr}. Spieltags mit Wahrscheinlichkeiten, Form und Marktvergleich: Link im Profil.",
                 f"Du willst alle {n} Spiele im Detail sehen? Link im Profil.",
                 f"Was die Formel zu den anderen Spielen sagt und wo der Markt widerspricht: Link im Profil.",
                 f"Den ganzen Vorbericht zum {nr}. Spieltag findest du über den Link im Profil.")
    ig = f"{titel}.\n\n{unter} {frage}\n\n{alle}\n\nWahrscheinlichkeiten, keine Wettempfehlung.\n\n{TAGS}"
    schluss = f"Alle Spiele des {nr}. Spieltags: {URL}"
    x = _erster_passender(f"{titel}.\n\n{unter} {frage}\n\n{schluss}", f"{titel}.\n\n{unter}\n\n{schluss}")
    return {"instagram": ig, "x": x}


PFLICHT = "Rechnerisches Experiment, kein echtes Geld · 18+ · Glücksspiel kann süchtig machen · check-dein-spiel.de"


def _erster_passender(*varianten):
    """Die erste Fassung, die in einen X-Post passt (von ausführlich nach kurz)."""
    for v in varianten:
        if x_laenge(v) <= X_GRENZE:
            return v
    return varianten[-1]


def _frage(d, nr=0):
    """Offene Frage an die Community zur größten Fehlprognose (STIL.md, Regel 2)."""
    if not d:
        return _wahl(nr, "Wie viele hättet ihr richtig gehabt?", "Wart ihr besser?", "Wer von euch hatte mehr?",
                     "Hättet ihr das geschafft?")
    if d["ergebnis"] == "remis":
        return _wahl(nr, "Hättet ihr das Remis kommen sehen?", "Wer von euch hatte hier ein Unentschieden im Kopf?",
                     "Lag das Remis für euch in der Luft?", "Hat euch die Punkteteilung überrascht?")
    team = kurz(d[d["ergebnis"]])
    return _wahl(nr, f"Hättet ihr {team} den Sieg zugetraut?", f"Wer von euch hatte {team} vorn?",
                 f"Hat euch der Sieg von {team} überrascht?", f"Habt ihr an {team} geglaubt?")


def reel(bericht, konto=None):
    z = bericht["zusammenfassung"]
    f, m = z["formel"], z.get("markt")
    nr = bericht["spieltag"]
    t, n = f["treffer"], f["n"]
    kopf = _wahl(nr, f"{t} von {n} Spielen richtig: Das ist die Bilanz der Formel am {nr}. Spieltag.",
                 f"Der {nr}. Spieltag ist abgerechnet: {t} von {n} Spielen richtig.",
                 f"{t} von {n}: So oft lag die Formel am {nr}. Spieltag richtig.",
                 f"Wie gut war die Formel am {nr}. Spieltag? {t} von {n} richtig.",
                 f"{n} Spiele, {t} davon richtig eingeschätzt: der {nr}. Spieltag aus Sicht der Formel.")
    markt = (" " + _wahl(nr, f"Der Markt schaffte {m['treffer']}.", f"Der Markt kommt auf {m['treffer']}.",
                         f"Beim Markt waren es {m['treffer']}.")) if m else ""
    d = z.get("daneben")
    if not (d and d.get("formel") and not d["formel"]["treffer"]):
        d = None
    daneben = ""
    if d:
        spiel, p = f"{kurz(d['heim'])} – {kurz(d['gast'])} ({d['tore']})", _pz(d["formel"]["p_ergebnis"])
        wort = WORT[d["ergebnis"]]
        daneben = _wahl(nr, f"Der größte Irrtum: {spiel}. Für {wort} standen nur {p} auf dem Zettel.",
                        f"Am weitesten daneben lag die Formel bei {spiel}: {wort} sah sie nur bei {p}.",
                        f"Am weitesten daneben: {spiel}. {wort} hatte die Formel nur bei {p}.",
                        f"Überrascht hat die Formel {spiel}. Dem Ausgang {wort} gab sie nur {p}.")
    frage = _frage(d, nr)
    stand = ""
    if konto:
        stand = "Kontostand im 100-€-Experiment: " + ", ".join(f"{a} {w}" for a, w in konto["strategien"]) + "."
    mehr = _wahl(nr, "Du willst die ganze Abrechnung mit allen Zahlen lesen? Link im Profil.",
                 "Die komplette Abrechnung, Spiel für Spiel: Link im Profil.",
                 "Warum das so kam, liest du im Nachbericht. Link im Profil.",
                 "Alle Spiele und der Vergleich mit dem Markt: Link im Profil.")
    ig = "\n\n".join(x for x in (
        f"{kopf}{markt}", f"{daneben} {frage}".strip(), stand,
        "Richtig heißt: Der wahrscheinlichste Ausgang der Formel ist eingetreten.", mehr,
        PFLICHT if konto else "", TAGS) if x)
    schluss = _einladung(nr)
    if konto:
        schluss += "\n\nIm Video auch der Kontostand unseres Rechenexperiments (kein echtes Geld, 18+)."
    x = _erster_passender(
        "\n\n".join((f"{kopf}{markt}", f"{daneben} {frage}".strip(), schluss)),
        f"{kopf}{markt} {_frage(None, nr)}\n\n{schluss}",
        f"{kopf}{markt}\n\n{schluss}")
    return {"instagram": ig, "x": x}


def zahl(zdw, k):
    nr = zdw["spieltag"]
    satz = k["satz"][0].upper() + k["satz"][1:]
    hook = f"{k['zahl']}!"
    frage = _wahl(nr, "Hättet ihr das gedacht?", "Überrascht euch das?", "Was sagt ihr dazu?", "Hattet ihr das auf dem Schirm?",
                  "Zufall oder Muster?")
    mehr = _wahl(nr, "Du willst mehr davon? Hol dir unseren kostenlosen Newsletter „Nachspielzeit“: Link im Profil.",
                 "Jeden Mittwoch rechnen wir eine Zahl vor. Im Newsletter „Nachspielzeit“ liest du mehr dazu: Link im Profil.",
                 "So eine Zahl bekommst du jede Woche auch per Mail, kostenlos in der „Nachspielzeit“: Link im Profil.",
                 "Wie wir darauf kommen, steht im Bild. Noch mehr Zahlen gibt es im Newsletter „Nachspielzeit“: Link im Profil.")
    ig = f"{hook}\n\n{satz} {frage}\n\n{mehr}\n\n{TAGS}"
    schluss = _einladung(nr + 2)  # versetzt, damit Reel und Zahl derselben Woche verschieden einladen
    x = _erster_passender(f"{hook}\n\n{satz} {frage}\n\n{schluss}", f"{hook}\n\n{satz}\n\n{schluss}",
                          f"Die Zahl der Woche: {hook}\n\n{schluss}")
    return {"instagram": ig, "x": x}


def als_datei(texte, pfad):
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(f"## Instagram\n\n{texte['instagram']}\n\n## X ({x_laenge(texte['x'])}/{X_GRENZE} Zeichen)\n\n{texte['x']}\n")
    return pfad
