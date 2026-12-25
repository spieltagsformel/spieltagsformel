import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://spieltagsformel.de",
  trailingSlash: "ignore",
  // Skripte immer als eigene Datei ausliefern, nie inline: so reicht die strenge
  // Content-Security-Policy „script-src 'self'“ aus public/_headers.
  vite: { build: { assetsInlineLimit: 0 } },
});
