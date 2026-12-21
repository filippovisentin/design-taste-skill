"""Product boxes for an alpha render placed on a slide.

python place.py <render.png> <left> <top> <width> [--split 60]
Prints the image tag style and product-box divs (body = rows wider than --split px in the
source; cord/stem = the thin rows above it) mapped to canvas pixels, clipped to the canvas.
"""
import argparse
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("render")
ap.add_argument("left", type=float)
ap.add_argument("top", type=float)
ap.add_argument("width", type=float)
ap.add_argument("--split", type=int, default=60)
ap.add_argument("--canvas", default="1080x1440")
ap.add_argument("--segments", action="store_true", help="one box per vertical run of rows (exploded stacks)")
a = ap.parse_args()
cw, ch = map(int, a.canvas.split("x"))
im = Image.open(a.render)
al = np.asarray(im.convert("RGBA"))[..., 3] > 128
H, W = al.shape
k = a.width / W
rows = al.sum(1)


def box(y0, y1, label):
    xs = np.where(al[y0:y1 + 1].any(0))[0]
    x0, x1 = a.left + xs.min() * k, a.left + (xs.max() + 1) * k
    t0, t1 = a.top + y0 * k, a.top + (y1 + 1) * k
    x0, t0, x1, t1 = max(x0, 0), max(t0, 0), min(x1, cw), min(t1, ch)
    if x1 <= x0 or t1 <= t0:
        return
    print(f'<div class="product product-box" style="left:{x0:.0f}px; top:{t0:.0f}px; width:{x1-x0:.0f}px; height:{t1-t0:.0f}px"></div> <!-- {label} -->')


if a.segments:
    on, s = rows > 0, None
    for y in range(H + 1):
        v = y < H and on[y]
        if v and s is None:
            s = y
        if not v and s is not None:
            box(s, y - 1, f"part rows {s}-{y-1}")
            s = None
body = np.where(rows > a.split)[0] if not a.segments else []
if len(body):
    by0, by1 = body.min(), body.max()
    ys = np.where(rows > 0)[0]
    if ys.min() < by0:
        box(ys.min(), by0 - 1, "stem/cord")
    box(by0, by1, "body")
    print(f"<!-- body {(by1-by0+1)*k:.0f} px tall = {(by1-by0+1)*k/ch*100:.0f}% of the height, "
          f"{(np.where(al[by0:by1+1].any(0))[0].max()-np.where(al[by0:by1+1].any(0))[0].min()+1)*k/cw*100:.0f}% of the width -->")
print(f'img style="left:{a.left:.0f}px; top:{a.top:.0f}px; width:{a.width:.0f}px"')
