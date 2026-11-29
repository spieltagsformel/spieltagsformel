# Modell-Wächter 2026/27

**Stand:** 33 beendete Spiele aus Spieltag 8, 9, 10, 11 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 33 | 0,172 | 0,549 | 21 | 26 % |
| Markt | 33 | 0,176 | 0,562 | 20 | 22 % |
| Dixon-Coles v0.2 | 33 | 0,181 | 0,572 | 20 | 23 % |

Tatsächliche Remis: 9 von 33. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 16 | 14 % | 12 % |
| 20–40 % | 55 | 28 % | 24 % |
| 40–60 % | 21 | 50 % | 62 % |
| 60–80 % | 6 | 67 % | 83 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
