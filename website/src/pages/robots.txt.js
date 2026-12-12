// robots.txt aus dem Launch-Schalter (src/lib/seo.js). Vor dem Launch: alles gesperrt.
import { INDEXIEREN, SITE } from "../lib/seo.js";

export function GET() {
  const text = INDEXIEREN
    ? `User-agent: *\nDisallow: /api/\n\nSitemap: ${SITE}/sitemap.xml\n`
    : "# Stille Testphase bis zum Launch: bitte nicht indexieren.\nUser-agent: *\nDisallow: /\n";
  return new Response(text, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
