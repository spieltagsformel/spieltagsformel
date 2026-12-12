"""Zahl der Woche (SF-58): drei Kandidaten mit Rechenweg für Nachbericht-Social und Newsletter.

Liest nur, was schon gerechnet und eingefroren ist:
  data/nachberichte/<saison>/<nr>.json   (Abrechnung des Spieltags + Bilanz seit Start)
  data/spieltage/<saison>/<nr>.json      (eingefrorenes Datenpaket, für die erwarteten Tore)
und schreibt data/zahl-der-woche/<saison>/<nr>.json.

Jeder Kandidat hat eine Zahl, einen Satz zur Einordnung, den Rechenweg, die Quelle und eine
„Auffälligkeit“ zwischen 0 und 1. Die Auffälligkeit ist eine einfache, offen gelegte Regel
(siehe REGELN) und kein Urteil: Die Redaktion entscheidet. Ein Typ, der in der Vorwoche
empfohlen wurde, zählt nur halb, ein Typ, der in der Vorwoche nur unter den drei Kandidaten stand,
zählt 80 %. So liegt nicht jede Woche dieselbe Geschichte vorne.
"""
import json
import os

ERG = ("heim", "remis", "gast")
WORT = {"heim": "Heimsieg", "remis": "Remis", "gast": "Auswärtssieg"}
REGELN = {
    "rps_duell": "gleich auf drei Nachkommastellen = 0,8; sonst Abstand / 0,02 × 0,6 (höchstens 0,9)",
    "remis_luecke": "(tatsächliche Remis − getippte Remis) / Spiele × 3 (höchstens 0,85)",
    "daneben": "1 − 3,5 × Wahrscheinlichkeit des eingetretenen Ausgangs",
    "tore": "|Tore − erwartete Tore| / 8 (höchstens 0,9)",
    "treffer_erwartet": "|Treffer − erwartete Treffer| / 3 (höchstens 0,8)",
    "formel_markt": "größter Abstand Formel–Markt / 0,2 (höchstens 0,85)",
    "favoriten": "gestürzte Favoriten / Favoriten × 1,2 (ab 3 Favoriten)",
    "heimvorteil": "|Heimsieg-Anteil − mittlere Heimsieg-Wahrscheinlichkeit| × 4 (höchstens 0,7)",
}
VORWOCHE_FAKTOR = 0.5          # in der Vorwoche empfohlen
VORWOCHE_GEZEIGT_FAKTOR = 0.8  # in der Vorwoche unter den drei Kandidaten


def _pz(p):
    return f"{round(p * 100)} %"


def _k(x, stellen=3):
    return f"{x:.{stellen}f}".replace(".", ",")


def _tore(zeile):
    h, g = zeile["tore"].split(":")
    return int(h), int(g)


def _spiel(z, kurz):
    return f"{kurz(z['heim'])} – {kurz(z['gast'])}"


def _ausgang(z, kurz):
    if z["ergebnis"] == "remis":
        return f"dem Remis zwischen {kurz(z['heim'])} und {kurz(z['gast'])}"
    if z["ergebnis"] == "heim":
        return f"dem Heimsieg von {kurz(z['heim'])} gegen {kurz(z['gast'])}"
    return f"dem Sieg von {kurz(z['gast'])} bei {kurz(z['heim'])}"


def _k_(typ, zahl, satz, rechenweg, quelle, werte, auffaellig, bezug):
    return {"typ": typ, "bezug": bezug, "zahl": zahl, "satz": satz, "rechenweg": rechenweg,
            "quelle": quelle, "werte": werte, "auffaelligkeit": round(max(0.0, min(1.0, auffaellig)), 3)}


# ---------- Kandidaten seit Saisonstart ----------

