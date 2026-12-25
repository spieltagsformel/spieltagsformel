"""Reel „Der Spieltag in Zahlen“ (9:16, 1080×1920, 30 fps, ohne Ton).

Quelle ist allein der Nachbericht eines Spieltags (data/nachberichte/<saison>/<nr>.json):
alle Spiele mit Ergebnis, ob der wahrscheinlichste Ausgang der Formel eingetreten ist,
das Spiel, bei dem die Formel am weitesten danebenlag, und die Bilanz seit Start.
Sobald es Kontostände des 100-€-Experiments gibt, kommt eine eigene Szene dazu.

    python -m grafik.run reel --spieltag 14              (MP4)
    python -m grafik.run reel --spieltag 14 --vorschau   (Kontaktbogen, PNG)
"""
import glob
import os
import shutil
import subprocess
import tempfile

from .namen import kurz

W, H, FPS = 1080, 1920, 30
TINTE = (0x11 / 255, 0x11 / 255, 0x11 / 255)
PAPIER = (1, 1, 1)
BLAU = (0x2F / 255, 0x5B / 255, 0xFF / 255)
KORALLE = (0xFF / 255, 0x5A / 255, 0x5F / 255)
KORALLE_D = (0xC8 / 255, 0x32 / 255, 0x3A / 255)
GRAU = (0x5A / 255, 0x5A / 255, 0x5A / 255)
HELLGRAU = (0xB5 / 255, 0xB5 / 255, 0xB5 / 255)
LINIE = (0xE3 / 255, 0xE3 / 255, 0xE3 / 255)
X0 = 96                      # linker und rechter Rand
OBEN, UNTEN = 230, 1520      # Bereich, den Instagram nicht mit Bedienelementen überdeckt
ORDNER = os.path.dirname(os.path.abspath(__file__))
FARBE_AUSGANG = {"heim": BLAU, "remis": TINTE, "gast": KORALLE}
WORT = {"heim": "Heimsieg", "remis": "Remis", "gast": "Auswärtssieg"}
SCHMAL = "\u202f"            # schmales geschütztes Leerzeichen vor %


def schriften_einrichten():
    """Inter und JetBrains Mono aus grafik/schriften für cairo verfügbar machen."""
    ziel = os.path.expanduser("~/.local/share/fonts/spieltagsformel")
    quelle = os.path.join(ORDNER, "schriften")
    neu = False
    os.makedirs(ziel, exist_ok=True)
    for datei in glob.glob(os.path.join(quelle, "*.ttf")):
        pfad = os.path.join(ziel, os.path.basename(datei))
        if not os.path.exists(pfad):
            shutil.copy(datei, pfad)
            neu = True
    if neu and shutil.which("fc-cache"):
        subprocess.run(["fc-cache", "-f", ziel], check=False, capture_output=True)


def prozent(p):
    return f"{round(p * 100)}{SCHMAL}%"


# ---------------------------------------------------------------- Inhalt


def inhalt(bericht, kontostand=None):
    """Alles, was das Reel zeigt, als einfache Werte (testbar ohne cairo)."""
    z = bericht["zusammenfassung"]
    spiele = []
    for s in bericht["spiele"]:
        f = s.get("formel")
        if not f:
            continue
        spiele.append({
            "paarung": f"{kurz(s['heim'])} – {kurz(s['gast'])}",
            "tore": s["tore"], "ergebnis": s["ergebnis"],
            "tipp": f["tipp"], "p_tipp": f["p"][("heim", "remis", "gast").index(f["tipp"])],
            "richtig": f["treffer"],
        })
    d = z.get("daneben")
    daneben = None
    if d and d.get("formel") and not d["formel"]["treffer"]:
        daneben = {"paarung": f"{kurz(d['heim'])} – {kurz(d['gast'])}", "tore": d["tore"],
                   "ergebnis": d["ergebnis"], "p": d["formel"]["p"], "p_ergebnis": d["formel"]["p_ergebnis"]}
    b = bericht.get("bilanz_seit_start") or {}
    return {
        "spieltag": bericht["spieltag"], "saison": bericht["saison"].replace("-", "/"),
        "formel": (z["formel"]["treffer"], z["formel"]["n"]),
        "markt": (z["markt"]["treffer"], z["markt"]["n"]) if z.get("markt") else None,
        "spiele": spiele, "daneben": daneben,
        "seit_start": ((b["formel"]["treffer"], b["formel"]["n"]),
                       (b["markt"]["treffer"], b["markt"]["n"]) if b.get("markt") else None) if b.get("formel") else None,
        "kontostand": kontostand,
    }


