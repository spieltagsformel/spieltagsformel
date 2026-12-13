# Modell-Wächter 2026/27

**Stand:** 53 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 53 | 0,207 | 0,592 | 28 | 26 % |
| Markt | 53 | 0,199 | 0,577 | 27 | 22 % |
| Dixon-Coles v0.2 | 53 | 0,212 | 0,604 | 27 | 22 % |

Tatsächliche Remis: 12 von 53. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 25 | 14 % | 20 % |
| 20–40 % | 88 | 27 % | 26 % |
| 40–60 % | 32 | 50 % | 47 % |
| 60–80 % | 13 | 67 % | 77 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
