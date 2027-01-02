# Spieltagsformel

Bundesliga in Zahlen. Ein Prognosemodell sagt jeden Spieltag voraus, die Prognosen werden vor Anpfiff mit Zeitstempel eingefroren und danach offen abgerechnet. Dazu ein rechnerisches 100-€-Experiment (kein echtes Geld) und ein wöchentlicher Newsletter.

Website: spieltagsformel.de (im Aufbau)

## Status

Phase 0 – Fundament. Datenpipeline, Modell und Website entstehen gerade.

## Ordner

| Ordner | Inhalt |
|---|---|
| `data/raw/` | Rohdaten der Quellen (nicht im Repo, siehe `.gitignore`) |
| `data/clean/` | bereinigte Daten |
| `data/manuell/` | von Hand gepflegte Angaben (z. B. Ausfälle) |
| `data/spieltage/` | Spieltags-Datenpakete (JSON) und eingefrorene Prognosen |
| `pipeline/` | Python-Skripte für Abruf, Bereinigung, Modell |
| `data/modell/` | abgestimmte Modellparameter |
| `.github/workflows/` | automatische Abläufe (GitHub Actions) |

## Pipeline benutzen

Voraussetzung: Python 3.10 oder neuer und `pip install -r requirements.txt` (numpy, scipy für das Dixon-Coles-Modell).

```
python -m unittest discover -s tests -t .        # Tests
python -m pipeline.run abrufen --von 2019 --bis 2026   # Spiele laden und bereinigen
python -m pipeline.run fit --train-bis 2024 --mit-dc   # Elo- und Dixon-Coles-Parameter abstimmen (intern, schreibt data/modell/)
python -m pipeline.run paket --saison 2026 --spieltag auto   # Datenpaket für den nächsten Spieltag (inkl. Modell)
ODDS_API_KEY=… python -m pipeline.run quoten --saison 2026   # Marktwahrscheinlichkeiten ergänzen (The Odds API, 1 Credit)
python -m pipeline.run nachbericht --saison 2026   # Abrechnung des letzten beendeten Spieltags + Textentwurf in entwuerfe/
python -m pipeline.run zahl-der-woche --saison 2026   # drei Kandidaten „Zahl der Woche“ als Markdown-Block
```

Alternativ in GitHub: Actions → „Daten abrufen“ → „Run workflow“.

Quellen und Lizenzen: siehe `DATENQUELLEN.md`.

## Hinweise

- Kein Wett-Tipp-Dienst. Das 100-€-Experiment ist eine reine Rechnung.
- Datenquellen werden in jedem Beitrag genannt. OpenLigaDB-Daten stehen unter der ODbL.
- Lizenz: noch offen, bis dahin alle Rechte vorbehalten.

## Prognosen einfrieren

Das Modell rechnet jeden Spieltag nur mit Spielen, die vor dem ersten Anstoß dieses Spieltags beendet waren. Wird ein Datenpaket später neu gebaut, bleiben die Werte aller schon angepfiffenen Spiele unverändert (Feld `eingefroren`). Die Git-Historie belegt, wann jede Prognose entstanden ist.

## Nachbericht

`python -m pipeline.run nachbericht` vergleicht Formel, Markt und Tabellen-Regel mit den Ergebnissen (Treffer, RPS), findet die größte Fehlprognose und schreibt einen Entwurf nach `entwuerfe/nachbericht-<saison>-<spieltag>.md`. Platzhalter `[AUS DER REDAKTION: …]` füllt die Redaktion. Ein vorhandener Entwurf wird nicht überschrieben (außer mit `--neu`).

## Bericht im Blog veröffentlichen

Online geht nur, was der Gründer freigegeben hat („Vorbericht passt“). Den Text des Google Docs als Markdown speichern, dann:

```
python -m pipeline.veroeffentlichen vorbericht --saison 2026-27 --spieltag 15 --quelle text.md
```

Das Skript lässt den Kasten „Zum Prüfen“ und das Social-Paket weg, ändert den Wortlaut nicht und legt `website/src/berichte/vorbericht-2026-27-15.md` an. Bei offenen Platzhaltern oder Fehlern der Qualitätsprüfung bricht es ab. Nach dem Push auf `main` erscheint der Bericht unter `/spieltag/2026-27/15/vorbericht/`, im Blog, auf der Startseite, auf `/links` und in der Sitemap. Korrigieren: Befehl mit dem neuen Text noch einmal ausführen.