def rps_duell(bericht, quelle):
    b = bericht.get("bilanz_seit_start") or {}
    f, m = b.get("formel"), b.get("markt")
    if not f or not m or f.get("rps") is None or m.get("rps") is None:
        return None
    n = f["n"]
    if _k(f["rps"]) == _k(m["rps"]):
        satz = f"der RPS von Formel und Markt nach {n} Spielen, gleich auf drei Nachkommastellen."
        auff = 0.8
    else:
        vorn = "die Formel" if f["rps"] < m["rps"] else "der Markt"
        satz = f"der RPS von Formel und Markt nach {n} Spielen. Kleiner ist besser, vorn liegt {vorn}."
        auff = min(0.9, abs(f["rps"] - m["rps"]) / 0.02 * 0.6)
    return _k_("rps_duell", f"{_k(f['rps'])} zu {_k(m['rps'])}", satz,
               ["RPS je Spiel = ½ · [(p_Heim − o_Heim)² + (p_Heim + p_Remis − o_Heim − o_Remis)²], "
                "o = 1 für den eingetretenen Ausgang, sonst 0",
                f"Mittelwert über {n} Spiele: Formel {f['rps']:.5f}, Markt {m['rps']:.5f}".replace(".", ",")],
               f"{quelle} → bilanz_seit_start.formel.rps / markt.rps",
               {"formel_rps": f["rps"], "markt_rps": m["rps"], "n": n}, auff, "seit Start")


def remis_luecke(alle_zeilen, bericht, quelle):
    b = bericht.get("bilanz_seit_start") or {}
    f = b.get("formel")
    mit = [z for z in alle_zeilen if "formel" in z]
    if not f or len(mit) < 18:
        return None
    n = len(mit)
    real = sum(1 for z in mit if z["ergebnis"] == "remis")
    getippt = sum(1 for z in mit if z["formel"]["tipp"] == "remis")
    if real <= getippt:
        return None
    p_mittel = sum(z["formel"]["p"][1] for z in mit) / n
    return _k_("remis_luecke", f"{getippt} von {n}",
               f"so oft war ein Remis der wahrscheinlichste Ausgang der Formel. Tatsächlich endeten {real} Spiele unentschieden.",
               [f"Spiele mit Remis als höchster Formel-Wahrscheinlichkeit: {getippt}",
                f"Tatsächliche Remis: {real} von {n} ({_pz(real / n)})",
                f"Mittlere Remis-Wahrscheinlichkeit der Formel: {_pz(p_mittel)}"],
               f"{quelle} → bilanz_seit_start + alle Nachberichte der Saison (formel.tipp, ergebnis)",
               {"getippt": getippt, "real": real, "n": n, "anteil_real": real / n, "p_remis_mittel": p_mittel},
               min(0.85, (real - getippt) / n * 3), "seit Start")


def heimvorteil(alle_zeilen, quelle):
    mit = [z for z in alle_zeilen if "formel" in z]
    if len(mit) < 27:
        return None
    n = len(mit)
    anteil = sum(1 for z in mit if z["ergebnis"] == "heim") / n
    p = sum(z["formel"]["p"][0] for z in mit) / n
    richtung = "seltener" if anteil < p else "häufiger"
    return _k_("heimvorteil", _pz(anteil),
               f"der Anteil der Heimsiege nach {n} Spielen. Die Formel hatte im Schnitt {_pz(p)} erwartet, "
               f"die Gastgeber gewinnen also {richtung} als gedacht.",
               [f"Heimsiege / Spiele = {sum(1 for z in mit if z['ergebnis'] == 'heim')} / {n}",
                f"Mittelwert der Formel-Wahrscheinlichkeit für Heimsieg über dieselben Spiele: {_pz(p)}"],
               f"{quelle} → alle Nachberichte der Saison (ergebnis, formel.p)",
               {"anteil": anteil, "p_heim_mittel": p, "n": n}, min(0.7, abs(anteil - p) * 4), "seit Start")


# ---------- Kandidaten des Spieltags ----------

