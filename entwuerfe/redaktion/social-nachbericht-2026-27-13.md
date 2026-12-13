# Social-Paket · Nachbericht 13. Spieltag 2026/27

Grundlage: `entwuerfe/redaktion/nachbericht-2026-27-13.md`, `data/nachberichte/2026-27/13.json`, `data/spieltage/2026-27/13.json`, `data/zahl-der-woche/2026-27/13.json`, `data/clean/spiele_2026.csv`. Absender „wir“ / „die Formel“. Veröffentlichung nur durch den Gründer. Zeichenzahlen der X-Posts sind geprüft (inkl. Link).

---

## 1 · Bilanz des Spieltags

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 14.12., 12:30 Uhr
Hook: 13. Spieltag abgerechnet: Die Tabellen-Regel schlägt beide.
Text:
> 13. Spieltag abgerechnet: Die Tabellen-Regel schlägt beide.
>
> Formel 3 von 9, Markt 3 von 9, „der besser Platzierte gewinnt“ 5 von 9.
>
> RPS (kleiner ist besser): Formel 0,283, Markt 0,240. Klarer Punkt für den Markt.
>
> spieltagsformel.de

Grafik-Briefing: Vorhanden ist nur die Vorher-Grafik `grafik/ausgabe/spieltag-13-4x5.png` (Wahrscheinlichkeiten vor dem Spieltag). Für den Nachbericht in Canva „Spieltagsformel“ eine 4:5-Abrechnungsgrafik bauen: 9 Zeilen „Spiel · Ergebnis · Formel ✓/✗ · Markt ✓/✗ · Regel ✓/✗“, oben groß „3 von 9“, darunter klein „Markt 3 · Tabellen-Regel 5“. Farben: Treffer Elektroblau #2F5BFF, daneben Koralle #FF5A5F (✓/✗ zusätzlich als Symbol, nicht nur über Farbe). Quellenzeile: „OpenLigaDB (ODbL), eigene Berechnung · Wahrscheinlichkeiten, keine Wettempfehlung“.
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 2 · Die Formel lag daneben

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 14.12., 18:30 Uhr
Hook: Die Formel lag daneben: 12 % für Hoffenheim gegen Bayern. Ergebnis: 3:1.
Text:
> Die Formel lag daneben: 12 % für Hoffenheim gegen Bayern. Ergebnis: 3:1.
>
> Der Markt gab Hoffenheim 27 %. Laut bundesliga.com hatte Hoffenheim auch die klar besseren Chancen – eher Fehleinschätzung als Pech. Wir rechnen nach.
>
> Die Abrechnung: spieltagsformel.de

Grafik-Briefing: Ausschnitt der Hoffenheim-Bayern-Zeile aus `grafik/ausgabe/spieltag-13-4x5.png` (Formel 12 % · 22 % · 66 %) mit Stempel „3:1“ in Koralle dunkel #C8323A. Kopfzeile „DIE FORMEL LAG DANEBEN“. Vor dem Posten prüfen, ob die „12 %“ im schmalen Heim-Balken lesbar sind; sonst in Canva setzen. Quellenzeile: „Prognose: eigene Berechnung · Spielverlauf: bundesliga.com“.
CTA: Die Abrechnung: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 3 · Eine überraschende Zahl

Kanal: X | Format: Text + Grafik | Veröffentlichung: Dienstag, 15.12., 12:30 Uhr
Hook: 39 statt 29,2.
Text:
> 39 statt 29,2.
>
> So viele Tore fielen am 13. Spieltag – und so viele hatte unser Vergleichsmodell Dixon-Coles erwartet. 9,8 Tore mehr als gedacht, in nur 9 Spielen.
>
> Torfestival, rechnerisch belegt: spieltagsformel.de

