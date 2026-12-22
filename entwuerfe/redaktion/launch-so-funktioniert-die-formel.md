---
titel: "So funktioniert die Formel – und so messen wir sie"
beschreibung: "Wie unsere Bundesliga-Prognosen entstehen, warum wir sie vor Anpfiff einfrieren und woran wir uns jede Woche messen lassen."
---

# So funktioniert die Formel – und so messen wir sie

Ab dem 8. Januar rechnen wir jeden Bundesliga-Spieltag öffentlich durch. Wir sagen dabei nicht, wer gewinnt. Wir sagen, wie wahrscheinlich ein Heimsieg, ein Remis oder ein Auswärtssieg ist. Nach dem Spieltag rechnen wir ehrlich ab, auch wenn wir danebenliegen. Das wird oft passieren, denn Fußball ist so.

Hier erklären wir einmal in Ruhe, wie die Formel rechnet, woran wir sie messen und warum wir uns dabei selbst die Hände binden.

## Was die Formel ist

Die Formel ist ein sogenanntes Elo-Modell. Die Idee stammt aus dem Schach und ist einfach:

- **Jedes Team hat einen Stärkewert.** Wer gewinnt, bekommt Punkte dazu, wer verliert, gibt Punkte ab.
- **Überraschungen zählen mehr.** Ein Sieg gegen ein starkes Team bringt mehr als ein Pflichtsieg gegen ein schwaches.
- **Deutliche Siege zählen etwas mehr** als knappe, aber nicht beliebig viel mehr.
- **Heimvorteil:** Die Gastgeber bekommen für jedes Spiel einen festen Aufschlag auf ihren Stärkewert.
- **Remis:** Ein eigener Parameter legt fest, wie oft Unentschieden vorkommen. Je ausgeglichener ein Spiel, desto wahrscheinlicher ist es.

Aus dem Unterschied der beiden Stärkewerte ergeben sich die drei Wahrscheinlichkeiten. Alle Einstellungen der Formel haben wir an früheren Bundesliga-Saisons ausgerichtet und für diese Saison festgelegt.

Neben der Formel läuft ein zweites Modell mit, **Dixon-Coles**. Es schätzt, wie viele Tore beide Teams schießen. Von dort stammen die erwarteten Tore in unseren Vorberichten. Welches Modell besser trifft, halten wir im [Modell-Logbuch](/modell/logbuch) fest.

## Was die Formel nicht weiß

Die Formel kennt nur Ergebnisse. Sie weiß nichts von verletzten Stammspielern, einem Trainerwechsel unter der Woche oder einem Pokalspiel am Dienstag. Das ist ihre größte Schwäche und zugleich ihre Ehrlichkeit: Sie rechnet nur mit dem, was sie wirklich messen kann.

Was die Formel nicht weiß, steht im Vorbericht daneben. Dort nennen wir Spieler, die sicher fehlen, und ordnen ein, was die Zahlen nicht zeigen. Ob solche Informationen später ins Modell einfließen, entscheiden wir erst, wenn sich zeigt, dass sie die Prognosen wirklich besser machen.

## Vor dem Anpfiff eingefroren

