# Modell-Wächter 2026/27

**Stand:** 46 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 46 | 0,195 | 0,574 | 26 | 26 % |
| Markt | 46 | 0,193 | 0,572 | 25 | 22 % |
| Dixon-Coles v0.2 | 46 | 0,203 | 0,594 | 25 | 23 % |

Tatsächliche Remis: 11 von 46. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 22 | 14 % | 18 % |
| 20–40 % | 76 | 27 % | 25 % |
| 40–60 % | 29 | 50 % | 52 % |
| 60–80 % | 10 | 68 % | 80 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