# ---------------------------------------------------------------- Zeichnen

def _cairo():
    import cairocffi as cairo
    return cairo


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def fenster(t, start, dauer=0.6):
    return ease((t - start) / dauer)


class Bild:
    def __init__(self, ctx):
        self.ctx = ctx
        self.cairo = _cairo()

    def font(self, gewicht, groesse, mono=False):
        c = self.cairo
        familie = "JetBrains Mono" if mono else {"x": "Inter ExtraBold", "s": "Inter SemiBold", "r": "Inter"}[gewicht]
        fett = c.FONT_WEIGHT_BOLD if (mono and gewicht in "xs") else c.FONT_WEIGHT_NORMAL
        self.ctx.select_font_face(familie, c.FONT_SLANT_NORMAL, fett)
        self.ctx.set_font_size(groesse)

    def breite(self, s, gewicht="r", groesse=48, mono=False):
        self.font(gewicht, groesse, mono)
        return self.ctx.text_extents(s)[4]

    def text(self, s, x, y, farbe, alpha=1.0, gewicht="r", groesse=48, mono=False, rechts=False):
        self.font(gewicht, groesse, mono)
        if rechts:
            x -= self.ctx.text_extents(s)[4]
        self.ctx.set_source_rgba(*farbe, alpha)
        self.ctx.move_to(x, y)
        self.ctx.show_text(s)

    def rechteck(self, x, y, b, h, farbe, alpha=1.0):
        self.ctx.set_source_rgba(*farbe, alpha)
        self.ctx.rectangle(x, y, max(0, b), h)
        self.ctx.fill()

    def flaeche(self, farbe):
        self.ctx.set_source_rgb(*farbe)
        self.ctx.paint()

    def logo(self, x, y, breite, alpha=1.0):
        """Logo für dunklen Grund (weiße Schrift)."""
        c = self.cairo
        pfad = os.path.join(ORDNER, "reel-logo-auf-dunkel.png")
        bild = c.ImageSurface.create_from_png(pfad)
        s = breite / bild.get_width()
        self.ctx.save()
        self.ctx.translate(x, y)
        self.ctx.scale(s, s)
        self.ctx.set_source_surface(bild, 0, 0)
        self.ctx.paint_with_alpha(alpha)
        self.ctx.restore()

    def kopf(self, s, farbe, linie, alpha=1.0):
        """Signatur wie auf allen Grafiken: Mono-Laufzeile + Haarlinie."""
        self.text(s.upper(), X0, OBEN + 30, farbe, alpha, "r", 30, mono=True)
        self.rechteck(X0, OBEN + 54, W - 2 * X0, 2, linie, alpha)


