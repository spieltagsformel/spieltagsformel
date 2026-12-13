---
title: "Bundesliga, 13. Spieltag: 3 von 9 – Hoffenheim erwischt die Formel bei 12 % kalt"
description: "Nachbericht zum 13. Spieltag: Formel und Markt je 3 von 9, die Tabellen-Regel 5. Hoffenheim schlägt Bayern 3:1 – die Formel hatte 12 % übrig."
saison: 2026-27
spieltag: 13
modellversion: elo-0.1
datum: 2026-12-14
---

<!-- Redaktionsfassung von entwuerfe/nachbericht-2026-27-13.md · Zahlen aus data/nachberichte/2026-27/13.json, data/spieltage/2026-27/13.json, data/zahl-der-woche/2026-27/13.json und data/clean/spiele_2026.csv -->
# 3 von 9 – Hoffenheim erwischt die Formel bei 12 % kalt

*Nachbericht zum 13. Spieltag 2026/27*

Die Formel lag bei **3 von 9** Spielen richtig, der Markt ebenfalls bei **3 von 9** – und die simple Tabellen-Regel bei **5 von 9**. Ein Spieltag mit 39 Toren, vier Auswärtssiegen und einem Hoffenheimer Abend, an dem die Formel lieber nicht so genau hingeschaut hätte.

## Die Abrechnung

| Spiel | Ergebnis | Formel | Markt | Tabellen-Regel |
|---|---|---|---|---|
| HSV – Schalke | 1:3 | Heimsieg (46 %) ✗ | Heimsieg (41 %) ✗ | Heimsieg ✗ |
| Dortmund – Augsburg | 4:2 | Heimsieg (66 %) ✓ | Heimsieg (62 %) ✓ | Heimsieg ✓ |
| Stuttgart – Union | 2:1 | Heimsieg (63 %) ✓ | Heimsieg (67 %) ✓ | Heimsieg ✓ |
| Köln – Leipzig | 4:1 | Auswärtssieg (53 %) ✗ | Auswärtssieg (51 %) ✗ | Auswärtssieg ✗ |
| Paderborn – Elversberg | 1:4 | Heimsieg (49 %) ✗ | Heimsieg (40 %) ✗ | Auswärtssieg ✓ |
| Gladbach – Frankfurt | 2:2 | Auswärtssieg (43 %) ✗ | Auswärtssieg (43 %) ✗ | Auswärtssieg ✗ |
| Mainz – Freiburg | 1:4 | Heimsieg (37 %) ✗ | Heimsieg (38 %) ✗ | Auswärtssieg ✓ |
| Hoffenheim – Bayern | 3:1 | Auswärtssieg (66 %) ✗ | Auswärtssieg (51 %) ✗ | Auswärtssieg ✗ |
| Bremen – Leverkusen | 0:3 | Auswärtssieg (52 %) ✓ | Auswärtssieg (51 %) ✓ | Auswärtssieg ✓ |

✓ = Ausgang getroffen (Heimsieg, Remis oder Auswärtssieg). In Klammern: die Wahrscheinlichkeit des vorhergesagten Ausgangs. Markt = margenbereinigte Durchschnittswerte, abgerufen vor dem jeweiligen Anpfiff.

## Wer lag näher dran?

Bei den Treffern steht es 3 zu 3. Der Ranked Probability Score (RPS) bewertet aber auch, wie überzeugt jemand danebenlag – kleiner ist besser. Diesmal: Formel **0,283**, Markt **0,240**. Das ist diesmal kein Fotofinish, sondern ein klarer Punktsieg für den Markt. Der Brier-Score (Skala 0 bis 2, kleiner ist besser) sagt dasselbe: Formel **0,682**, Markt **0,593**.

