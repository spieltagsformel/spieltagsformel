# Social-Paket · Nachbericht 11. Spieltag 2026/27

Grundlage: `entwuerfe/redaktion/nachbericht-2026-27-11.md`, `data/nachberichte/2026-27/11.json`, `data/spieltage/2026-27/11.json`, `data/clean/spiele_2026.csv`. Absender „wir“ / „die Formel“. Veröffentlichung nur durch den Gründer. Zeichenzahlen der X-Posts sind geprüft (inkl. Link).

---

## 1 · Bilanz des Spieltags

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 30.11., 12:30 Uhr
Hook: 11. Spieltag abgerechnet: 3 von 9.
Text:
> 11. Spieltag abgerechnet: Die Formel lag bei 3 von 9 Spielen richtig, der Markt bei 2, die Tabellen-Regel bei 3.
>
> Vier Remis – getippt hat die Formel keins.
>
> RPS (kleiner ist besser): Formel 0,225, Markt 0,224. Praktisch Unentschieden.
>
> spieltagsformel.de

Grafik-Briefing: Vorhanden ist nur die Vorher-Grafik `grafik/ausgabe/spieltag-11-4x5.png` (Wahrscheinlichkeiten vor dem Spieltag). Für den Nachbericht in Canva „Spieltagsformel“ eine 4:5-Abrechnungsgrafik bauen: 9 Zeilen „Spiel · Ergebnis · Formel ✓/✗ · Markt ✓/✗“, oben groß „3 von 9“, darunter klein „Markt 2 · Tabellen-Regel 3“. Farben: Treffer Elektroblau #2F5BFF, daneben Koralle #FF5A5F (✓/✗ zusätzlich als Symbol, nicht nur über Farbe). Quellenzeile: „OpenLigaDB (ODbL), eigene Berechnung · Wahrscheinlichkeiten, keine Wettempfehlung“.
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 2 · Die Formel lag daneben

Kanal: X | Format: Text + Grafik | Veröffentlichung: Montag, 30.11., 18:30 Uhr
Hook: Die Formel lag daneben: 75 % für Bayern in Hamburg. Ergebnis: 0:0.
Text:
> Die Formel lag daneben: 75 % für Bayern beim HSV. Ergebnis: 0:0.
>
> Fürs Remis hatten wir 18 % berechnet, der Markt auch. Dazu kam Rot für Kimmich vor der Pause – davon wusste unsere Prognose nichts.
>
> Die Abrechnung: spieltagsformel.de

Grafik-Briefing: Ausschnitt der HSV-Bayern-Zeile aus `grafik/ausgabe/spieltag-11-4x5.png` (7 % · 18 % · 75 %) mit Stempel „0:0“ in Koralle dunkel #C8323A. Kopfzeile „DIE FORMEL LAG DANEBEN“. Vor dem Posten prüfen, ob in der Grafik im schmalen Heim-Balken die „7 %“ lesbar sind; sonst in Canva setzen. Quellenzeile: „Prognose: eigene Berechnung · Spielszene: ZDFheute-Liveticker“.
CTA: Die Abrechnung: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 3 · Eine überraschende Zahl

Kanal: X | Format: Text | Veröffentlichung: Dienstag, 1.12., 12:30 Uhr
Hook: 0 von 36.
Text:
> 0 von 36.
>
> In keinem der bisher 36 abgerechneten Spiele hat die Formel ein Remis als wahrscheinlichsten Ausgang gesehen. Unentschieden endeten 10.
>
> Der Markt übrigens auch 0-mal. Warum Remis die Schwachstelle sind: spieltagsformel.de

Grafik-Briefing: optional, Canva „Spieltagsformel“: 36 Kästchen im Raster, 10 davon in Tinte #111111 (Remis), Rest hell; große Zahl „0“ in JetBrains Mono, darunter „Remis-Vorhersagen der Formel“. Quelle: OpenLigaDB (ODbL), eigene Berechnung.
CTA: spieltagsformel.de
Kennzeichnung nötig: nein

---

## 4 · Instagram – Bilanz

Kanal: Instagram | Format: Feed-Grafik 4:5 (Karussell, 2 Folien) | Veröffentlichung: Montag, 30.11., 18:00 Uhr
Hook: Vier Remis an einem Spieltag – und die Formel hat keins kommen sehen.
Text:
> Vier Remis an einem Spieltag – und die Formel hat keins kommen sehen.
>
> Die Abrechnung des 11. Spieltags:
> Formel 3 von 9 · Markt 2 von 9 · Tabellen-Regel 3 von 9
>
> Den Treffer Vorsprung holt die Formel in Paderborn: 48 % für Paderborn, der Markt sah Schalke vorn. Es wurde ein 8:1.
>
> Daneben lag sie beim 0:0 zwischen HSV und Bayern (Remis laut Formel: 18 %).
>
> Nach 36 Spielen: Formel 21, Markt 20. Beim RPS praktisch Unentschieden.
>
> Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
>
> #Bundesliga #BundesligaInZahlen #Fußballstatistik #Datenanalyse #Spieltagsformel

Grafik-Briefing: Folie 1 = Abrechnungsgrafik aus Post 1 (Canva-Vorlage 4:5). Folie 2 = Bilanzkarte „Seit Start: 36 Spiele · Formel 21 · Markt 20 · Tabellen-Regel 19“ in den Markenfarben.
CTA: Die ganze Abrechnung: spieltagsformel.de (Link in der Bio)
Kennzeichnung nötig: nein

---

## Kandidaten „Zahl der Woche“ (Newsletter, Mittwoch)

1. **0 von 36** – kein einziges Remis als wahrscheinlichster Ausgang der Formel, bei 10 tatsächlichen Unentschieden. Quelle: `data/nachberichte/2026-27/11.json` (Block `bilanz_seit_start`: `formel.remis_getippt`, `ergebnisse.remis`).
2. **28 %** – die höchste Remis-Wahrscheinlichkeit, die die Formel am 11. Spieltag vergeben hat (Freiburg – Leipzig). Das Spiel endete 2:2. Quelle: `data/nachberichte/2026-27/11.json` (Spiel 83249, `formel.p`).
3. **8:1** – Paderborn gegen Schalke, das einzige Spiel des Spieltags, bei dem Formel (48 % für Paderborn) und Markt (38 % für Schalke) verschiedene Favoriten hatten. Quelle: `data/nachberichte/2026-27/11.json` (Spiel 83254) und `data/clean/spiele_2026.csv`.

Empfehlung: Kandidat 1 – er passt zur Rubrik „Modell-Logbuch“ und knüpft an den Remis-Spieltag an.
