# Modell-Wächter 2026/27

**Stand:** 54 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 54 | 0,206 | 0,587 | 29 | 26 % |
| Markt | 54 | 0,198 | 0,573 | 28 | 22 % |
| Dixon-Coles v0.2 | 54 | 0,212 | 0,602 | 28 | 22 % |

Tatsächliche Remis: 12 von 54. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 25 | 14 % | 20 % |
| 20–40 % | 90 | 27 % | 26 % |
| 40–60 % | 33 | 50 % | 48 % |
| 60–80 % | 13 | 67 % | 77 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
