# Modell-Wächter 2026/27

**Stand:** 36 beendete Spiele aus Spieltag 8, 9, 10, 11 · **Ampel:** 🟢 Alles im Rahmen

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 36 | 0,184 | 0,574 | 21 | 26 % |
| Markt | 36 | 0,186 | 0,583 | 20 | 22 % |
| Dixon-Coles v0.2 | 36 | 0,193 | 0,597 | 20 | 23 % |

Tatsächliche Remis: 10 von 36. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 16 | 14 % | 12 % |
| 20–40 % | 62 | 28 % | 26 % |
| 40–60 % | 23 | 50 % | 57 % |
| 60–80 % | 6 | 67 % | 83 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
