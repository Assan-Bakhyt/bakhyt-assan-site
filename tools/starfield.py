#!/usr/bin/env python3
"""Draw the soft night-sky background tiles (round stars, not square pixels).

Usage:
    python tools/starfield.py site/assets/img

Writes two seamless 512 x 512 SVG tiles:
  stars.svg          many small round stars of different size and brightness,
                     a few bigger ones with a soft glow;
  stars-twinkle.svg  a second, sparser layer that base.css fades in and out.
A fixed random seed keeps the sky the same on every rebuild. Standard library only.
"""
import random
import sys
from pathlib import Path

SIZE = 512
COLOURS = ["#ffffff", "#e6e6ff", "#c9ccf5", "#fff6c9"]   # white, lavender, pale gold


def tile(seed, count, glow_every):
    rnd = random.Random(seed)
    parts = []
    for i in range(count):
        x, y = rnd.uniform(0, SIZE), rnd.uniform(0, SIZE)
        r = rnd.choice([0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.4])
        o = round(rnd.uniform(0.35, 0.95), 2)
        c = rnd.choice(COLOURS)
        if glow_every and i % glow_every == 0:          # a few brighter stars with a halo
            r = rnd.choice([1.6, 1.9, 2.2])
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 3:.1f}" fill="url(#glow)"/>')
            o = 1
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{o}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="{SIZE}" height="{SIZE}">\n'
            '<defs><radialGradient id="glow"><stop offset="0" stop-color="#e6e6ff" stop-opacity="0.45"/>'
            '<stop offset="1" stop-color="#e6e6ff" stop-opacity="0"/></radialGradient></defs>\n'
            + "\n".join(parts) + "\n</svg>\n")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    (out / "stars.svg").write_text(tile(2017, 140, 23), encoding="utf-8", newline="\n")
    (out / "stars-twinkle.svg").write_text(tile(2024, 40, 0), encoding="utf-8", newline="\n")
    print("stars.svg, stars-twinkle.svg")


if __name__ == "__main__":
    main()
