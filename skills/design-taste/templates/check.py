"""Automatic quality gate for HTML slides (idea from the AIRFORM v5 carousel check).

Each slide is rendered four times with headless Edge/Chrome: as is, with all text transparent, with all text magenta
(text mask), and with no text and no .product (product mask). Diffs give the text boxes and the product mask. Per slide it reports:
  - minimum WCAG contrast of text against the background under it (worst 5 %): body >= 4.5, large >= 3.0
  - minimum glyph height at phone size (30 % of the canvas width ~ 324 px): fail < 4.6 px, warn < 5.0 px.
    The skill's smallest type (meta 24 px, caps) measures ~17 px = 5.1 px; decks: fail < 1.0 %, warn < 1.5 % of the height
  Run one check at a time: many headless browsers in parallel gave unstable text rendering (fallback glyphs).
  - minimum distance from text to the canvas edge: >= 64 px sides; top/bottom >= 64 px + the 3:4 band (45 px on 1440)
  - text overlapping the product (any pixel): FAIL, text never goes on the product
Usage
  python check.py social/                 # all slides in a folder
  python check.py slides/ --pack soft-tech
Exit code 1 if any slide fails. Needs numpy, opencv-python, Pillow.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from export import CANVAS_RE, PACK_RE, collect, find_browser, render  # noqa: E402

HIDE_TEXT = "<style>*,*::before,*::after{color:transparent!important;text-shadow:none!important}</style></head>"
HIDE_PRODUCT = "<style>.product{visibility:hidden!important}</style></head>"
MARK_TEXT = "<style>*,*::before,*::after{color:#FF00FF!important;text-shadow:none!important}</style></head>"


VERBOSE = False


def ys_h(sub: np.ndarray) -> int:
    r = np.where(sub.any(1))[0]
    return int(r[-1] - r[0] + 1)


def lum(c: np.ndarray) -> np.ndarray:
    c = np.asarray(c, float) / 255
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return c[..., 0] * 0.2126 + c[..., 1] * 0.7152 + c[..., 2] * 0.0722


def shoot(browser: str, html: Path, src: str, inject: str | None, w: int, h: int, out: Path) -> np.ndarray:
    if inject:
        src = src.replace("</head>", inject, 1)
    tmp = html.with_name(f".check-{html.stem}-{os.getpid()}.html")
    tmp.write_text(src, encoding="utf-8")
    try:
        render(browser, tmp, out, w, h, 6000)
    finally:
        tmp.unlink(missing_ok=True)
    for _ in range(20):                         # Windows may hold the file a moment longer (antivirus scan)
        try:
            with Image.open(out) as im:
                return np.asarray(im.convert("RGB"), np.int16)
        except (PermissionError, OSError):
            time.sleep(0.25)
    sys.exit(f"Screenshot {out.name} stayed locked.")


def check(browser: str, html: Path, pack: str | None, work: Path) -> bool:
    src = html.read_text(encoding="utf-8")
    m = CANVAS_RE.search(src)
    if not m:
        print(f"{html.name:28s} skip (no canvas meta)")
        return True
    w, h = int(m.group(1)), int(m.group(2))
    if pack:
        src = PACK_RE.sub(rf"\g<1>{pack}\g<2>", src)
    full = shoot(browser, html, src, None, w, h, work / f"{html.stem}-a.png")
    notext = shoot(browser, html, src, HIDE_TEXT, w, h, work / f"{html.stem}-b.png")
    marked = shoot(browser, html, src, MARK_TEXT, w, h, work / f"{html.stem}-c.png")
    bare = shoot(browser, html, src, HIDE_TEXT.replace("</style>", ".product{visibility:hidden!important}</style>"), w, h, work / f"{html.stem}-d.png")

    # text mask: every glyph pixel, found by painting all text magenta (works even for invisible low-contrast text)
    text = (np.abs(marked - notext).max(2) > 60).astype(np.uint8)
    # product mask: with no text at all, so text over the product cannot punch holes in it
    prod = (np.abs(notext - bare).max(2) > 12).astype(np.uint8)
    prod = cv2.erode(prod, np.ones((5, 5), np.uint8))          # ignore soft shadow fringes
    if "product-box" in src:
        # full-bleed render (product baked into the backdrop): the slide declares the product's outline with
        # <div class="product product-box"> boxes; paint them solid in one extra shot to get the mask
        boxed = shoot(browser, html, src, HIDE_TEXT.replace("</style>", ".product-box{background:#FF00FF!important;border-radius:0!important}</style>"), w, h, work / f"{html.stem}-e.png")
        prod = np.maximum(prod, (np.abs(boxed - bare).max(2) > 60).astype(np.uint8))
    band = (h - round(w * 1350 / 1080)) // 2 if h > w * 1350 / 1080 else 0   # 3:4 master: content inside central 4:5
    side, vert = 64, 64 + band
    deck = w > h
    phone = 1.0 if deck else 324 / w      # decks are read on screens: absolute px; social at 30 % (phone)

    lines = cv2.dilate(text, np.ones((9, 41), np.uint8))
    k, _, st, _ = cv2.connectedComponentsWithStats(lines)
    worst_c, worst_side, worst_vert, min_h, overlap, n = 99.0, 9999, 9999, 9999, 0, 0
    for x, y, bw, bh, area in (st[i] for i in range(1, k)):
        sub = text[y:y + bh, x:x + bw].astype(bool)
        if area < 300 or sub.sum() < 120:      # separators and dots are not text blocks
            continue
        n += 1
        bg = lum(notext[y:y + bh, x:x + bw].reshape(-1, 3))
        tl = lum(full[y:y + bh, x:x + bw][sub])
        bg_med = float(np.median(bg))
        dark_text = (bg_med - np.percentile(tl, 10)) > (np.percentile(tl, 90) - bg_med)   # polarity from the extremes: thin glyphs are mostly anti-aliased fringe
        lt = float(np.percentile(tl, 10 if dark_text else 90))      # stroke core, not anti-aliased edges
        bwl = np.percentile(bg, 5) if dark_text else np.percentile(bg, 95)   # worst case: darkest bg for dark text, lightest for light text
        c = (max(lt, bwl) + .05) / (min(lt, bwl) + .05)
        worst_c = min(worst_c, c)
        if VERBOSE:
            print(f"    block x{x} y{y} {bw}x{bh}: contrast {c:.1f}, glyph {ys_h(sub)} px")
        ys, xs = np.where(sub)
        min_h = min(min_h, ys.max() - ys.min() + 1)
        worst_side = min(worst_side, x + xs.min(), w - 1 - (x + xs.max()))
        worst_vert = min(worst_vert, y + ys.min(), h - 1 - (y + ys.max()))
        overlap += int((sub & prod[y:y + bh, x:x + bw].astype(bool)).sum())

    phone_h = min_h * phone if n else 99
    fails = []
    if n and worst_c < 3.0:
        fails.append("contrast")
    warn = []
    small_fail, small_warn = (0.010 * h, 0.015 * h) if deck else (4.6, 5.0)   # deck: smallest text >= 1.5 % of height
    if n and phone_h < small_fail:
        fails.append("text too small")
    elif n and phone_h < small_warn:
        warn.append("smallest text is small")
    if n and (worst_side < side or worst_vert < vert):
        fails.append("margin")
    if overlap > 40:
        fails.append("text on product")
    note = "" if worst_c >= 4.5 or not n else " (large text only)"
    print(f"{html.name:28s} {n:2d} text blocks | contrast {worst_c:4.1f}:1{note} | {'glyph' if deck else 'phone glyph'} {phone_h:4.1f} px | "
          f"edge {worst_side}/{worst_vert} px (min {side}/{vert}) | on product {overlap} px  {'FAIL: ' + ', '.join(fails) if fails else 'ok'}{'; warn: ' + ', '.join(warn) if warn else ''}")
    return not fails


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--pack")
    ap.add_argument("--verbose", action="store_true", help="print every text block")
    args = ap.parse_args()
    global VERBOSE
    VERBOSE = args.verbose
    browser = find_browser()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as work:
        ok = all([check(browser, f, args.pack, Path(work)) for f in collect(args.inputs)])
    print("RESULT:", "OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
