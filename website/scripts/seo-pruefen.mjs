// Prüft nach dem Build alle HTML-Seiten: Titel ≤ 60 Zeichen, Beschreibung ≤ 155 Zeichen,
// genau eine h1, kanonische Adresse vorhanden. Meldet nur (bricht den Build nicht ab).
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";

const DIST = new URL("../dist/", import.meta.url).pathname;
const dateien = [];
(function suche(ordner) {
  for (const n of readdirSync(ordner)) {
    const p = join(ordner, n);
    if (statSync(p).isDirectory()) suche(p);
    else if (n.endsWith(".html")) dateien.push(p);
  }
})(DIST);

const entities = (t) => t.replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
let befunde = 0;
for (const d of dateien.sort()) {
  const html = readFileSync(d, "utf-8");
  const rel = d.slice(DIST.length);
  const titel = entities((html.match(/<title>([^<]*)<\/title>/) || [])[1] || "");
  const beschr = entities((html.match(/<meta name="description" content="([^"]*)"/) || [])[1] || "");
  const h1 = (html.match(/<h1[\s>]/g) || []).length;
  const fehler = [];
  if (!titel) fehler.push("kein Titel");
  else if (titel.length > 60) fehler.push(`Titel ${titel.length} Zeichen (max. 60): „${titel}“`);
  if (!beschr) fehler.push("keine Beschreibung");
  else if (beschr.length > 155) fehler.push(`Beschreibung ${beschr.length} Zeichen (max. 155)`);
  if (h1 !== 1) fehler.push(`${h1} h1-Überschriften (soll: 1)`);
  if (!/<link rel="canonical"/.test(html)) fehler.push("keine kanonische Adresse");
  console.log(`${fehler.length ? "⚠️ " : "✓ "} ${rel}  [${titel.length}/${beschr.length}]${fehler.length ? "\n     " + fehler.join("\n     ") : ""}`);
  befunde += fehler.length;
}
console.log(befunde ? `\n${befunde} Hinweis(e).` : "\nAlle Seiten in Ordnung.");
