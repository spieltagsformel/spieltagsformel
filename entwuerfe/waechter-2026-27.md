# Modell-Wächter 2026/27

**Stand:** 28 beendete Spiele aus Spieltag 8, 9, 10, 11 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 28 | 0,169 | 0,529 | 18 | 26 % |
| Markt | 28 | 0,174 | 0,542 | 18 | 22 % |
| Dixon-Coles v0.2 | 28 | 0,178 | 0,546 | 17 | 23 % |

Tatsächliche Remis: 7 von 28. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 14 | 15 % | 7 % |
| 20–40 % | 47 | 28 % | 26 % |
| 40–60 % | 17 | 51 % | 59 % |
| 60–80 % | 5 | 66 % | 100 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
