"""Markdown-Entwürfe in HTML umwandeln – für Google Docs (Redaktion) und Kit (Newsletter).

    python -m pipeline.html_export entwuerfe/redaktion/vorbericht-2026-27-12.md > vorbericht.html

Entfernt Front-Matter und HTML-Kommentare (interne Vermerke), behält Überschriften, Listen, Tabellen und Links.
"""
import re
import sys

import markdown


def front_matter(text):
    """(Felder, Rest) – einfache „schluessel: wert“-Zeilen zwischen zwei ---."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    felder = {}
    for zeile in m.group(1).splitlines():
        if ":" in zeile:
            k, v = zeile.split(":", 1)
            felder[k.strip()] = v.strip().strip('"')
    return felder, text[m.end():]


def md_zu_html(text, ohne_h1=False):
    _, rumpf = front_matter(text)
    rumpf = re.sub(r"<!--.*?-->\n?", "", rumpf, flags=re.S)
    if ohne_h1:
        rumpf = re.sub(r"^# .*\n", "", rumpf, count=1, flags=re.M)
    return markdown.markdown(rumpf.strip(), extensions=["tables", "sane_lists"], output_format="html")


def dokument(text, titel=""):
    """Vollständiges HTML-Dokument (Google Docs übernimmt Überschriften, Listen, Tabellen, Links)."""
    return (f"<!doctype html><html><head><meta charset=\"utf-8\"><title>{titel}</title></head>"
            f"<body>{md_zu_html(text)}</body></html>")


if __name__ == "__main__":
    pfad = sys.argv[1]
    with open(pfad, encoding="utf-8") as f:
        sys.stdout.write(dokument(f.read(), titel=pfad))
