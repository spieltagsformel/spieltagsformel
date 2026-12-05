# Modell-Wächter 2026/27

**Stand:** 37 beendete Spiele aus Spieltag 8, 9, 10, 11, 12 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 37 | 0,179 | 0,560 | 22 | 26 % |
| Markt | 37 | 0,182 | 0,568 | 21 | 22 % |
| Dixon-Coles v0.2 | 37 | 0,188 | 0,582 | 21 | 22 % |

Tatsächliche Remis: 10 von 37. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 18 | 14 % | 11 % |
| 20–40 % | 62 | 28 % | 26 % |
| 40–60 % | 23 | 50 % | 57 % |
| 60–80 % | 7 | 69 % | 86 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
