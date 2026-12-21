"""Prepare a transparent render for the dimension image (deck/04-dimensions.html).

Usage:  python dimbox.py render.png --out trimmed.png [--thin 0.06] [--alpha 128]
1. Crops the RGBA render to the product box with NO margin, so the <img> edges are the product extremes.
2. Finds the BODY inside that box: rows whose opaque width is below --thin x the widest row are thin appendages
   (a pendant cord, a stem, a cable) and are left out of the height arrow.
3. Prints the CSS custom properties for the figure: --dim-top / --dim-bottom (fractions of the image height where the
   body starts and ends) and --dim-left / --dim-right (fractions of the width at the widest row), plus the aspect ratio.
Arrow ends then sit on measured extremes, never placed by eye. Numbers on the arrows still come from the model or
the user (measure in Blender), never from pixels.
"""
import argparse
import json

import numpy as np
from PIL import Image


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("render")
    ap.add_argument("--out", required=True)
    ap.add_argument("--thin", type=float, default=0.06)
    ap.add_argument("--alpha", type=int, default=128, help="alpha (0-255) that counts as product")
    a = ap.parse_args()

    im = Image.open(a.render).convert("RGBA")
    al = np.asarray(im)[..., 3]
    mask = al >= a.alpha
    ys, xs = np.nonzero(mask)
    if not len(ys):
        raise SystemExit("no opaque pixels: is this a transparent render?")
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = im.crop((x0, y0, x1, y1))
    crop.save(a.out)
    m = mask[y0:y1, x0:x1]
    h, w = m.shape
    widths = m.sum(1)
    body_rows = np.nonzero(widths >= a.thin * widths.max())[0]
    bt, bb = body_rows.min(), body_rows.max() + 1
    widest = int(np.argmax(widths))
    cols = np.nonzero(m[widest])[0]
    res = {"image": a.out, "size": [w, h], "aspect": round(w / h, 5),
           "dim_top": round(bt / h, 5), "dim_bottom": round(bb / h, 5),
           "dim_left": round(cols.min() / w, 5), "dim_right": round((cols.max() + 1) / w, 5)}
    print(json.dumps(res))
    print(f'style="aspect-ratio:{w}/{h}; --dim-top:{res["dim_top"]}; --dim-bottom:{res["dim_bottom"]}; '
          f'--dim-left:{res["dim_left"]}; --dim-right:{res["dim_right"]}"')


if __name__ == "__main__":
    main()
