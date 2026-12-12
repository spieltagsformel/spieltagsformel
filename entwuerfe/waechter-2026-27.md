# Modell-Wächter 2026/27

**Stand:** 51 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 51 | 0,198 | 0,578 | 28 | 26 % |
| Markt | 51 | 0,193 | 0,570 | 27 | 22 % |
| Dixon-Coles v0.2 | 51 | 0,204 | 0,592 | 27 | 23 % |

Tatsächliche Remis: 12 von 51. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 24 | 14 % | 17 % |
| 20–40 % | 84 | 27 % | 26 % |
| 40–60 % | 32 | 50 % | 47 % |
| 60–80 % | 12 | 67 % | 83 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
