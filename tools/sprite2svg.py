#!/usr/bin/env python3
"""Convert ASCII pixel-art sprites into crisp SVG files.

Sprite file format (assets/sprites/src/<name>.txt):

    # comment
    . transparent
    K #1b1440
    W #f4f1e8
    ---
    ..KKKK..
    ..KWWK..

Every character in the grid must be defined in the palette (above `---`).
`.` is always transparent. All rows must have the same width.

Usage:
    python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites
Writes one <name>.svg per sprite. Rows are merged into horizontal runs, so the
SVG stays small. Standard library only.
"""
import sys
from pathlib import Path


def parse(path):
    palette, grid, in_grid = {".": None}, [], False
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not in_grid:
            if not line or line.startswith("#"):
                continue
            if line == "---":
                in_grid = True
                continue
            key, color = line.split(None, 1)
            palette[key] = None if color == "transparent" else color.strip()
        elif line:
            grid.append(line)
    if not grid:
        raise ValueError(f"{path.name}: empty grid")
    width = len(grid[0])
    for i, row in enumerate(grid, 1):
        if len(row) != width:
            raise ValueError(f"{path.name}: row {i} has {len(row)} pixels, expected {width}")
        for ch in row:
            if ch not in palette:
                raise ValueError(f"{path.name}: row {i} uses undefined color '{ch}'")
    return palette, grid


def to_svg(name, palette, grid):
    h, w = len(grid), len(grid[0])
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < w:
            ch = row[x]
            run = 1
            while x + run < w and row[x + run] == ch:
                run += 1
            if palette[ch]:
                rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{palette[ch]}"/>')
            x += run
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w * 8}" height="{h * 8}" shape-rendering="crispEdges" '
        f'class="sprite sprite-{name}" aria-hidden="true">\n  '
        + "\n  ".join(rects)
        + "\n</svg>\n"
    )


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("*.txt")):
        palette, grid = parse(f)
        (dst / f"{f.stem}.svg").write_text(to_svg(f.stem, palette, grid), encoding="utf-8")
        print(f"{f.stem}.svg  {len(grid[0])}x{len(grid)}")


if __name__ == "__main__":
    main()