def szenen(d):
    """Liste von (Name, Dauer in s, Zeichenfunktion(bild, t))."""
    tag = f"Spieltag {d['spieltag']:02d} · {d['saison']}"
    liste = []

    def intro(b, t):
        b.flaeche(TINTE)
        b.kopf(f"{tag} · Abrechnung", HELLGRAU, GRAU, fenster(t, 0, 0.4))
        a = fenster(t, 0.2)
        r, n = d["formel"]
        b.text(f"{r} von {n}", X0, 700 + (1 - a) * 50, PAPIER, a, "x", 220)
        a2 = fenster(t, 0.7)
        b.text("Spielen hat die Formel", X0, 800 + (1 - a2) * 30, PAPIER, a2, "s", 54)
        b.text("richtig eingeschätzt.", X0, 866 + (1 - a2) * 30, PAPIER, a2, "s", 54)
        if d["markt"]:
            a3 = fenster(t, 1.4)
            b.text(f"Der Markt: {d['markt'][0]} von {d['markt'][1]}.", X0, 980, HELLGRAU, a3, "r", 54)
        b.text("Richtig heißt: Der wahrscheinlichste Ausgang", X0, 1380, HELLGRAU, fenster(t, 1.8), "r", 34)
        b.text("der Formel ist eingetreten.", X0, 1426, HELLGRAU, fenster(t, 1.8), "r", 34)
    liste.append(("intro", 3.5, intro))

    spiele = d["spiele"]
    takt = 0.45
    dauer_b = 0.8 + takt * len(spiele) + 3.0

    def alle(b, t):
        b.flaeche(PAPIER)
        b.kopf(f"{tag} · Alle Spiele", GRAU, TINTE)
        y0, zeile = OBEN + 140, min(128, (UNTEN - OBEN - 170) / max(1, len(spiele)))
        for i, s in enumerate(spiele):
            a = fenster(t, 0.4 + i * takt, 0.5)
            if a <= 0:
                continue
            y = y0 + i * zeile + (1 - a) * 24
            b.text(s["paarung"], X0, y, TINTE, a, "s", 44)
            b.text(s["tore"], W - X0, y, TINTE, a, "x", 48, mono=True, rechts=True)
            # Zweite Zeile: wahrscheinlichster Ausgang der Formel, Balken und Urteil
            farbe = FARBE_AUSGANG[s["tipp"]]
            yb = y + 26
            b.rechteck(X0, yb, 300 * s["p_tipp"] * fenster(t, 0.55 + i * takt, 0.5), 14, farbe, a)
            b.text(f"Formel: {WORT[s['tipp']]} {prozent(s['p_tipp'])}", X0 + 320, yb + 14, GRAU, a, "r", 30)
            urteil, f = ("richtig", BLAU) if s["richtig"] else ("daneben", KORALLE_D)
            b.text(urteil, W - X0, yb + 14, f, a, "s", 30, rechts=True)
    liste.append(("alle", dauer_b, alle))

    if d["daneben"]:
        x = d["daneben"]

        def daneben(b, t):
            b.flaeche(PAPIER)
            b.kopf(f"{tag} · Am weitesten daneben", GRAU, TINTE)
            a = fenster(t, 0.1)
            b.text(x["paarung"], X0, 520 + (1 - a) * 40, TINTE, a, "x", 84)
            b.text(x["tore"], X0, 700 + (1 - a) * 40, TINTE, a, "x", 150, mono=True)
            ys = 820
            for i, erg in enumerate(("heim", "remis", "gast")):
                p = x["p"][i]
                eingetreten = erg == x["ergebnis"]
                al = fenster(t, 0.6 + i * 0.25)
                dim = 1.0 if (eingetreten or t < 2.4) else 1 - 0.7 * fenster(t, 2.4, 0.4)
                y = ys + i * 120
                b.text(WORT[erg], X0, y + 40, TINTE, al * dim, "s", 40)
                b.text(prozent(p), W - X0, y + 40, TINTE, al * dim, "x", 44, rechts=True)
                b.rechteck(X0, y + 60, (W - 2 * X0) * p * fenster(t, 0.7 + i * 0.25, 0.8), 30,
                           FARBE_AUSGANG[erg], al * dim)
                if eingetreten:
                    b.text("eingetreten", X0 + b.breite(WORT[erg], "s", 40) + 20, y + 40, KORALLE_D,
                           fenster(t, 2.6), "s", 32)
            a2 = fenster(t, 2.8)
            b.text(f"{WORT[x['ergebnis']]}: Die Formel sah dafür", X0, 1300, KORALLE_D, a2, "s", 48)
            b.text(f"nur {prozent(x['p_ergebnis'])}.", X0, 1362, KORALLE_D, a2, "s", 48)
        liste.append(("daneben", 5.0, daneben))

    if d["kontostand"]:
        k = d["kontostand"]

        def konto(b, t):
            b.flaeche(TINTE)
            b.kopf(f"{tag} · 100-€-Experiment", HELLGRAU, GRAU)
            b.text("Kontostand nach diesem Spieltag", X0, 520, PAPIER, fenster(t, 0.1), "s", 50)
            for i, (name, wert) in enumerate(k["strategien"]):
                a = fenster(t, 0.5 + i * 0.3)
                y = 700 + i * 170
                b.text(name, X0, y, HELLGRAU, a, "r", 40)
                b.text(wert, X0, y + 90, PAPIER, a, "x", 90, mono=True)
            b.text("Rechnerisches Experiment, kein echtes Geld.", X0, 1330, HELLGRAU, fenster(t, 1.6), "r", 32)
            b.text("18+ · Glücksspiel kann süchtig machen.", X0, 1374, HELLGRAU, fenster(t, 1.6), "r", 32)
        liste.append(("kontostand", 5.0, konto))

    def outro(b, t):
        b.flaeche(TINTE)
        a = fenster(t, 0.1)
        if d["seit_start"]:
            (r, n), m = d["seit_start"]
            b.text("Seit Start", X0, 520, HELLGRAU, a, "r", 44)
            b.text(f"{r} von {n}", X0, 660 + (1 - a) * 30, PAPIER, a, "x", 128)
            b.text("Spielen richtig eingeschätzt.", X0, 740, PAPIER, a, "s", 54)
            if m:
                b.text(f"Der Markt: {m[0]} von {m[1]}.", X0, 830, HELLGRAU, fenster(t, 0.6), "r", 50)
        a2 = fenster(t, 1.2)
        b.text("Die ganze Abrechnung:", X0, 1030, PAPIER, a2, "s", 50)
        b.text("spieltagsformel.de", X0, 1110, BLAU, a2, "s", 64, mono=True)
        b.logo(X0 - 16, 1180, 440, fenster(t, 1.6))
        b.text("Wahrscheinlichkeiten, keine Wettempfehlung.", X0, 1400, HELLGRAU, fenster(t, 1.8), "r", 32)
        b.text("Daten: OpenLigaDB (ODbL), eigene Berechnung", X0, 1444, HELLGRAU, fenster(t, 1.8), "r", 32)
        aus = 1 - fenster(t, 4.1, 0.4)
        if aus < 1:
            b.rechteck(0, 0, W, H, TINTE, 1 - aus)
    liste.append(("outro", 4.5, outro))
    return liste


