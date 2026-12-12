// SEO-Vorlagen (SF-23): Titel, Beschreibungen, Launch-Schalter.
// Regeln: Titel höchstens 60 Zeichen, Beschreibung höchstens 155 Zeichen (sonst kürzt Google sichtbar).

export const SITE = "https://spieltagsformel.de";
export const MARKE = "Spieltagsformel";

// Launch-Schalter: Bis zum Launch (8.1.2027) bleibt die Seite für Suchmaschinen gesperrt.
// Am Launch-Tag nur diese Zeile auf `true` setzen. Dann ändern sich automatisch
// das robots-Meta-Tag aller Seiten und die robots.txt (inkl. Verweis auf die Sitemap).
export const INDEXIEREN = false;

export const TITEL_MAX = 60;
export const BESCHREIBUNG_MAX = 155;

export const STANDARD_BESCHREIBUNG =
  "Bundesliga in Zahlen: Unsere Formel sagt jeden Spieltag voraus – vor Anpfiff eingefroren, danach ehrlich abgerechnet.";

/** Hängt „ · Spieltagsformel“ nur an, wenn der Titel dann noch höchstens 60 Zeichen hat. */
export function seitentitel(titel) {
  if (!titel || titel === MARKE) return `${MARKE} – Bundesliga in Zahlen`;
  const mit = `${titel} · ${MARKE}`;
  return mit.length <= TITEL_MAX ? mit : titel;
}

/** Kürzt an einer Wortgrenze und setzt „…“, falls nötig. */
export function kuerzen(text, max = BESCHREIBUNG_MAX) {
  const t = (text || "").replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  const schnitt = t.slice(0, max - 1);
  const ende = schnitt.lastIndexOf(" ");
  return `${schnitt.slice(0, ende > 60 ? ende : max - 1).replace(/[,;:–-]\s*$/, "")}…`;
}

const saisonText = (saison) => (saison || "").replace("-", "/");

// ---------- Vorlagen für Spieltagsbeiträge (URL-Schema /spieltag/<saison>/<nr>/vorbericht/) ----------

/** Vorbericht, z. B. „14. Spieltag: Prognosen für alle Bundesliga-Spiele“ */
export function vorberichtTitel(nr) {
  return seitentitel(`${nr}. Spieltag: Prognosen für alle Bundesliga-Spiele`);
}

export function vorberichtBeschreibung({ nr, saison, anzahl, topspiel }) {
  const top = topspiel ? ` Im Blick: ${topspiel}.` : "";
  return kuerzen(
    `Wahrscheinlichkeiten für alle ${anzahl} Spiele des ${nr}. Bundesliga-Spieltags ${saisonText(saison)}: ` +
      `unsere Formel gegen den Markt, erwartete Tore, TV-Sender.${top}`,
  );
}

/** Nachbericht, z. B. „14. Spieltag: Formel 5 von 9 richtig“ */
export function nachberichtTitel({ nr, treffer, n }) {
  return seitentitel(`${nr}. Spieltag: Formel ${treffer} von ${n} richtig`);
}

export function nachberichtBeschreibung({ nr, treffer, n, markt, ueberraschung }) {
  const m = markt != null ? `, der Markt ${markt}` : "";
  const u = ueberraschung ? ` Größte Überraschung: ${ueberraschung}.` : "";
  return kuerzen(`Abrechnung des ${nr}. Bundesliga-Spieltags: Die Formel lag bei ${treffer} von ${n} Spielen richtig${m}.${u} Ehrlich gezählt.`);
}

/** Startseite: Beschreibung aus dem aktuellen Datenpaket. */
export function startBeschreibung(paket) {
  if (!paket) return STANDARD_BESCHREIBUNG;
  return kuerzen(
    `${paket.spieltag}. Bundesliga-Spieltag in Zahlen: Wahrscheinlichkeiten für alle ${paket.spiele.length} Spiele, ` +
      "unsere Formel gegen den Markt – vor Anpfiff eingefroren, danach ehrlich abgerechnet.",
  );
}

// ---------- Strukturierte Daten ----------

export function websiteSchema() {
  return {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: MARKE,
    url: SITE,
    inLanguage: "de-DE",
    description: STANDARD_BESCHREIBUNG,
  };
}

/** Für spätere Spieltagsbeiträge: BlogPosting + BreadcrumbList. */
export function beitragSchema({ titel, beschreibung, pfad, veroeffentlicht, geaendert, brotkrumen = [] }) {
  const url = new URL(pfad, SITE).href;
  return [
    {
      "@context": "https://schema.org",
      "@type": "BlogPosting",
      headline: titel,
      description: beschreibung,
      url,
      mainEntityOfPage: url,
      inLanguage: "de-DE",
      datePublished: veroeffentlicht,
      dateModified: geaendert || veroeffentlicht,
      author: { "@type": "Organization", name: MARKE, url: SITE },
      publisher: { "@type": "Organization", name: MARKE, url: SITE },
    },
    {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      itemListElement: [{ name: "Start", pfad: "/" }, ...brotkrumen].map((b, i) => ({
        "@type": "ListItem",
        position: i + 1,
        name: b.name,
        item: new URL(b.pfad, SITE).href,
      })),
    },
  ];
}
