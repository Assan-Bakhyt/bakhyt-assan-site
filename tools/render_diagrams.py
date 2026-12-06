#!/usr/bin/env python3
"""Render docs/diagrams/*.mmd (Mermaid sources) to SVG with mermaid.js in headless Chromium.

Usage:
    python tools/render_diagrams.py <path to mermaid.min.js>

mermaid.min.js comes from the npm package "mermaid" (MIT), installed in a temp folder
(npm i mermaid), never in this repository. The .mmd files are the sources; the .svg files
are generated and should not be edited by hand.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

DIAGRAMS = Path(__file__).resolve().parent.parent / "docs" / "diagrams"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    lib = Path(sys.argv[1]).read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content("<!DOCTYPE html><body></body>")
        page.add_script_tag(content=lib)
        page.evaluate("mermaid.initialize({startOnLoad: false, theme: 'default', securityLevel: 'strict', htmlLabels: false, flowchart: {htmlLabels: false}})")
        for src in sorted(DIAGRAMS.glob("*.mmd")):
            svg = page.evaluate("async code => (await mermaid.render('my-svg', code)).svg",
                                src.read_text(encoding="utf-8"))
            svg = svg.replace('style="max-width:', 'style="background-color: white; max-width:', 1)
            src.with_suffix(".svg").write_text(svg, encoding="utf-8", newline="\n")
            print(src.with_suffix(".svg").name, len(svg) // 1024, "KB")
        browser.close()


if __name__ == "__main__":
    main()
