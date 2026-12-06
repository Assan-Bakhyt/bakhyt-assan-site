#!/usr/bin/env python3
"""Turn monochrome SVG icons (Simple Icons, CC0) into pixel-grid sprite sources.

Usage:
    python tools/icon2pixel.py tools/icon-src site/assets/icons/src [--size 32]
    python tools/sprite2svg.py site/assets/icons/src site/assets/icons

For each icon a browser (Playwright, already used by the tests) draws the SVG on a
SIZE x SIZE canvas; every pixel that is at least half covered becomes one sprite
pixel. The result is written as an ASCII sprite (`tech-<name>.txt`), the same format
as the site's own sprites, so `sprite2svg.py` turns it into a crisp pixel SVG.
These files are third-party logos on a pixel grid, not original art, so they live
in site/assets/icons/, not in site/assets/sprites/ (LICENSES.md).
"""
import argparse
import base64
from pathlib import Path

from playwright.sync_api import sync_playwright

# The student's real stack (same list as TECH in tools/build.py)
NAMES = ["python", "django", "fastapi", "react", "streamlit", "pandas",
         "numpy", "sqlite", "html5", "jinja", "git", "github"]

JS = """async ([url, size]) => {
  const img = new Image();
  img.src = url;
  await img.decode();
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  g.drawImage(img, 0, 0, size, size);
  const a = g.getImageData(0, 0, size, size).data;
  const rows = [];
  for (let y = 0; y < size; y++) {
    let r = '';
    for (let x = 0; x < size; x++) r += a[(y * size + x) * 4 + 3] >= 128 ? 'N' : '.';
    rows.push(r);
  }
  return rows;
}"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--size", type=int, default=32)
    args = ap.parse_args()
    out = Path(args.dst)
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for name in NAMES:
            svg = (Path(args.src) / f"{name}.svg").read_bytes()
            url = "data:image/svg+xml;base64," + base64.b64encode(svg).decode()
            rows = page.evaluate(JS, [url, args.size])
            text = (f"# {name} — Simple Icons logo (CC0) on a {args.size}x{args.size} pixel grid.\n"
                    f"# Third-party trademark, not original art (LICENSES.md). Made by tools/icon2pixel.py.\n"
                    ". transparent\nN #e6e6ff\n---\n" + "\n".join(rows) + "\n")
            (out / f"tech-{name}.txt").write_text(text, encoding="utf-8", newline="\n")
            print(f"tech-{name}.txt")
        browser.close()


if __name__ == "__main__":
    main()
