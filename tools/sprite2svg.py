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
    python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites [--smooth 2]
Writes one <name>.svg per sprite. --smooth N runs the Scale2x pixel-art filter N times
(default 2, so every sprite pixel becomes 4 x 4 finer pixels): diagonal edges get
smaller steps and curves look rounder, but the drawing stays pixel art. The SVG keeps
data-up="4" so tools/build.py still shows each sprite at the same size as before. Rows are merged into horizontal runs, so the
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


def scale2x(grid):
    """Scale2x / EPX: each pixel P becomes 2 x 2; a corner takes the colour of its two
    neighbours when they agree, which rounds off stair-steps. Edges reuse P itself."""
    h, w = len(grid), len(grid[0])
    out = []
    for y in range(h):
        top, bottom = [], []
        for x in range(w):
            p = grid[y][x]
            a = grid[y - 1][x] if y > 0 else p          # above
            b = grid[y][x + 1] if x < w - 1 else p      # right
            c = grid[y][x - 1] if x > 0 else p          # left
            d = grid[y + 1][x] if y < h - 1 else p      # below
            top += [a if (c == a and c != d and a != b) else p,
                    b if (a == b and a != c and b != d) else p]
            bottom += [c if (d == c and d != b and c != a) else p,
                       d if (b == d and b != a and d != c) else p]
        out += ["".join(top), "".join(bottom)]
    return out


def to_svg(name, palette, grid, up=1):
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
        f'width="{w * 8 // up}" height="{h * 8 // up}" shape-rendering="crispEdges" data-up="{up}" '
        f'class="sprite sprite-{name}" aria-hidden="true">\n  '
        + "\n  ".join(rects)
        + "\n</svg>\n"
    )


def main():
    args = sys.argv[1:]
    smooth = 2
    if "--smooth" in args:
        i = args.index("--smooth")
        smooth = int(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    src, dst = Path(args[0]), Path(args[1])
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("*.txt")):
        palette, grid = parse(f)
        for _ in range(smooth):
            grid = scale2x(grid)
        (dst / f"{f.stem}.svg").write_text(to_svg(f.stem, palette, grid, 2 ** smooth),
                                           encoding="utf-8", newline="\n")
        print(f"{f.stem}.svg  {len(grid[0])}x{len(grid)} (smooth x{2 ** smooth})")


if __name__ == "__main__":
    main()