Den Unterschied macht fast allein ein Spiel: Hoffenheim – Bayern. Dort kassierte die Formel einen RPS von **0,605**, der Markt **0,397**. Auch bei Paderborn – Elversberg war der Markt vorsichtiger (Formel 0,410, Markt 0,294). Die Formel holte sich dafür ein paar kleine Punkte zurück, etwa bei Dortmund – Augsburg (0,065 gegen 0,090).

Ein einzelner Spieltag sagt wenig. Über die ganze Strecke bleibt es eng (siehe unten).

## Die Formel lag daneben

Bayern in Hoffenheim, Auswärtssieg **66 %**. Die Formel war sich so sicher wie sonst nur bei Dortmund – Augsburg. Hoffenheim gewann 3:1. Für einen Heimsieg hatte die Formel **12 %** übrig – der niedrigste Wert für einen eingetretenen Ausgang am ganzen Spieltag. Der Markt gab Hoffenheim **27 %**, also mehr als das Doppelte. Selbst unser Vergleichsmodell Dixon-Coles war mit **18 %** weniger überrascht.

Was sagen die Zahlen? Ein 12-%-Ereignis passiert ungefähr in einem von acht Fällen – kein Wunder, aber auch kein Ergebnis, bei dem man achselzuckend „Pech“ sagen kann. Zwischen Formel und Markt lagen beim Bayern-Sieg 15 Prozentpunkte, mehr als bei jedem anderen Spiel des Spieltags. Der Markt hat Hoffenheim offenbar deutlich mehr zugetraut als unser Elo-Modell, das vor allem auf die Ergebnisse der Vergangenheit schaut. Die Formel hat das Ergebnis zur Kenntnis genommen und prüft seitdem still, ob 12 % rückblickend nicht ein bisschen knapp bemessen waren.

