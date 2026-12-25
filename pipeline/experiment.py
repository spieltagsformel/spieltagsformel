"""100-€-Experiment: rein rechnerisch, kein echtes Geld.

Regeln (website/src/pages/100-euro-experiment.astro, VERGLEICHSMASSSTAEBE.md Abschnitt 5, Konzept):
- Fünf Konten, je 100 € Start mit dem ersten Spieltag nach der Winterpause.
  A „Favoritenfan“: 10 € fest auf den wahrscheinlichsten Ausgang der Formel.
  B „Der Vorsichtige“: 5 % des Kontostands vor dem Spieltag auf den wahrscheinlichsten Ausgang der Formel.
  C „Value-Jäger“: nur wenn Formel-Wahrscheinlichkeit × Durchschnittsquote > 1,05; auf den Ausgang mit dem
    größten Vorteil; Einsatz ein Viertel des Kelly-Anteils vom Kontostand vor dem Spieltag.
  Tabellen-Regel und Community: je 10 € fest auf ihren Tipp (Community nur bei Wertung).
- Abgerechnet wird mit der Durchschnittsquote kurz vor Anpfiff. Fehlt sie, gibt es für dieses Spiel keinen Einsatz.
- Einsätze eines Spieltags werden in Anstoß-Reihenfolge vom Kontostand vor dem Spieltag abgezogen,
  Auszahlungen nach dem Spieltag gutgeschrieben. Reicht das Geld nicht, wird nur der Rest eingesetzt.
- Liegt ein Konto nach einem Spieltag unter 10 €, ist es pleite und setzt nicht mehr.
- Ein abgerechneter Spieltag wird nie neu berechnet.
Öffentlich gespeichert werden nur Summen je Konto und Spieltag, keine Quoten.
"""
ERG = ("heim", "remis", "gast")
START = {"2026-27": 15}
STARTKAPITAL = 100.0
PLEITE_GRENZE = 10.0
SCHWELLE_C = 1.05
KONTEN = (
    ("A", "Favoritenfan", "formel"),
    ("B", "Der Vorsichtige", "formel"),
    ("C", "Value-Jäger", "formel"),
    ("T", "Tabellen-Regel", "vergleich"),
    ("G", "Community", "vergleich"),
)
HINWEIS = ("Rechnerisches Experiment ohne echtes Geld · keine Wettempfehlung · 18+ · "
           "Glücksspiel kann süchtig machen · Hilfe: check-dein-spiel.de")


def cent(x):
    """Auf volle Cent abrunden (nie mehr einsetzen als erlaubt)."""
    return int(round(x * 100, 6)) / 100.0


def euro(x):
    s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{s} €"


def _p(modell):
    return [modell["p_heim"], modell["p_remis"], modell["p_gast"]]


def _favorit(modell):
    p = _p(modell)
    return ERG[max(range(3), key=lambda i: p[i])]


def wunsch(konto, spiel, quote, vorher):
    """(Ausgang, Einsatz) oder None. vorher = Kontostand vor dem Spieltag."""
    modell = spiel.get("modell")
    if konto == "A" and modell:
        return _favorit(modell), 10.0
    if konto == "B" and modell:
        return _favorit(modell), cent(vorher * 0.05)
    if konto == "C" and modell:
        p = _p(modell)
        best = None
        for i, e in enumerate(ERG):
            o = quote[e]
            wert = p[i] * o
            if wert > SCHWELLE_C and (best is None or wert > best[1]):
                best = (e, wert, p[i], o)
        if not best:
            return None
        e, _, p_e, o = best
        kelly = (p_e * o - 1) / (o - 1)
        einsatz = cent(vorher * kelly / 4)
        return (e, einsatz) if einsatz >= 0.01 else None
    if konto == "T":
        tipp = (spiel.get("vergleich") or {}).get("tabellenplatz")
        return (tipp, 10.0) if tipp in ERG else None
    if konto == "G":
        tipp = (spiel.get("vergleich") or {}).get("community")
        return (tipp, 10.0) if tipp in ERG else None
    return None


