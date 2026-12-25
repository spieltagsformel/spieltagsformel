"""Grafik „Die Zahl der Woche“ (4:5) aus data/zahl-der-woche/<saison>/<nr>.json.

Zeigt die empfohlene Zahl (oder einen gewählten Typ) groß, den Satz dazu und den Rechenweg.
"""
from .stil import GROESSE, RAND, Leinwand, stand_text

GROSS = 150  # Größenstufe der Zahl; ersetzt die Titelstufe (Merkmal 5: höchstens drei Stufen)


def kandidat(zdw, typ=None):
    typ = typ or zdw.get("empfehlung")
    for k in zdw["kandidaten"]:
        if k["typ"] == typ:
            return k
    raise ValueError(f"Typ {typ!r} steht nicht unter den Kandidaten von Spieltag {zdw['spieltag']}")


def _groesse(lw, zahl, breite):
    """Größte Schrift bis GROSS, bei der jedes Wort der Zahl in die Breite passt."""
    g = GROSS
    while g > 80 and max(lw.textbreite(w, "titel", g) for w in zahl.split()) > breite:
        g -= 6
    return g


def zeichne(zdw, typ=None, format_="4x5", pfad=None):
    k = kandidat(zdw, typ)
    lw = Leinwand(format_)
    saison = zdw["saison"].replace("-", "/")
    y_kopf = lw.kopf(f"Spieltag {zdw['spieltag']:02d} · {saison} · Die Zahl der Woche")
    y_fuss = lw.fuss(f"Quelle: OpenLigaDB (ODbL), Marktdurchschnitt, eigene Berechnung · "
                     f"Stand {stand_text(zdw['erstellt'])} · Wahrscheinlichkeiten, keine Wettempfehlung")
    breite = lw.b - 2 * RAND

    # Erst alles setzen (relative y), dann den Block senkrecht mittig zwischen Kopf und Fuß stellen.
    ops, y = [], 0
    g = _groesse(lw, k["zahl"], breite)
    for i, z in enumerate(lw.umbrechen(k["zahl"], breite, "titel", g)[:2]):
        y += g * (0.75 if i == 0 else 1.05)
        ops.append((RAND, y, z, "titel", g, "akzent"))
    y += 80
    for i, z in enumerate(lw.umbrechen(k["satz"], breite, "fett", "inhalt")[:6]):
        ops.append((RAND, y + i * GROESSE["inhalt"] * 1.35, z, "fett", "inhalt", "tinte"))
        letzte = y + i * GROESSE["inhalt"] * 1.35
    y = letzte + 80
    ops.append((RAND, y, "So gerechnet", "fett", "notiz", "leise"))
    for schritt in k.get("rechenweg", [])[:4]:
        y += 34
        for j, z in enumerate(lw.umbrechen(schritt, breite - 24, "text", "notiz")[:2]):
            if j:
                y += GROESSE["notiz"] * 1.4
            ops.append((RAND + (24 if j else 0), y, ("– " if j == 0 else "") + z, "text", "notiz", "leise"))
    versatz = y_kopf + max(60, (y_fuss - y_kopf - y) / 2)
    for x, yy, z, art, gr, farbe in ops:
        lw.text(x, yy + versatz, z, art, gr, farbe)
    return lw.speichern(pfad or f"grafik/ausgabe/zahl-der-woche-{zdw['spieltag']:02d}-{format_}.png")