def daneben(bericht, quelle, kurz):
    d = (bericht.get("zusammenfassung") or {}).get("daneben")
    if not d:
        return None
    t = bericht["spieltag"]
    p = d["formel"]["p_ergebnis"]
    markt = f" Der Markt hatte {_pz(d['markt']['p_ergebnis'])}." if "markt" in d else ""
    return _k_("daneben", _pz(p),
               f"so viel gab die Formel {_ausgang(d, kurz)} ({d['tore']}), der niedrigste Wert für einen "
               f"eingetretenen Ausgang am {t}. Spieltag.{markt}",
               [f"Für jedes Spiel: Formel-Wahrscheinlichkeit des eingetretenen Ausgangs ({WORT[d['ergebnis']]})",
                f"Kleinster Wert am Spieltag: {_spiel(d, kurz)} mit {_pz(p)}"],
               f"{quelle} → zusammenfassung.daneben.formel.p_ergebnis",
               {"p_formel": p, "p_markt": d.get("markt", {}).get("p_ergebnis")}, 1 - 3.5 * p, "Spieltag")


def tore(bericht, paket, quelle, quelle_paket):
    nach_id = {s["id"]: s for s in paket.get("spiele", [])}
    summe = erwartet = 0.0
    n = 0
    for z in bericht["spiele"]:
        x = (nach_id.get(z["id"]) or {}).get("erwartete_tore")
        if not x:
            continue
        h, g = _tore(z)
        summe += h + g
        erwartet += x["heim"] + x["gast"]
        n += 1
    if n < 5:
        return None
    summe = int(summe)
    mehr = "mehr" if summe > erwartet else "weniger"
    return _k_("tore", f"{summe} statt {_k(erwartet, 1)}",
               f"Tore in {n} Spielen am {bericht['spieltag']}. Spieltag. Unser Vergleichsmodell (Dixon-Coles) "
               f"hatte {_k(erwartet, 1)} erwartet, es fielen also {_k(abs(summe - erwartet), 1)} Tore {mehr}.",
               [f"Gefallene Tore: Summe über {n} Spiele = {summe}",
                f"Erwartete Tore: Summe aus erwartete_tore (Heim + Gast) = {_k(erwartet, 2)}"],
               f"{quelle} → spiele[].tore; {quelle_paket} → spiele[].erwartete_tore",
               {"tore": summe, "erwartet": round(erwartet, 2), "n": n}, min(0.9, abs(summe - erwartet) / 8), "Spieltag")


def treffer_erwartet(bericht, quelle):
    mit = [z for z in bericht["spiele"] if "formel" in z]
    if len(mit) < 5:
        return None
    treffer = sum(z["formel"]["treffer"] for z in mit)
    erw = sum(max(z["formel"]["p"]) for z in mit)
    vergleich = "mehr als" if treffer > erw else "weniger als" if treffer < erw else "genau so viele wie"
    return _k_("treffer_erwartet", f"{treffer} statt {_k(erw, 1)}",
               f"Treffer der Formel am {bericht['spieltag']}. Spieltag. Nach ihren eigenen Wahrscheinlichkeiten "
               f"waren {_k(erw, 1)} zu erwarten, sie traf also {vergleich} sie selbst dachte.",
               ["Erwartete Treffer = Summe der höchsten Formel-Wahrscheinlichkeit je Spiel",
                f"= {' + '.join(_k(max(z['formel']['p']), 2) for z in mit)} = {_k(erw, 2)}",
                f"Tatsächliche Treffer: {treffer} von {len(mit)}"],
               f"{quelle} → spiele[].formel.p, spiele[].formel.treffer",
               {"treffer": treffer, "erwartet": round(erw, 2), "n": len(mit)}, min(0.8, abs(treffer - erw) / 3), "Spieltag")