def _bild(funktion, t):
    cairo = _cairo()
    flaeche = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(flaeche)
    funktion(Bild(ctx), t)
    flaeche.flush()
    return flaeche


def vorschau(d, pfad):
    """Kontaktbogen mit den dichtesten Momenten jeder Szene (klein, zum Ansehen)."""
    cairo = _cairo()
    momente = []
    for name, dauer, f in szenen(d):
        for anteil in (0.3, 0.97):
            momente.append((f, dauer * anteil))
    spalten = 5
    zeilen = (len(momente) + spalten - 1) // spalten
    s = 0.2
    bogen = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W * s * spalten), int(H * s * zeilen))
    ctx = cairo.Context(bogen)
    ctx.set_source_rgb(0.5, 0.5, 0.5)
    ctx.paint()
    for i, (f, t) in enumerate(momente):
        ctx.save()
        ctx.translate((i % spalten) * W * s, (i // spalten) * H * s)
        ctx.scale(s, s)
        ctx.set_source_surface(_bild(f, t), 0, 0)
        ctx.paint()
        ctx.restore()
    os.makedirs(os.path.dirname(pfad) or ".", exist_ok=True)
    bogen.write_to_png(pfad)
    return pfad


def _szene_kodieren(f, dauer, ziel):
    n = int(round(dauer * FPS))
    tmp = ziel + ".tmp.mp4"
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        proc.stdin.write(bytes(_bild(f, i / FPS).get_data()))
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg ist bei {ziel} fehlgeschlagen")
    os.replace(tmp, ziel)


def rendern(d, pfad):
    """Jede Szene als eigene MP4, dann ohne neues Kodieren zusammenfügen."""
    os.makedirs(os.path.dirname(pfad) or ".", exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        teile = []
        for name, dauer, f in szenen(d):
            ziel = os.path.join(tmp, f"{name}.mp4")
            _szene_kodieren(f, dauer, ziel)
            teile.append(ziel)
        liste = os.path.join(tmp, "liste.txt")
        with open(liste, "w") as fh:
            fh.writelines(f"file '{t}'\n" for t in teile)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste,
                        "-c", "copy", "-movflags", "+faststart", pfad], check=True)
    return pfad
