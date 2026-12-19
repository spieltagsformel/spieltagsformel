# Modell-Wächter 2026/27

**Stand:** 59 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13, 14 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 59 | 0,198 | 0,578 | 32 | 26 % |
| Markt | 59 | 0,190 | 0,564 | 31 | 22 % |
| Dixon-Coles v0.2 | 59 | 0,204 | 0,592 | 31 | 22 % |

Tatsächliche Remis: 14 von 59. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 28 | 14 % | 18 % |
| 20–40 % | 97 | 27 % | 26 % |
| 40–60 % | 37 | 50 % | 49 % |
| 60–80 % | 14 | 68 % | 79 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
