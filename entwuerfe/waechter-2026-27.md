# Modell-Wächter 2026/27

**Stand:** 60 beendete Spiele aus Spieltag 8, 9, 10, 11, 12, 13, 14 · **Ampel:** 🟡 Hinweis

Der Wächter ändert nichts am Modell. Er meldet nur – entschieden wird im Modell-Logbuch, frühestens nach mehreren Spieltagen.

## Meldungen

- **Hinweis:** Letzte 3 Spieltage: Formel hinter dem Markt (RPS 0.225 gegen 0.195) – beobachten, nichts ändern.

## Bilanz

| Modell | Spiele | RPS | Brier | Treffer | Ø Remis |
|---|---|---|---|---|---|
| Formel | 60 | 0,200 | 0,580 | 32 | 26 % |
| Markt | 60 | 0,190 | 0,560 | 32 | 22 % |
| Dixon-Coles v0.2 | 60 | 0,205 | 0,592 | 32 | 22 % |

Tatsächliche Remis: 14 von 60. RPS und Brier: kleiner ist besser.

## Kalibrierung der Formel

Wie oft trat ein Ausgang ein, dem die Formel eine bestimmte Wahrscheinlichkeit gab? Gut kalibriert heißt: beide Spalten ähnlich.

| Stufe | Anzahl | vorhergesagt | eingetreten |
|---|---|---|---|
| 0–20 % | 28 | 14 % | 18 % |
| 20–40 % | 99 | 27 % | 26 % |
| 40–60 % | 38 | 50 % | 47 % |
| 60–80 % | 14 | 68 % | 79 % |
| 80–100 % | 1 | 82 % | 0 % |

*Schwellen und Regeln: `pipeline/waechter.py` (SCHWELLEN). Wenige Spiele = großer Zufall; unter 15 Werten je Stufe wird nicht gewarnt.*