Zum Spiel selbst: Laut [Spielbericht auf bundesliga.com](https://www.bundesliga.com/de/bundesliga/news/tsg-hoffenheim-fc-bayern-muenchen-spieltag-13-spielbericht-highlights-40409) brachte Adam Hložek Hoffenheim in der 19. Minute per Foulelfmeter in Führung, Nathaniel Brown glich zehn Minuten später aus. Kurz darauf vergab Hoffenheim einen zweiten Elfmeter. Nach der Pause war Hoffenheim das aktivere Team: Hložek traf in der 65. Minute erneut, Fisnik Asllani machte in der 85. Minute alles klar. Nach den xGoals-Werten derselben Quelle hatte Hoffenheim die klar besseren Chancen (4,62 zu 1,18). Das spricht eher für eine Fehleinschätzung als für Pech – Hoffenheim war an diesem Abend schlicht besser, als die Formel es für möglich hielt.

Fast genauso teuer: **Köln – Leipzig (4:1)**. Für den Kölner Heimsieg hatte die Formel **20 %** berechnet, der Markt **26 %**. RPS Formel 0,459, Markt 0,409. Zur Pause führte Köln schon 3:1.

[AUS DER REDAKTION: Spielszenen Köln – Leipzig nach Quelle ergänzen (Torschützen, wie das 3:1 bis zur Pause zustande kam). Vorschlag nach Prüfung z. B. bei bundesliga.com oder kicker: „Laut [Quelle] entschied Köln das Spiel schon in der ersten Hälfte: … Danach …“ – sonst den Absatz bei der Pausenführung belassen.]

Am sichersten richtig lag die Formel bei **Dortmund – Augsburg (4:2)** mit 66 % für den Heimsieg. Zur Pause stand es 4:0 – die zweite Hälfte hat Augsburg dann für sich entschieden, am Treffer änderte das nichts.

## Was die Zahlen zeigen

- **Torfestival:** 39 Tore in 9 Spielen. Unser Vergleichsmodell Dixon-Coles hatte zusammen 29,2 erwartet. Drei Gastmannschaften gewannen mit drei Toren Abstand: Elversberg in Paderborn (1:4), Freiburg in Mainz (1:4) und Leverkusen in Bremen (0:3).
- **Die Tabellen-Regel hatte ihren besten Tag:** „Der besser Platzierte gewinnt“ kam auf 5 von 9 und schlug damit Formel und Markt. Den Unterschied machten Paderborn – Elversberg und Mainz – Freiburg, wo beide Modelle auf den Gastgeber setzten. In Mainz war das ohnehin fast ein Münzwurf: Die Formel sah den Heimsieg bei 37 %, den Freiburger Sieg bei 35 %.
- **Das Remis-Problem bleibt:** Gladbach – Frankfurt endete 2:2. Ein Remis hatte niemand als wahrscheinlichsten Ausgang – die Formel gab ihm immerhin 28 %, der Markt 24 %. Deshalb lag die Formel bei diesem Spiel trotz Fehltipp beim RPS knapp vorn (0,135 gegen 0,146).
- **Bilanz seit Start (6 Spieltage, 54 Spiele):** Formel 29 Treffer, Markt 28, Tabellen-Regel 29. RPS kumuliert: Formel 0,206, Markt 0,198 – praktisch Unentschieden, mit leichtem Vorsprung für den Markt.

## Lernt die Formel etwas?

Noch nicht. Ein einzelnes 12-%-Ereignis ist kein Muster. Weiter im Blick bleiben zwei Dinge: In 54 Spielen hat die Formel kein einziges Mal ein Remis als wahrscheinlichsten Ausgang gesehen, tatsächlich endeten 12 unentschieden. Und die Kalibrierung im Modell-Wächter zeigt, dass Ausgänge, die die Formel als klar wahrscheinlich einstufte, bisher etwas häufiger eintraten als vorhergesagt – bei nur 13 Fällen in dieser Stufe ist das aber noch Zufallsbereich. Der Wächter steht auf Grün; eine Modelländerung leiten wir daraus nicht ab und schauen bei der Hinrunden-Bilanz genauer hin.

## Kontostand: 100-€-Experiment

Das rein rechnerische Experiment startet mit dem ersten Spieltag nach der Winterpause. Bis dahin üben wir die Abrechnung ohne Kontostand.

*Rechnerisches Experiment ohne echtes Geld · 18+ · Glücksspiel kann süchtig machen · Hilfe: check-dein-spiel.de*

## Aus der Redaktion

[AUS DER REDAKTION: eine persönliche Beobachtung zum Spieltag. Vorschlag: „Die Formel war bei Bayern so sicher wie selten – und genau dann tut ein Fehler am meisten weh. Der RPS bestraft nicht das Danebenliegen, sondern die Überzeugung, mit der man danebenliegt.“]

## Ausblick

Der 14. Spieltag ist der letzte vor der Winterpause. Er beginnt am Freitag mit Bayern gegen Bremen – die Formel wird sich nach Hoffenheim vermutlich zweimal überlegen, wie sicher sie sich ist. Am Samstagabend spielt Leipzig gegen Dortmund, am Sonntag empfängt Union Hoffenheim. Den Vorbericht mit allen Wahrscheinlichkeiten gibt es ab Donnerstag, den Newsletter am Mittwoch.

[AUS DER REDAKTION: Newsletter-Hinweis mit Anmeldelink. Vorschlag: „Du willst die Abrechnung jede Woche im Postfach? Melde dich für unseren Newsletter an: spieltagsformel.de/newsletter“]

---

Quellen: OpenLigaDB (ODbL), The Odds API (margenbereinigte Durchschnittsquoten), eigene Berechnung. Die Prognosen wurden vor Anpfiff eingefroren (Datenpaket 2026-27/13 im Repository). Keine Wettempfehlung.

Spielszenen Hoffenheim – Bayern: [bundesliga.com, Spielbericht vom 13.12.2026](https://www.bundesliga.com/de/bundesliga/news/tsg-hoffenheim-fc-bayern-muenchen-spieltag-13-spielbericht-highlights-40409).
