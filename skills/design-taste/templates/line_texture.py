"""Clean and texture a Freestyle line render (airform_line_drawing.py, 200 %) into a canary drawing.
python line_texture.py <in.png> <out.png> [--mask AIRFORM_mask_<shot>.png] [--colour F7D23E] [--grain 0.55] [--scale 0.5]
1. remove blobs: anything thicker than the stroke (film micro-wrinkle silhouettes render as filled
   leaves); found by a morphological opening with a disk wider than the stroke, so lines survive;
2. downsize (supersampled edges);
3. crayon texture: paper-tooth grain multiplies the stroke alpha and bites into its edges,
   so the line reads drawn, not vector-perfect (2026-12-21, AIRFORM cobalt/black carousel)."""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--colour", default="F7D23E"); ap.add_argument("--grain", type=float, default=0.55)
ap.add_argument("--scale", type=float, default=0.5); ap.add_argument("--blob", type=int, default=0)   # 0 = off (stains are now removed at the source); else > stroke half-width (~16 px at 200 %)
ap.add_argument("--seed", type=int, default=11)
ap.add_argument("--mask", help="silhouette render (AIRFORM_mask_<shot>.png): adds a continuous outer contour")
ap.add_argument("--smooth", type=float, default=6.0, help="mask blur (px at 200 %%) before the contour: irons out seam wrinkles")
ap.add_argument("--min-mark", type=float, default=0.0, help="drop marks whose longest side is under this many stroke widths (tiny engravings, LED dots)")
ap.add_argument("--half", type=float, default=15.0, help="contour half-width, px at 200 %% (Freestyle stroke ~16)")
a = ap.parse_args()
A = np.asarray(Image.open(a.src).getchannel("A")).astype(np.float32) / 255
if a.blob:
  on = A > 0.35
  yy, xx = np.mgrid[-a.blob:a.blob + 1, -a.blob:a.blob + 1]
  disk = (xx ** 2 + yy ** 2) <= a.blob ** 2
  blobs = ndi.binary_opening(on, structure=disk)                    # only shapes wider than 2 * blob survive
  blobs = ndi.binary_dilation(blobs, iterations=1)
  print("blob px removed:", int(blobs.sum()), "of", int(on.sum()))
  A = np.where(blobs, 0, A)
if a.mask:
    M = np.asarray(Image.open(a.mask).getchannel("A")).astype(np.float32) / 255
    M = ndi.gaussian_filter(M, a.smooth) > 0.5
    holes = ndi.binary_fill_holes(M) & ~M         # fill only specks: real openings (inside the arch,
    hl, hn = ndi.label(holes)                       # gaps between folds) keep their contour
    if hn:
        hs = ndi.sum(holes, hl, range(1, hn + 1)); small = 1 + np.where(hs < 0.002 * M.sum())[0]
        M = M | np.isin(hl, small)
    lab, n = ndi.label(M)                      # drop specks smaller than 0.5 % of the product
    if n > 1:
        sizes = ndi.sum(M, lab, range(1, n + 1)); keep = np.isin(lab, 1 + np.where(sizes > 0.005 * sizes.max())[0])
        M = keep
    d_in = ndi.distance_transform_edt(M); d_out = ndi.distance_transform_edt(~M)
    sd = np.where(M, d_in, -d_out)             # signed distance to the silhouette, px
    C = np.clip(a.half + 0.5 - np.abs(sd), 0, 1)   # anti-aliased band centred on the edge
    A = np.maximum(A, C)
if a.min_mark:
    lab, n = ndi.label(A > 0.2)
    lim = a.min_mark * 2 * a.half
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) < lim:
            A[sl][lab[sl] == i] = 0
im = Image.fromarray((A * 255).astype(np.uint8))
W, H = int(im.width * a.scale), int(im.height * a.scale)
A = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
rng = np.random.default_rng(a.seed)
tooth = ndi.gaussian_filter(rng.random((H, W)).astype(np.float32), 0.8)          # fine paper tooth
tooth = (tooth - tooth.mean()) / (tooth.std() + 1e-6)
streak = ndi.gaussian_filter(rng.random((H, W)).astype(np.float32), (0.6, 3.0))  # slight drag of the crayon
streak = (streak - streak.mean()) / (streak.std() + 1e-6)
g = 0.5 + 0.5 * np.tanh(0.9 * tooth + 0.5 * streak)                              # 0..1
alpha = np.clip(A * (1 - a.grain * (1 - g)) * 1.25 - 0.08, 0, 1)               # grain lightens the inside, bites the edges
c = tuple(int(a.colour[i:i + 2], 16) for i in (0, 2, 4))
out = np.zeros((H, W, 4), np.uint8); out[..., 0], out[..., 1], out[..., 2] = c
out[..., 3] = (alpha * 255).astype(np.uint8)
Image.fromarray(out, "RGBA").save(a.dst)
print("saved", a.dst, W, H)