def formel_markt(bericht, quelle, kurz):
    best = None
    for z in bericht["spiele"]:
        if "formel" not in z or "markt" not in z:
            continue
        for i, a in enumerate(ERG):
            d = abs(z["formel"]["p"][i] - z["markt"]["p"][i])
            if best is None or d > best[0]:
                best = (d, z, i)
    if not best:
        return None
    d, z, i = best
    pf, pm = z["formel"]["p"][i], z["markt"]["p"][i]
    e = ERG.index(z["ergebnis"])
    naeher = "die Formel" if abs(z["formel"]["p"][e] - 1) < abs(z["markt"]["p"][e] - 1) else "der Markt"
    pp = round(abs(pf - pm) * 100)
    return _k_("formel_markt", f"{pp} Prozentpunkte",
               f"so weit lagen Formel ({_pz(pf)}) und Markt ({_pz(pm)}) bei {_spiel(z, kurz)} beim {WORT[ERG[i]]} "
               f"auseinander, mehr als bei jedem anderen Spiel. Am Ende ({z['tore']}) lag {naeher} näher dran.",
               ["Für jedes Spiel und jeden Ausgang: |Formel − Markt|",
                f"Größter Abstand: {_spiel(z, kurz)}, {WORT[ERG[i]]}: {_pz(pf)} − {_pz(pm)}",
                f"Näher dran = höhere Wahrscheinlichkeit für den eingetretenen Ausgang ({WORT[z['ergebnis']]}): "
                f"Formel {_pz(z['formel']['p'][e])}, Markt {_pz(z['markt']['p'][e])}"],
               f"{quelle} → spiele[].formel.p, spiele[].markt.p",
               {"p_formel": pf, "p_markt": pm, "abstand": abs(pf - pm)}, min(0.85, abs(pf - pm) / 0.2), "Spieltag")


def favoriten(bericht, quelle):
    fav = [z for z in bericht["spiele"] if "formel" in z and max(z["formel"]["p"]) >= 0.5]
    if len(fav) < 3:
        return None
    gestuerzt = [z for z in fav if not z["formel"]["treffer"]]
    if not gestuerzt:
        return None
    return _k_("favoriten", f"{len(gestuerzt)} von {len(fav)}",
               f"klaren Favoriten der Formel (mindestens 50 %) haben am {bericht['spieltag']}. Spieltag nicht gewonnen.",
               ["Favorit = Ausgang mit Formel-Wahrscheinlichkeit von mindestens 50 %",
                f"Favoriten: {len(fav)}, davon nicht eingetreten: {len(gestuerzt)}"],
               f"{quelle} → spiele[].formel.p, spiele[].formel.treffer",
               {"gestuerzt": len(gestuerzt), "favoriten": len(fav)}, len(gestuerzt) / len(fav) * 1.2, "Spieltag")


# ---------- Auswahl ----------

def kandidaten(bericht, alle_berichte, paket, vorwoche_typ=None, kurz=lambda n: n, saison_txt=None, vorwoche_gezeigt=()):
    """bericht: Nachbericht-JSON des Spieltags; alle_berichte: alle Nachberichte der Saison bis einschließlich
    diesem Spieltag; paket: eingefrorenes Datenpaket; vorwoche_typ: empfohlener Typ der Vorwoche;
    vorwoche_gezeigt: Typen der drei Kandidaten der Vorwoche."""
    s = saison_txt or bericht["saison"]
    nr = bericht["spieltag"]
    q = f"data/nachberichte/{s}/{nr:02d}.json"
    qp = f"data/spieltage/{s}/{nr:02d}.json"
    alle_zeilen = [z for b in alle_berichte for z in b["spiele"]]
    roh = [rps_duell(bericht, q), remis_luecke(alle_zeilen, bericht, q), heimvorteil(alle_zeilen, q),
           daneben(bericht, q, kurz), tore(bericht, paket, q, qp), treffer_erwartet(bericht, q),
           formel_markt(bericht, q, kurz), favoriten(bericht, q)]
    liste = [k for k in roh if k]
    for k in liste:
        k["auffaelligkeit_roh"] = k["auffaelligkeit"]
        if k["typ"] == vorwoche_typ:
            k["auffaelligkeit"] = round(k["auffaelligkeit"] * VORWOCHE_FAKTOR, 3)
            k["hinweis"] = "In der Vorwoche schon empfohlen, zählt deshalb nur halb."
        elif k["typ"] in vorwoche_gezeigt:
            k["auffaelligkeit"] = round(k["auffaelligkeit"] * VORWOCHE_GEZEIGT_FAKTOR, 3)
            k["hinweis"] = "Stand schon in der Vorwoche zur Auswahl, zählt deshalb 80 %."
    liste.sort(key=lambda k: k["auffaelligkeit"], reverse=True)
    return liste