Jede Prognose speichern wir vor dem ersten Anpfiff des Spieltags mit Zeitstempel in unserem öffentlichen [GitHub-Repository](https://github.com/spieltagsformel/spieltagsformel). Danach ändern wir nichts mehr. Wer will, kann nachprüfen, dass wir nicht hinterher schlauer tun, als wir vorher waren.

## Woran wir uns messen

Eine Prognose ist nur so gut wie ihr Vergleich. Deshalb muss die Formel jede Woche gegen drei Maßstäbe antreten:

- **Der Markt:** die durchschnittlichen Quoten der Buchmacher kurz vor Anpfiff, umgerechnet in Wahrscheinlichkeiten und bereinigt um deren Marge. Der Markt ist ein harter Gegner, denn in ihm steckt das Wissen sehr vieler Menschen. Buchmacher nennen wir dabei nie einzeln.
- **Die Tabellen-Regel:** Der besser Platzierte gewinnt. Liegen beide höchstens einen Platz auseinander, lautet der Tipp Remis. Klingt banal, ist aber schwer zu schlagen.
- **Die Community:** Vor jedem Spieltag fragen wir bei Instagram und X: Wer gewinnt? Die Mehrheit ist der Tipp der Community. Ein Spiel mit weniger als 10 Stimmen wird nicht gewertet.

Die Regeln für alle drei Maßstäbe haben wir am 24. November festgeschrieben. Sie gelten bis Saisonende unverändert, auch wenn die Formel mit anderen Regeln besser aussähe. Alle Details stehen in unseren [Vergleichsregeln](https://github.com/spieltagsformel/spieltagsformel/blob/main/VERGLEICHSMASSSTAEBE.md).

## Wie wir messen: Treffer allein reichen nicht

Am einfachsten wäre es, richtige Tipps zu zählen. Das ist aber unfair gegenüber jeder Prognose, die mit Wahrscheinlichkeiten arbeitet. Ein Beispiel: Gibt die Formel einem Team 40 % und es gewinnt, war sie nicht falsch. Gibt sie einem Team 85 % und es verliert, lag sie deutlich daneben. Beim reinen Zählen wären beide Fälle gleich.

Unser Hauptmaß ist deshalb der **RPS** (Ranked Probability Score). Er bewertet, wie viel Wahrscheinlichkeit eine Prognose dem tatsächlichen Ergebnis gegeben hat, und berücksichtigt, dass ein Remis zwischen Sieg und Niederlage liegt. Kleiner ist besser. Treffer zählen wir trotzdem mit, weil sie anschaulich sind.

Ein einzelner Spieltag sagt dabei wenig. Neun Spiele sind zu wenig, um Glück von Können zu trennen. Aussagekräftig wird es erst über viele Spieltage.

## Das 100-€-Experiment

Ab dem 8. Januar läuft zusätzlich ein Rechenexperiment: Was würde aus 100 €, wenn man der Formel folgt? Drei fiktive Konten setzen nach festen Regeln auf die Einschätzung der Formel, zwei Vergleichskonten folgen der Tabellen-Regel und der Community. Gerechnet wird mit den durchschnittlichen Marktquoten kurz vor Anpfiff.

Wir setzen dabei kein echtes Geld ein und empfehlen keine Wetten. Wir erwarten eher, dass die Konten auf Dauer schrumpfen. Genau das ist der Punkt: Das Experiment zeigt, wie schwer es ist, gegen die Marge des Marktes anzukommen. Den Kontostand findest du jede Woche auf der [Seite zum Experiment](/100-euro-experiment) und im Newsletter.

## Ehrlich vorweg: Wir starten ohne Rückblick

Wir haben die Formel nicht auf vergangene Spielzeiten losgelassen, um mit einer schönen Rückrechnung zu werben. Die Bilanz entsteht live, Spieltag für Spieltag, mit Prognosen, die vor dem Anpfiff feststanden.

Ganz unvorbereitet sind wir nicht. Seit dem 8. Spieltag haben wir still mitgerechnet, ebenfalls mit eingefrorenen Prognosen. Nach 63 Spielen liegt der Markt beim RPS knapp vorn: 0,189 gegen 0,201 für die Formel. Richtig lagen beide 35-mal. Das ist kein Grund zum Feiern, aber auch keiner zur Panik, und genau so wollen wir weitermachen: offen, mit allen Zahlen. Die Details stehen im [Modell-Logbuch](/modell/logbuch).

## Wo du was findest

- **Donnerstag:** der Vorbericht mit allen Spielen des Wochenendes und der Frage, wo sie laufen
- **Montag:** der Nachbericht mit der Abrechnung
- **Mittwoch:** der Newsletter „Nachspielzeit“ mit Kontostand, Zahl der Woche und Logbuch ([kostenlos abonnieren](/newsletter))
- **Jederzeit:** das [Modell-Logbuch](/modell/logbuch) mit jeder Beobachtung und jeder Änderung an der Formel

[AUS DER REDAKTION: ein persönlicher Schlusssatz, zum Beispiel „Wir freuen uns auf die Rückrunde – und auf jede Fehlprognose, aus der wir etwas lernen.“]

---

*Rechnerische Wahrscheinlichkeiten und ein Rechenexperiment ohne echtes Geld · keine Wettempfehlung · 18+ · Glücksspiel kann süchtig machen · Hilfe: check-dein-spiel.de*

Quellen: OpenLigaDB (ODbL), The Odds API (margenbereinigte Durchschnittsquoten), eigene Berechnung.
