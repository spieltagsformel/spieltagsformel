// Blog: freigegebene Vor- und Nachberichte aus src/berichte (angelegt von pipeline/veroeffentlichen.py).
// Sicherheitsnetz: Ein Bericht mit einer noch offenen Stelle (Platzhalter in eckigen Klammern) wird nie ausgeliefert.
import { kuerzen, seitentitel } from "./seo.js";

const MODULE = import.meta.glob("../berichte/*.md", { eager: true });
const OFFEN = /\[(PRÜFEN|AUS DER REDAKTION|VORSCHLAG)/i;
const DATUM = new Intl.DateTimeFormat("de-DE", { timeZone: "UTC", day: "numeric", month: "long", year: "numeric" });

export const ART_TEXT = { vorbericht: "Vorbericht", nachbericht: "Nachbericht" };
export const datumText = (iso) => DATUM.format(new Date(`${iso}T00:00:00Z`));
export const saisonText = (s) => s.replace("-", "/");

/** Geschütztes Leerzeichen vor %, damit Zahl und Zeichen nie getrennt umbrechen. */
export const festeProzent = (t) => t.replace(/(\d) %/g, "$1\u00a0%");

/** Alle Berichte, neueste zuerst (Nachbericht vor dem Vorbericht desselben Spieltags). */
export const berichte = Object.entries(MODULE)
  .filter(([datei, m]) => {
    const offen = OFFEN.test(m.rawContent());
    if (offen) console.warn(`[Blog] Nicht veröffentlicht, offene Stelle: ${datei}`);
    return !offen;
  })
  .map(([, m]) => {
    const f = m.frontmatter;
    return {
      ...f,
      titel: festeProzent(f.titel),
      spieltag: Number(f.spieltag),
      pfad: `/spieltag/${f.saison}/${f.spieltag}/${f.art}/`,
      modul: m,
    };
  })
  .sort((a, b) => b.saison.localeCompare(a.saison) || b.spieltag - a.spieltag || a.art.localeCompare(b.art));

/** Seitentitel für Suchmaschinen: Spieltag und Art, der lange Titel steht als h1 auf der Seite. */
export function suchTitel(b) {
  const nr = `${b.spieltag}. Spieltag`;
  return seitentitel(b.art === "vorbericht" ? `${nr}: Prognosen für alle Bundesliga-Spiele` : `${nr}: Wie gut war die Prognose?`);
}

export const kurztext = (b) => festeProzent(kuerzen(b.beschreibung));

export function bericht(art, saison, spieltag) {
  return berichte.find((b) => b.art === art && b.saison === saison && b.spieltag === Number(spieltag)) ?? null;
}

/** [{ saison, spieltage: [{ nr, berichte: [...] }] }] für die Blog-Übersicht */
export function nachSpieltagen() {
  const aus = [];
  for (const b of berichte) {
    let s = aus.at(-1);
    if (!s || s.saison !== b.saison) aus.push((s = { saison: b.saison, spieltage: [] }));
    let t = s.spieltage.at(-1);
    if (!t || t.nr !== b.spieltag) s.spieltage.push((t = { nr: b.spieltag, berichte: [] }));
    t.berichte.push(b);
  }
  return aus;
}
