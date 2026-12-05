# Modell-Wächter 2026/27

**Stand:** 43 beendete Spiele aus Spieltag 8, 9, 10, 11, 12 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 43 | 0,187 | 0,567 | 25 | 26 % |
| Markt | 43 | 0,188 | 0,571 | 24 | 22 % |
| Dixon-Coles v0.2 | 43 | 0,196 | 0,588 | 24 | 22 % |

Tatsächliche Remis: 11 von 43. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 20 | 14 % | 15 % |
| 20–40 % | 72 | 28 % | 25 % |
| 40–60 % | 27 | 50 % | 56 % |
| 60–80 % | 9 | 68 % | 78 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
