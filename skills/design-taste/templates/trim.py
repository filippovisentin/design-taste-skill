"""Trim transparent margins from render PNGs (object + shadow-catcher shadow on alpha), keeping a small pad.
Slides then size the object exactly (the object-fill rules of the style pack apply to the visible object).

Shadow fade: a shadow catcher under big soft lights leaves a wide, faint shadow over the whole floor; cut by a crop it
shows on the slide as a darker rectangle ("sticker box"). The crop is the product box plus a margin, and shadow pixels
(black, partial alpha) lose a small haze level and fade to exactly zero at the crop edge. Product pixels are never
touched. The margin is part of the image: size the <img> so the visible object meets the pack's fill rule.

Usage
  python trim.py renders/                 # every .png in the folder, written to renders/trimmed/
  python trim.py renders/hero.png --pad 12 --alpha 8 --out renders/trimmed
--alpha: pixels with alpha <= this value count as empty (keeps faint shadow tails out of the box).
--margin: space around the product, as a fraction of its larger side; the shadow fades over it. Default 0.2.
--floor:  shadow alpha (0-255) treated as haze and removed. Default 10.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image


def trim(src: Path, dst: Path, pad: int, alpha_min: int, margin: float = 0.2, floor: int = 10) -> tuple[int, int]:
    """Crop to the product box plus a margin; the shadow fades to exactly zero at the crop edge (no visible box)."""
    arr = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32)
    a = arr[..., 3]
    shadow = (arr[..., :3].max(2) < 4) & (a < 250)            # shadow catcher pixels: black, partial alpha
    ys, xs = np.where(~shadow & (a > alpha_min))                # the product itself
    if not len(xs):
        Image.fromarray(arr.astype(np.uint8), "RGBA").save(dst)
        return a.shape[1], a.shape[0]
    h, w = a.shape
    m = int(max(ys.max() - ys.min(), xs.max() - xs.min()) * margin) if margin > 0 else pad
    x0, y0 = max(xs.min() - m, 0), max(ys.min() - m, 0)
    x1, y1 = min(xs.max() + m + 1, w), min(ys.max() + m + 1, h)
    arr, a, shadow = arr[y0:y1, x0:x1], a[y0:y1, x0:x1], shadow[y0:y1, x0:x1]
    ch, cw = a.shape
    d = np.minimum(np.minimum(np.arange(ch), np.arange(ch)[::-1])[:, None],
                   np.minimum(np.arange(cw), np.arange(cw)[::-1])[None, :])
    r = np.clip(d / max(m, 1), 0, 1)
    ramp = r * r * (3 - 2 * r)
    a_s = np.clip((a - floor) / (255 - floor), 0, 1) * 255 * ramp
    arr[..., 3] = np.where(shadow, a_s, a)
    Image.fromarray(arr.round().astype(np.uint8), "RGBA").save(dst)
    return cw, ch


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--pad", type=int, default=8)
    ap.add_argument("--alpha", type=int, default=8)
    ap.add_argument("--margin", type=float, default=0.2)
    ap.add_argument("--floor", type=int, default=10)
    args = ap.parse_args()
    files: list[Path] = []
    for i in args.inputs:
        p = Path(i)
        files += sorted(p.glob("*.png")) if p.is_dir() else [p]
    for f in files:
        out_dir = Path(args.out) if args.out else f.parent / "trimmed"
        out_dir.mkdir(parents=True, exist_ok=True)
        w, h = trim(f, out_dir / f.name, args.pad, args.alpha, args.margin, args.floor)
        print(f"{f.name} -> {out_dir / f.name} ({w}x{h})")


if __name__ == "__main__":
    main()