def abrechnen(paket, quoten, ergebnisse, vorher):
    """Rechnet einen Spieltag für alle Konten ab.

    paket: eingefrorenes Datenpaket; quoten: {str(id): {heim, remis, gast}};
    ergebnisse: {id: 'heim'|'remis'|'gast'} (nur beendete Spiele);
    vorher: {konto: {"stand": float, "pleite_spieltag": int|None}}.
    Gibt {konto: {...Summen...}} zurück. Keine Einzelquoten im Ergebnis."""
    spiele = sorted(paket["spiele"], key=lambda s: s.get("anstoss_utc") or "")
    aus = {}
    for kid, _, _ in KONTEN:
        v = vorher[kid]
        stand = v["stand"]
        frei = stand
        einsatz_summe = auszahlung = 0.0
        anzahl = treffer = 0
        if v.get("pleite_spieltag") is None:
            for s in spiele:
                q = quoten.get(str(s["id"]))
                erg = ergebnisse.get(s["id"])
                if not q or erg is None:
                    continue
                w = wunsch(kid, s, q, stand)
                if not w:
                    continue
                ausgang, einsatz = w
                einsatz = cent(min(einsatz, frei))
                if einsatz < 0.01:
                    continue
                frei = round(frei - einsatz, 2)
                einsatz_summe += einsatz
                anzahl += 1
                if ausgang == erg:
                    treffer += 1
                    auszahlung += cent(einsatz * q[ausgang])
        nachher = round(stand - einsatz_summe + auszahlung, 2)
        aus[kid] = {"vorher": round(stand, 2), "einsatz": round(einsatz_summe, 2), "auszahlung": round(auszahlung, 2),
                    "nachher": nachher, "einsaetze": anzahl, "treffer": treffer}
    return aus


def kennzahlen(verlauf, einsatz_gesamt):
    """verlauf: Kontostände nach jedem Spieltag (ohne Start). Rendite aufs Startkapital, ROI auf alle Einsätze,
    größter Rückgang vom bisherigen Höchststand."""
    werte = [STARTKAPITAL] + list(verlauf)
    hoch, rueckgang = werte[0], 0.0
    for w in werte:
        hoch = max(hoch, w)
        if hoch > 0:
            rueckgang = max(rueckgang, (hoch - w) / hoch)
    gewinn = werte[-1] - STARTKAPITAL
    return {"rendite": round(gewinn / STARTKAPITAL, 4),
            "roi": round(gewinn / einsatz_gesamt, 4) if einsatz_gesamt else None,
            "max_rueckgang": round(rueckgang, 4)}


def spieltag_datei(saison_txt, nr, paket, quoten, ergebnisse, vorige, erstellt):
    """Baut den öffentlichen Datensatz eines Spieltags. vorige = Datensatz des vorigen Spieltags oder None."""
    vorher, verlauf, einsatz_ges = {}, {}, {}
    for kid, _, _ in KONTEN:
        if vorige:
            k = vorige["konten"][kid]
            vorher[kid] = {"stand": k["nachher"], "pleite_spieltag": k.get("pleite_spieltag")}
            verlauf[kid] = list(k["verlauf"])
            einsatz_ges[kid] = k["einsatz_gesamt"]
        else:
            vorher[kid] = {"stand": STARTKAPITAL, "pleite_spieltag": None}
            verlauf[kid], einsatz_ges[kid] = [], 0.0
    ab = abrechnen(paket, quoten, ergebnisse, vorher)
    konten = {}
    for kid, name, art in KONTEN:
        k = ab[kid]
        pleite = vorher[kid]["pleite_spieltag"]
        if pleite is None and k["nachher"] < PLEITE_GRENZE:
            pleite = nr
        verl = verlauf[kid] + [{"spieltag": nr, "stand": k["nachher"]}]
        eg = round(einsatz_ges[kid] + k["einsatz"], 2)
        konten[kid] = {"name": name, "art": art, **k, "einsatz_gesamt": eg, "pleite_spieltag": pleite,
                       "verlauf": verl, **kennzahlen([v["stand"] for v in verl], eg)}
    return {
        "saison": saison_txt, "spieltag": nr, "erstellt": erstellt, "startkapital": STARTKAPITAL,
        "konten": konten,
        "reel": {"strategien": [[f"{kid} · {konten[kid]['name']}", euro(konten[kid]["nachher"])] for kid in ("A", "B", "C")]},
        "hinweis": HINWEIS,
    }


def textblock(d):
    """Markdown-Abschnitt für den Nachbericht."""
    z = [f"Stand nach dem {d['spieltag']}. Spieltag, Start mit je {euro(d['startkapital'])}:", "",
         "| Konto | Einsatz am Spieltag | Treffer | Kontostand | seit Start |", "|---|---|---|---|---|"]
    for kid, k in d["konten"].items():
        seit = k["nachher"] - d["startkapital"]
        vorz = "+" if seit >= 0 else "−"
        stand = euro(k["nachher"]) + (f" (pleite seit Spieltag {k['pleite_spieltag']})" if k["pleite_spieltag"] else "")
        z.append(f"| {kid} · {k['name']} | {euro(k['einsatz'])} | {k['treffer']} von {k['einsaetze']} | {stand} | "
                 f"{vorz}{euro(abs(seit))} |")
    return "\n".join(z)
