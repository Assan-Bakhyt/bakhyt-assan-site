"""Turn a portrait photo into a small pixel-art portrait for the title screen (DD-01).

Usage:
    python tools/photo2pixel.py <photo> site/assets/img/photo.png [--size 48]

What it does, step by step:
1. crops a square around the head and shoulders;
2. replaces the plain light studio background with the site's panel colour
   (flood fill from the edges, so light skin in the middle is not touched);
3. shrinks the square to SIZE x SIZE pixels (the "8-bit" look);
4. reduces it to a small palette, so it matches the flat colours of the sprites;
5. saves a PNG with no metadata (no EXIF / GPS, see PE-01 in docs/privacy-ethics.md).

The browser scales the result up by whole numbers (x4 on desktop, x2 on
phones) with `image-rendering: pixelated`, so the pixels stay sharp.
"""
import argparse
from collections import deque

from PIL import Image

PANEL = (37, 42, 94)      # --panel-raised in tokens.css, used as the new background
COLOURS = 16              # palette size after quantising


def crop_square(img, top=0.05):
    """Square crop as wide as the photo: from just above the hair down to the collar."""
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    upper = int(h * top)
    return img.crop((left, upper, left + side, upper + side))


def replace_background(img, tolerance=38):
    """Flood-fill pixels similar to the corner colour, starting from all edges."""
    px = img.load()
    w, h = img.size
    bg = px[0, 0]

    def close(c):
        return sum(abs(c[i] - bg[i]) for i in range(3)) <= tolerance

    seen = set()
    queue = deque((x, y) for x in range(w) for y in (0, h - 1))
    queue.extend((x, y) for y in range(h) for x in (0, w - 1))
    while queue:
        x, y = queue.popleft()
        if (x, y) in seen or not (0 <= x < w and 0 <= y < h):
            continue
        seen.add((x, y))
        if not close(px[x, y]):
            continue
        px[x, y] = PANEL
        queue.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    return img


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--size", type=int, default=48)
    args = ap.parse_args()

    img = Image.open(args.src).convert("RGB")
    img = crop_square(img)
    # work at 4x the final size: big enough for a clean edge, small enough to be fast
    img = img.resize((args.size * 4, args.size * 4), Image.LANCZOS)
    img = replace_background(img)
    img = img.resize((args.size, args.size), Image.BOX)       # average each block
    img = img.quantize(colors=COLOURS, method=Image.MEDIANCUT, dither=Image.NONE)
    img.save(args.dst, optimize=True)                         # PNG, no EXIF copied
    print(f"saved {args.dst} ({args.size}x{args.size}, {COLOURS} colours)")


if __name__ == "__main__":
    main()
