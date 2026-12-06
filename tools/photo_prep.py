"""Prepare the student's photo for the title screen (FR-02).

Usage:
    python tools/photo_prep.py <photo> site/assets/img/photo.jpg [--size 384]

1. crops a square as wide as the photo, from just above the hair to the collar;
2. resizes it to SIZE x SIZE (384 px = 2x the 192 px it is shown at, sharp on
   phones and retina screens);
3. saves a JPEG with no metadata (no EXIF / GPS, see PE-01 in docs/privacy-ethics.md).

The photo keeps its real quality. The retro look comes from CSS around it
(stepped pixel corners, gold frame, faint scanlines), see `.portrait-frame`.
"""
import argparse

from PIL import Image


def crop_square(img, top=0.05):
    """Square crop as wide as the photo: from just above the hair down to the collar."""
    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    upper = int(h * top)
    return img.crop((left, upper, left + side, upper + side))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--size", type=int, default=384)
    args = ap.parse_args()

    img = Image.open(args.src).convert("RGB")      # convert() also drops EXIF
    img = crop_square(img).resize((args.size, args.size), Image.LANCZOS)
    img.save(args.dst, "JPEG", quality=85, optimize=True, progressive=True)
    print(f"saved {args.dst} ({args.size}x{args.size})")


if __name__ == "__main__":
    main()
