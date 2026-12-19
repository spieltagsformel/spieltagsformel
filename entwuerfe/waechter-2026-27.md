# Modell-Wächter 2026/27

**Stand:** 55 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13, 14 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 55 | 0,203 | 0,578 | 30 | 26 % |
| Markt | 55 | 0,195 | 0,565 | 29 | 22 % |
| Dixon-Coles v0.2 | 55 | 0,209 | 0,592 | 29 | 22 % |

Tatsächliche Remis: 12 von 55. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 27 | 14 % | 19 % |
| 20–40 % | 90 | 27 % | 26 % |
| 40–60 % | 33 | 50 % | 48 % |
| 60–80 % | 14 | 68 % | 79 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