def auswahl(bericht, alle_berichte, paket, vorwoche_typ=None, kurz=lambda n: n, erstellt=None, vorwoche_gezeigt=()):
    alle = kandidaten(bericht, alle_berichte, paket, vorwoche_typ, kurz, vorwoche_gezeigt=vorwoche_gezeigt)
    top = alle[:3]
    return {"saison": bericht["saison"], "spieltag": bericht["spieltag"], "erstellt": erstellt,
            "kandidaten": top, "empfehlung": top[0]["typ"] if top else None,
            "weitere": [{"typ": k["typ"], "zahl": k["zahl"], "auffaelligkeit": k["auffaelligkeit"]} for k in alle[3:]],
            "regeln": REGELN}


def als_markdown(d):
    """Block für das Social-Paket (Sonntag) und den Newsletter (Dienstag)."""
    teile = ["## Kandidaten „Zahl der Woche“ (Newsletter, Mittwoch)", ""]
    if not d["kandidaten"]:
        return "\n".join(teile + ["Keine Kandidaten – zu wenige abgerechnete Spiele.", ""])
    for i, k in enumerate(d["kandidaten"], 1):
        teile.append(f"{i}. **{k['zahl']}** – {k['satz']} ({k['bezug']}, Auffälligkeit {_k(k['auffaelligkeit'], 2)})")
        teile.append(f"   - Rechenweg: " + "; ".join(k["rechenweg"]))
        teile.append(f"   - Quelle: `{k['quelle']}`")
        if k.get("hinweis"):
            teile.append(f"   - {k['hinweis']}")
    e = d["kandidaten"][0]
    teile += ["", f"Empfehlung: Kandidat 1 (**{e['zahl']}**), weil er nach unserer offenen Regel am auffälligsten ist. "
              "Die Redaktion entscheidet. [AUS DER REDAKTION: Kandidat wählen oder eigene Zahl]", ""]
    return "\n".join(teile)


def lauf(saison_txt, nr, wurzel=".", kurz=lambda n: n, erstellt=None, schreiben=True):
    ordner = os.path.join(wurzel, "data", "nachberichte", saison_txt)

    def lade(pfad):
        with open(pfad, encoding="utf-8") as f:
            return json.load(f)

    bericht = lade(os.path.join(ordner, f"{nr:02d}.json"))
    alle = [lade(os.path.join(ordner, n)) for n in sorted(os.listdir(ordner))
            if n.endswith(".json") and int(n[:2]) <= nr]
    paket_pfad = os.path.join(wurzel, "data", "spieltage", saison_txt, f"{nr:02d}.json")
    paket = lade(paket_pfad) if os.path.exists(paket_pfad) else {"spiele": []}
    ziel_ordner = os.path.join(wurzel, "data", "zahl-der-woche", saison_txt)
    vorwoche = os.path.join(ziel_ordner, f"{nr - 1:02d}.json")
    alt = lade(vorwoche) if os.path.exists(vorwoche) else {}
    d = auswahl(bericht, alle, paket, alt.get("empfehlung"), kurz, erstellt,
                tuple(k["typ"] for k in alt.get("kandidaten", [])))
    if schreiben:
        os.makedirs(ziel_ordner, exist_ok=True)
        with open(os.path.join(ziel_ordner, f"{nr:02d}.json"), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    return d
