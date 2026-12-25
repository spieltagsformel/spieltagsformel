# Das 100-€-Experiment – Rechenregeln

**Rein rechnerisch, kein echtes Geld, keine Wettempfehlung.** 18+ · Glücksspiel kann süchtig machen · Hilfe: [check-dein-spiel.de](https://www.check-dein-spiel.de)

**Version 1.0 · festgelegt am 25.12.2026, vor dem ersten abgerechneten Spieltag.** Gültig bis Saisonende 2026/27. Für die beiden Vergleichskonten gelten zusätzlich die Regeln in [VERGLEICHSMASSSTAEBE.md](VERGLEICHSMASSSTAEBE.md), Abschnitt 5.

## Konten

Jedes Konto startet mit **100 €** am ersten Spieltag nach der Winterpause (Saison 2026/27: Spieltag 15).

| Konto | Regel |
|---|---|
| A · Favoritenfan | 10 € auf den wahrscheinlichsten Ausgang der Formel, bei jedem Spiel |
| B · Der Vorsichtige | 5 % des Kontostands vor dem Spieltag auf den wahrscheinlichsten Ausgang der Formel, bei jedem Spiel |
| C · Value-Jäger | Nur wenn Formel-Wahrscheinlichkeit × Durchschnittsquote größer als 1,05 ist. Gesetzt wird auf den Ausgang mit dem größten Wert, Einsatz ist ein Viertel des Kelly-Anteils vom Kontostand vor dem Spieltag: ¼ × (p × q − 1) / (q − 1) |
| T · Tabellen-Regel | 10 € auf den Tipp der Tabellen-Regel |
| G · Community | 10 € auf den Tipp der Community-Abstimmung, nur bei mindestens 10 Stimmen |

## Abrechnung

- **Quote:** die durchschnittliche Marktquote über alle Buchmacher beim letzten Abruf vor dem Anpfiff (The Odds API). Fehlt sie für ein Spiel, gibt es dort keinen Einsatz.
- **Wahrscheinlichkeiten der Formel:** der Stand, der vor dem Anpfiff eingefroren wurde (Datenpaket im Repository).
- **Reihenfolge:** Die Einsätze eines Spieltags werden in Anstoß-Reihenfolge vom Kontostand vor dem Spieltag abgezogen. Gewinne kommen erst nach dem Spieltag dazu. Reicht das Geld nicht, wird nur der Rest eingesetzt. Beträge werden auf volle Cent abgerundet.
- **Pleite:** Liegt ein Konto nach einem Spieltag unter 10 €, setzt es nicht mehr. Der Spieltag wird festgehalten.
- **Kennzahlen:** Kontostand, Rendite (gegenüber 100 € Start), Rendite je Einsatz (Gewinn oder Verlust geteilt durch alle Einsätze) und größter Rückgang (tiefster Fall vom bisherigen Höchststand).
- Ein abgerechneter Spieltag wird **nie neu berechnet**.

## Was öffentlich ist und was nicht

- Öffentlich: je Konto und Spieltag Einsatzsumme, Auszahlung, Kontostand und Kennzahlen (`data/experiment/<saison>/<nr>.json`).
- Nicht öffentlich: die Quoten selbst. Wir dürfen Quotendaten nicht weitergeben und zeigen keine Quoten neben Spielen. Sie liegen nur verschlüsselt im Repository (`quoten-<nr>.enc`). Der Schlüssel ist ein GitHub-Secret.
- Code: `pipeline/experiment.py` (Regeln), `pipeline/tresor.py` (Verschlüsselung), Tests in `tests/test_experiment.py`.