## Zahl der Woche

Der Nachbericht-Befehl rechnet danach automatisch drei Kandidaten für die „Zahl der Woche“ und speichert sie in `data/zahl-der-woche/<saison>/<spieltag>.json`. `python -m pipeline.run zahl-der-woche --saison 2026` gibt sie als fertigen Block für das Social-Paket und den Newsletter aus. Jeder Kandidat hat eine Zahl, einen Satz, den Rechenweg und die Quelle. Sortiert wird nach einer offen gelegten „Auffälligkeit“ (Regeln in `pipeline/zahl_der_woche.py`); was in der Vorwoche schon dran war, zählt weniger. Die Wahl trifft die Redaktion.

## Grafiken

Grafiken im Datenblatt-Stil mit matplotlib (`grafik/`), je als Post (4:5) und Story (9:16):

```
python -m grafik.run spieltag                  # „Die Formel sagt …“ für das neueste Datenpaket
python -m grafik.run staerke --saison 2026     # Stärke der Teams (Elo relativ zum Ligaschnitt)
```

Die Bilder landen in `grafik/ausgabe/`. Der Workflow „Daten abrufen“ erzeugt sie automatisch mit. Jede neue Grafikart muss vor dem Einsatz mindestens 9 von 10 Merkmalen aus `grafik/QUALITAET.md` erfüllen.

## Website

Statische Website mit [Astro](https://astro.build) im Ordner `website/`. Sie liest beim Bauen die Datenpakete aus `data/spieltage/`.

```
cd website
npm install
npm run dev     # lokale Vorschau
npm run build   # fertige Seite in website/dist
```

Die Seite läuft als Cloudflare Worker mit statischen Dateien (`website/wrangler.jsonc`). Der Worker übernimmt nur `/api/*`:

| Pfad | Zweck |
|---|---|
| `POST /api/kontakt` | Kontaktformular → E-Mail an spieltagsformel@gmail.com (Cloudflare Email Routing) |
| `POST /api/aufruf` | anonyme Zählung von Seitenaufrufen (Tag, Seite, Herkunfts-Domain) |
| `POST /api/klick` | anonyme Zählung von Klicks auf externe Links (Tag, Seite, Domain + Pfad) |

Keine Cookies, keine IP-Adressen, keine Kennungen. Tabellen: `website/worker/schema.sql` (D1-Datenbank `spieltagsformel`).

Einstellungen für Workers Builds: Stammverzeichnis `website`, Build-Befehl `npm run build`, Deploy-Befehl `npx wrangler deploy`, Node-Version 22 (siehe `website/.nvmrc`).

## Vorbericht-Entwurf

`python -m pipeline.run vorbericht --saison 2026` schreibt `entwuerfe/vorbericht-<saison>-<nr>.md` für den nächsten Spieltag: alle Spiele nach Tagen und Anstoßzeiten, Formel vs. Markt vs. Tabellen-Regel, erwartete Tore, Form, TV-Hinweis (immer [PRÜFEN]) und Platzhalter [AUS DER REDAKTION]. Der Workflow aktualisiert den Entwurf täglich bis zum ersten Anpfiff – aber nur, solange er unbearbeitet ist (Kennung in der ersten Zeile). Wer den Entwurf bearbeitet, verliert also nichts. `--neu` erzwingt eine Neufassung.

## Suchmaschinen und Launch

Titel- und Beschreibungs-Vorlagen, strukturierte Daten und der Launch-Schalter stehen in `website/src/lib/seo.js`. Die Sitemap (`/sitemap.xml`) entsteht beim Build automatisch aus allen Seiten, außer Danke-Seiten und 404. `npm run seo` (im Ordner `website`, nach dem Build) prüft Titellänge (≤ 60), Beschreibung (≤ 155), genau eine h1 und die kanonische Adresse.

**Am Launch-Tag:** In `website/src/lib/seo.js` `INDEXIEREN = true` setzen. Damit werden das robots-Meta-Tag und `robots.txt` (mit Verweis auf die Sitemap) freigegeben. Danach die Sitemap in der Google Search Console einreichen.