Grafik-Briefing: Canva „Spieltagsformel“, 4:5: zwei Säulen „erwartet 29,2“ (Grau #5A5A5A) und „gefallen 39“ (Elektroblau #2F5BFF), Zahlen in JetBrains Mono, darunter „Tore am 13. Spieltag · 9 Spiele“. Quelle: OpenLigaDB (ODbL), eigene Berechnung (Dixon-Coles v0.2).
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 4 · Instagram – Bilanz

Kanal: Instagram | Format: Feed-Grafik 4:5 (Karussell, 2 Folien) | Veröffentlichung: Montag, 14.12., 18:00 Uhr
Hook: Formel 3, Markt 3 – und die simpelste Regel der Welt holt 5.
Text:
> Formel 3, Markt 3 – und die simpelste Regel der Welt holt 5.
>
> Die Abrechnung des 13. Spieltags:
> Formel 3 von 9 · Markt 3 von 9 · Tabellen-Regel 5 von 9
>
> Der teuerste Fehler: Hoffenheim schlägt Bayern 3:1. Die Formel hatte dafür nur 12 % übrig, der Markt 27 %.
>
> Nach 54 Spielen: Formel 29 Treffer, Markt 28, Tabellen-Regel 29. Beim RPS praktisch Unentschieden.
>
> Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
>
> #Bundesliga #BundesligaInZahlen #Fußballstatistik #Datenanalyse #Spieltagsformel

Grafik-Briefing: Folie 1 = Abrechnungsgrafik aus Post 1 (Canva-Vorlage 4:5). Folie 2 = Bilanzkarte „Seit Start: 54 Spiele · Formel 29 · Markt 28 · Tabellen-Regel 29“ in den Markenfarben.
CTA: Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
Kennzeichnung nötig: nein

---

## Kandidaten „Zahl der Woche“ (Newsletter, Mittwoch)

1. **39 statt 29,2** – Tore in 9 Spielen am 13. Spieltag. Unser Vergleichsmodell (Dixon-Coles) hatte 29,2 erwartet, es fielen also 9,8 Tore mehr. (Spieltag, Auffälligkeit 0,90)
   - Rechenweg: Gefallene Tore: Summe über 9 Spiele = 39; Erwartete Tore: Summe aus erwartete_tore (Heim + Gast) = 29,21
   - Quelle: `data/nachberichte/2026-27/13.json → spiele[].tore; data/spieltage/2026-27/13.json → spiele[].erwartete_tore`
2. **15 Prozentpunkte** – so weit lagen Formel (66 %) und Markt (51 %) bei Hoffenheim – Bayern beim Auswärtssieg auseinander, mehr als bei jedem anderen Spiel. Am Ende (3:1) lag der Markt näher dran. (Spieltag, Auffälligkeit 0,75)
   - Rechenweg: Für jedes Spiel und jeden Ausgang: |Formel − Markt|; Größter Abstand: Hoffenheim – Bayern, Auswärtssieg: 66 % − 51 %; Näher dran = höhere Wahrscheinlichkeit für den eingetretenen Ausgang (Heimsieg): Formel 12 %, Markt 27 %
   - Quelle: `data/nachberichte/2026-27/13.json → spiele[].formel.p, spiele[].markt.p`
3. **12 %** – so viel gab die Formel dem Heimsieg von Hoffenheim gegen Bayern (3:1), der niedrigste Wert für einen eingetretenen Ausgang am 13. Spieltag. Der Markt hatte 27 %. (Spieltag, Auffälligkeit 0,59)
   - Rechenweg: Für jedes Spiel: Formel-Wahrscheinlichkeit des eingetretenen Ausgangs (Heimsieg); Kleinster Wert am Spieltag: Hoffenheim – Bayern mit 12 %
   - Quelle: `data/nachberichte/2026-27/13.json → zusammenfassung.daneben.formel.p_ergebnis`

Empfehlung: Kandidat 1 (**39 statt 29,2**), weil er nach unserer offenen Regel am auffälligsten ist. Die Redaktion entscheidet. [AUS DER REDAKTION: Kandidat wählen oder eigene Zahl]

