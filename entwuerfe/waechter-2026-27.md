# Modell-Wächter 2026/27

**Stand:** 63 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13, 14 · **Ampel:** 🟡 Hinweis

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Meldungen

- **Hinweis:** Letzte 3 Spieltage: Formel hinter dem Markt (RPS 0.225 gegen 0.193) – beobachten, nichts ändern.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 63 | 0,201 | 0,577 | 35 | 26 % |
| Markt | 63 | 0,189 | 0,553 | 35 | 22 % |
| Dixon-Coles v0.2 | 63 | 0,206 | 0,588 | 34 | 22 % |

Tatsächliche Remis: 14 von 63. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 28 | 14 % | 18 % |
| 20–40 % | 107 | 28 % | 26 % |
| 40–60 % | 39 | 49 % | 49 % |
| 60–80 % | 14 | 68 % | 79 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
