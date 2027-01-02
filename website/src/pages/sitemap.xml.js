// Sitemap (SF-23): alle Seiten aus src/pages, außer Seiten ohne Suchwert (Danke-Seiten, 404).
// Neue Seiten kommen automatisch dazu, die Vor- und Nachberichte aus lib/berichte.js ebenso.
import { SITE } from "../lib/seo.js";
import { berichte } from "../lib/berichte.js";

export const AUSGESCHLOSSEN = ["/404", "/kontakt/danke", "/newsletter/danke", "/newsletter/bestaetigt", "/links"];

export function pfade() {
  const dateien = Object.keys(import.meta.glob("./**/*.astro"));
  return dateien
    .filter((d) => !d.includes("["))
    .map((d) => d.replace(/^\.\//, "/").replace(/\.astro$/, "").replace(/\/index$/, "") || "/")
    .map((p) => (p === "/index" ? "/" : p))
    .filter((p) => !AUSGESCHLOSSEN.includes(p))
    .sort((a, b) => (a === "/" ? -1 : b === "/" ? 1 : a.localeCompare(b, "de")));
}

export function GET() {
  const alle = [...pfade(), ...berichte.map((b) => b.pfad.replace(/\/$/, ""))];
  const eintraege = alle
    .map((p) => `  <url><loc>${new URL(p === "/" ? "/" : `${p}/`, SITE).href}</loc></url>`)
    .join("\n");
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${eintraege}\n</urlset>\n`;
  return new Response(xml, { headers: { "Content-Type": "application/xml; charset=utf-8" } });
}
