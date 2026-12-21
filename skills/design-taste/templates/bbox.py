"""Measure the product box in a full-bleed render (product baked into a studio backdrop).

Usage:  python bbox.py render.png [--canvas 1080x1440] [--thr 18]
A studio sweep is smooth (slow gradients, soft shadows); the product has crisp edges. Edges stronger than --thr
(Sobel magnitude on a lightly blurred grey image) are closed into regions; regions above 0.5 % of the frame are
product, and their union box is reported. Lower --thr for a low-contrast product (white on white).
Prints the box in render pixels and, for a slide where the render fills the canvas (object-fit: cover, centred),
the CSS for <div class="product product-box" style="..."> that check.py uses as the product mask.
Soft shadows below the threshold are ignored on purpose (text may sit on a faint shadow, never on the object).
"""
import argparse

import numpy as np
from PIL import Image


def product_box(path: str, thr: int = 18):
    import cv2
    g = np.asarray(Image.open(path).convert("L"))
    h, w = g.shape
    s = 1000 / max(h, w)                                   # work at ~1000 px
    small = cv2.resize(g, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (3, 3), 0).astype(np.float32)
    mag = cv2.magnitude(cv2.Sobel(small, cv2.CV_32F, 1, 0), cv2.Sobel(small, cv2.CV_32F, 0, 1))
    edges = (mag > thr * 4).astype(np.uint8)
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(closed)
    keep = [st[i] for i in range(1, n) if st[i][2] * st[i][3] > closed.size * 0.005]
    if not keep:
        return None, (w, h)
    x0 = min(k[0] for k in keep); y0 = min(k[1] for k in keep)
    x1 = max(k[0] + k[2] for k in keep); y1 = max(k[1] + k[3] for k in keep)
    return (int(x0 / s), int(y0 / s), int(x1 / s), int(y1 / s)), (w, h)


def to_canvas(box, size, cw, ch):
    """Map a render box to canvas px for object-fit: cover, centred."""
    w, h = size
    s = max(cw / w, ch / h)
    ox, oy = (w * s - cw) / 2, (h * s - ch) / 2
    x0, y0, x1, y1 = box
    return round(x0 * s - ox), round(y0 * s - oy), round(x1 * s - ox), round(y1 * s - oy)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("render")
    ap.add_argument("--canvas", default="1080x1440")
    ap.add_argument("--thr", type=int, default=18)
    a = ap.parse_args()
    box, size = product_box(a.render, a.thr)
    if not box:
        raise SystemExit("no product found: lower --thr")
    cw, ch = map(int, a.canvas.split("x"))
    x0, y0, x1, y1 = to_canvas(box, size, cw, ch)
    print(f"render box {box} of {size}")
    print(f"canvas box x {x0}-{x1}, y {y0}-{y1} ({x1 - x0} x {y1 - y0}, fill {(x1 - x0) * (y1 - y0) / (cw * ch):.0%} of the canvas)")
    print(f'<div class="product product-box" style="left:{x0}px; top:{y0}px; width:{x1 - x0}px; height:{y1 - y0}px"></div>')
