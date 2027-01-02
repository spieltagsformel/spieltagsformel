"""Freigegebenen Vor- oder Nachbericht in den Blog übernehmen.

    python -m pipeline.veroeffentlichen vorbericht --saison 2026-27 --spieltag 15 --quelle text.md

Die Quelle ist der Markdown-Text des Google Docs (oder einer Word-Datei, mit pandoc umgewandelt),
den der Gründer freigegeben hat. Das Skript nimmt nur den Bericht selbst: Der Kasten „Zum Prüfen“
davor und das Social-Paket danach fallen weg. Am Wortlaut ändert es nichts.
Es bricht ab, wenn noch eine Stelle [PRÜFEN …] oder [AUS DER REDAKTION …] offen ist oder die
Qualitätsprüfung einen Fehler meldet. Ergebnis: website/src/berichte/<art>-<saison>-<nr>.md
"""
import argparse
import datetime as dt
import os
import re
import sys

from . import qualitaet
from .html_export import front_matter

ZIEL = "website/src/berichte"
BESCHREIBUNG_MAX = 155
_OFFEN_RE = re.compile(r"\[(PRÜFEN|AUS DER REDAKTION|VORSCHLAG)", re.I)


class NichtFreigegeben(ValueError):
    """Der Text darf so nicht online gehen."""


def _ohne_auszeichnung(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*_]{1,2}(?=\S)|(?<=\S)[*_]{1,2}", "", text).strip()


def _art_der_zeile(z):
    if z.startswith("|"):
        return "tabelle"
    if re.match(r"([-*+]|\d+\.)\s", z):
        return "liste"
    return "absatz"


def bereinigen(text):
    """(Titel, Rumpf) – nur der Bericht, als sauberes Markdown mit Leerzeilen zwischen den Blöcken."""
    _, text = front_matter(text.replace("\r\n", "\n"))
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"</?u>", "", text)
    text = re.sub(r"\\([\[\]|#~<>.])", r"\1", text)
    zeilen = [z.strip() for z in text.split("\n")]

    start = next((i for i, z in enumerate(zeilen) if re.match(r"#\s+\S", z)), None)
    if start is None:
        raise NichtFreigegeben("Kein Titel (Überschrift 1) gefunden.")
    titel = _ohne_auszeichnung(zeilen[start].lstrip("# "))
    rumpf = []
    for z in zeilen[start + 1:]:
        if re.match(r"#\s+\S", z):  # nächste Überschrift 1 = Social-Paket
            break
        if re.fullmatch(r"-{3,}|\*{3,}|_{3,}", z):
            continue
        rumpf.append(z)

    aus, vorher = [], None
    for z in rumpf:
        if not z:
            continue
        if re.match(r"#{2,6}\s", z):  # Google Docs setzt Überschriften zusätzlich fett
            raute, rest = z.split(" ", 1)
            z = f"{raute} {_ohne_auszeichnung(rest)}"
        art = _art_der_zeile(z)
        if aus and not (art == vorher and art != "absatz"):
            aus.append("")
        aus.append(z)
        vorher = art
    text = "\n".join(aus)
    # Eigene Adressen und die Hilfe-Adresse anklickbar machen
    text = re.sub(r"(?<![\w/\[(.@])(spieltagsformel\.de(/[\w-]+)+)", r"[\1](https://\1)", text)
    text = re.sub(r"(?<![\w/\[(.@])(check-dein-spiel\.de)", r"[\1](https://www.\1)", text)
    return titel, text + "\n"


def beschreibung(rumpf):
    """Erster richtiger Absatz, an der Wortgrenze gekürzt."""
    for block in rumpf.split("\n\n"):
        b = _ohne_auszeichnung(block.replace("\n", " "))
        if block.startswith(("#", "|", "-", "*Vorbericht", "*Nachbericht")) or len(b) < 40:
            continue
        if len(b) <= BESCHREIBUNG_MAX:
            return b
        return b[:BESCHREIBUNG_MAX - 1].rsplit(" ", 1)[0].rstrip(",;:–- ") + "…"
    return ""


def dokument(art, saison, nr, text, heute, geschrieben=None):
    titel, rumpf = bereinigen(text)
    offen = [z for z in (titel + "\n" + rumpf).split("\n") if _OFFEN_RE.search(z)]
    if offen:
        raise NichtFreigegeben(f"{len(offen)} offene Stelle(n), zuerst füllen oder streichen:\n- "
                               + "\n- ".join(z[:140] for z in offen))
    q = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    kopf = ["---", f"art: {art}", f"saison: {q(saison)}", f"spieltag: {nr}", f"titel: {q(titel)}",
            f"beschreibung: {q(beschreibung(rumpf))}", f"veroeffentlicht: {q(heute)}"]
    if geschrieben and geschrieben != heute:
        kopf.append(f"geschrieben: {q(geschrieben)}")
    return "\n".join(kopf + ["---", "", rumpf])


def veroeffentlichen(art, saison, nr, text, wurzel=".", heute=None, geschrieben=None):
    heute = heute or dt.date.today().isoformat()
    rel = f"{ZIEL}/{art}-{saison}-{nr:02d}.md"
    pfad = os.path.join(wurzel, rel)
    alt = None
    if os.path.exists(pfad):
        with open(pfad, encoding="utf-8") as f:
            alt = f.read()
    neu = dokument(art, saison, nr, text, heute, geschrieben)
    if alt:  # Korrektur: Datum der ersten Veröffentlichung behalten, Änderung nennen
        erst = front_matter(alt)[0].get("veroeffentlicht")
        if erst and erst != heute:
            neu = neu.replace(f'veroeffentlicht: "{heute}"', f'veroeffentlicht: "{erst}"\ngeaendert: "{heute}"', 1)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(neu)
    fehler = [b for b in qualitaet.pruefe_datei(rel, wurzel) if b.fehler]
    if fehler:
        if alt is None:
            os.remove(pfad)
        else:
            with open(pfad, "w", encoding="utf-8") as f:
                f.write(alt)
        raise NichtFreigegeben("Qualitätsprüfung:\n- " + "\n- ".join(f"Zeile {b.zeile}: {b.text}" for b in fehler))
    return rel


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("art", choices=["vorbericht", "nachbericht"])
    p.add_argument("--saison", required=True, help="z. B. 2026-27")
    p.add_argument("--spieltag", required=True, type=int)
    p.add_argument("--quelle", required=True, help="Markdown-Datei mit dem freigegebenen Text")
    p.add_argument("--geschrieben", help="Datum des Textes (JJJJ-MM-TT), falls er älter ist als heute")
    a = p.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}", a.saison):
        p.error("--saison bitte als 2026-27 angeben")
    with open(a.quelle, encoding="utf-8") as f:
        text = f.read()
    try:
        print("Übernommen:", veroeffentlichen(a.art, a.saison, a.spieltag, text, geschrieben=a.geschrieben))
    except NichtFreigegeben as e:
        print(f"NICHT übernommen. {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
