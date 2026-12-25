// Liest beim Bauen den neuesten Stand des 100-€-Experiments aus ../data/experiment (nur öffentliche Summen, keine Quoten).
import fs from "node:fs";
import path from "node:path";

const ORDNER = path.resolve(process.cwd(), "..", "data", "experiment");

export function experimentStand() {
  if (!fs.existsSync(ORDNER)) return null;
  const saisons = fs.readdirSync(ORDNER).filter((d) => /^\d{4}-\d{2}$/.test(d)).sort();
  for (const saison of saisons.reverse()) {
    const dateien = fs.readdirSync(path.join(ORDNER, saison)).filter((d) => /^\d{2}\.json$/.test(d)).sort();
    if (dateien.length) return JSON.parse(fs.readFileSync(path.join(ORDNER, saison, dateien[dateien.length - 1]), "utf-8"));
  }
  return null;
}

export function euro(x) {
  return x.toLocaleString("de-DE", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €";
}

export function prozent(x) {
  if (x === null || x === undefined) return "–";
  const s = (x * 100).toLocaleString("de-DE", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  return (x > 0 ? "+" : "") + s.replace("-", "−") + " %";
}
