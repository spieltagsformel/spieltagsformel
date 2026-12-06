# Social-Paket · Nachbericht 12. Spieltag 2026/27

Grundlage: `entwuerfe/redaktion/nachbericht-2026-27-12.md`, `data/nachberichte/2026-27/12.json`, `data/spieltage/2026-27/12.json`, `data/clean/spiele_2026.csv`. Absender „wir“ / „die Formel“. Veröffentlichung nur durch den Gründer. Zeichenzahlen der X-Posts sind geprüft (inkl. Link).

---

## 1 · Bilanz des Spieltags

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 7.12., 12:30 Uhr
Hook: 12. Spieltag abgerechnet: dreimal 5 von 9.
Text:
> 12. Spieltag abgerechnet: Formel 5 von 9, Markt 5 von 9, Tabellen-Regel 5 von 9.
>
> RPS (kleiner ist besser): Formel 0,218, Markt 0,203. Praktisch Unentschieden – der Markt lag bei den Ausreißern weniger daneben.
>
> spieltagsformel.de

Grafik-Briefing: Vorhanden ist nur die Vorher-Grafik `grafik/ausgabe/spieltag-12-4x5.png` (Wahrscheinlichkeiten vor dem Spieltag). Für den Nachbericht in Canva „Spieltagsformel“ eine 4:5-Abrechnungsgrafik bauen: 9 Zeilen „Spiel · Ergebnis · Formel ✓/✗ · Markt ✓/✗“, oben groß „5 von 9“, darunter klein „Markt 5 · Tabellen-Regel 5“. Farben: Treffer Elektroblau #2F5BFF, daneben Koralle #FF5A5F (✓/✗ zusätzlich als Symbol, nicht nur über Farbe). Quellenzeile: „OpenLigaDB (ODbL), eigene Berechnung · Wahrscheinlichkeiten, keine Wettempfehlung“.
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 2 · Die Formel lag daneben

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 7.12., 18:30 Uhr
Hook: Die Formel lag daneben: 15 % für Mainz in Leipzig. Ergebnis: 1:3.
Text:
> Die Formel lag daneben: 15 % für einen Mainzer Sieg in Leipzig. Ergebnis: 1:3.
>
> Der Markt gab Mainz 22 %. Zwei späte Tore in der 83. und 85. Minute – und wir rechnen nach.
>
> Die Abrechnung: spieltagsformel.de

Grafik-Briefing: Ausschnitt der Leipzig-Mainz-Zeile aus `grafik/ausgabe/spieltag-12-4x5.png` (60 % · 24 % · 15 %) mit Stempel „1:3“ in Koralle dunkel #C8323A. Kopfzeile „DIE FORMEL LAG DANEBEN“. Vor dem Posten prüfen, ob die „15 %“ im schmalen Gast-Balken lesbar sind; sonst in Canva setzen. Quellenzeile: „Prognose: eigene Berechnung · Spielverlauf: bundesliga.com“.
CTA: Die Abrechnung: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 3 · Eine überraschende Zahl

Kanal: X | Format: Text | Veröffentlichung: Dienstag, 8.12., 12:30 Uhr
Hook: 0,190 zu 0,190.
Text:
> 0,190 zu 0,190.
>
> Nach 45 Spielen steht der RPS von Formel und Markt gleich – auf drei Nachkommastellen. Bei den Treffern: Formel 26, Markt 25.
>
> Ein Elo-Modell gegen die Weisheit des Marktes, und keiner kommt weg. Mehr: spieltagsformel.de

Grafik-Briefing: optional, Canva „Spieltagsformel“: zwei gleich hohe Säulen „Formel“ (Elektroblau #2F5BFF) und „Markt“ (Tinte #111111), darüber in JetBrains Mono „0,190“ und „0,190“, darunter „RPS nach 45 Spielen · kleiner ist besser“. Quelle: OpenLigaDB (ODbL), The Odds API, eigene Berechnung.
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 4 · Instagram – Bilanz

Kanal: Instagram | Format: Feed-Grafik 4:5 (Karussell, 2 Folien) | Veröffentlichung: Montag, 7.12., 18:00 Uhr
Hook: Dreimal 5 von 9 – und trotzdem hat einer gewonnen.
Text:
> Dreimal 5 von 9 – und trotzdem hat einer gewonnen.
>
> Die Abrechnung des 12. Spieltags:
> Formel 5 von 9 · Markt 5 von 9 · Tabellen-Regel 5 von 9
>
> Beim RPS liegt der Markt hauchdünn vorn: Bei den Überraschungen in Leipzig (1:3 gegen Mainz) und Elversberg (5:2 gegen Stuttgart) war er etwas mutiger als die Formel.
>
> Nach 45 Spielen: Formel 26 Treffer, Markt 25. Beim RPS gleichauf.
>
> Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
>
> #Bundesliga #BundesligaInZahlen #Fußballstatistik #Datenanalyse #Spieltagsformel

Grafik-Briefing: Folie 1 = Abrechnungsgrafik aus Post 1 (Canva-Vorlage 4:5). Folie 2 = Bilanzkarte „Seit Start: 45 Spiele · Formel 26 · Markt 25 · Tabellen-Regel 24“ in den Markenfarben.
CTA: Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
Kennzeichnung nötig: nein

---

## Kandidaten „Zahl der Woche“ (Newsletter, Mittwoch)

1. **0,190 zu 0,190** – RPS von Formel und Markt nach 45 Spielen, gleich auf drei Nachkommastellen. Quelle: `data/nachberichte/2026-27/12.json` (Block `bilanz_seit_start`: `formel.rps`, `markt.rps`).
2. **0 von 45** – kein einziges Remis als wahrscheinlichster Ausgang der Formel, bei 11 tatsächlichen Unentschieden. Quelle: `data/nachberichte/2026-27/12.json` (Block `bilanz_seit_start`: `formel.remis_getippt`, `ergebnisse.remis`).
3. **15 %** – so viel gab die Formel dem Mainzer Sieg in Leipzig, der niedrigste Wert für einen tatsächlich eingetretenen Ausgang am 12. Spieltag. Quelle: `data/nachberichte/2026-27/12.json` (`zusammenfassung.daneben`, `formel.p_ergebnis`).

Empfehlung: Kandidat 1 – er erzählt die Geschichte „Formel gegen Markt“ auf einen Blick und passt zur Rubrik „Modell-Logbuch“.
