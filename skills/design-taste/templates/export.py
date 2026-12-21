"""Export fixed-size HTML slides to PNG (and optionally one PDF) with headless Edge or Chrome.

Usage
  python export.py social/                       # every .html in the folder, sorted by name
  python export.py social/01-cover.html deck/    # files and folders can be mixed
  python export.py social/ --pack shadow-theatre --out ../out/lumen --name lumen-carousel
  python export.py social/ --pdf                 # also one PDF (LinkedIn document carousel)
  python export.py social/ --sheet               # also a 30% contact sheet (phone readability check)

Each slide declares its size: <meta name="canvas" content="1080x1440">.
--pack overrides data-pack on <body> for this export only (the source files are not changed).
Files are named <name>-<nn>.png, e.g. lumen-carousel-01.png (SKILL.md naming rule).
Needs: Microsoft Edge or Google Chrome, Python 3, Pillow. Fonts are local (fonts/, css/fonts.css,
css/house-fonts.css): no network needed.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import time
import sys
import tempfile
from pathlib import Path

from PIL import Image

BROWSERS = [
    os.environ.get("SLIDE_BROWSER", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    shutil.which("msedge") or "",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

CANVAS_RE = re.compile(r'<meta\s+name="canvas"\s+content="(\d+)x(\d+)"', re.I)
PACK_RE = re.compile(r'(<body[^>]*\bdata-pack=")[^"]*(")', re.I)


def available_browsers() -> list[str]:
    seen: list[str] = []
    for b in BROWSERS:
        if b and Path(b).exists() and b not in seen:
            seen.append(b)
    return seen


def find_browser() -> str:
    found = available_browsers()
    if not found:
        sys.exit("No Edge or Chrome found. Set SLIDE_BROWSER to the browser executable.")
    return found[0]


def collect(inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for item in inputs:
        p = Path(item)
        if p.is_dir():
            files += sorted(f for f in p.glob("*.html") if not f.name.startswith("."))
        elif p.suffix.lower() == ".html":
            files.append(p)
    if not files:
        sys.exit("No .html slides found.")
    return files


PAD = 120   # extra window height, cropped away after the screenshot


def render(browser: str, html: Path, out_png: Path, w: int, h: int, budget_ms: int) -> None:
    # Edge headless sometimes exits at once without a screenshot (seen on the AIRFORM project): fall back to the next browser.
    out_png.unlink(missing_ok=True)
    for b in [browser] + [x for x in available_browsers() if x != browser]:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            cmd = [
                b, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                "--force-device-scale-factor=1", f"--window-size={w},{h + PAD}",
                f"--virtual-time-budget={budget_ms}", f"--user-data-dir={profile}",
                f"--screenshot={out_png.resolve()}", html.resolve().as_uri(),
            ]
            try:
                subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
            except subprocess.TimeoutExpired:
                pass   # a hung headless browser: try the next one
        if out_png.exists():
            break
    else:
        sys.exit(f"No browser produced a screenshot for {html.name}.")
    # the PNG can still be growing or locked for a moment after the browser exits (a headless child process or the
    # antivirus): wait until its size is stable, then retry the read
    last = -1
    for _ in range(40):
        size = out_png.stat().st_size
        if size == last and size > 0:
            break
        last = size
        time.sleep(0.15)
    for attempt in range(20):
        try:
            img = Image.open(out_png)
            img.load()
            break
        except (PermissionError, OSError):
            time.sleep(0.25)
    else:
        sys.exit(f"Screenshot for {html.name} stayed locked.")
    if img.size[0] >= w and img.size[1] >= h and img.size != (w, h):
        # normal case: the window is PAD px taller than the canvas (headless sometimes gave a viewport ~15 px short of
        # --window-size, and padding that silently moved every bottom-anchored element up); the page is fixed-size at the top
        img.crop((0, 0, w, h)).save(out_png)
        return
    if img.size != (w, h):  # some builds add or drop a few pixels: crop or pad to the exact canvas
        fixed = Image.new("RGB", (w, h), img.getpixel((0, 0)))
        fixed.paste(img.crop((0, 0, min(w, img.width), min(h, img.height))), (0, 0))
        fixed.save(out_png)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="out")
    ap.add_argument("--name", default="slide", help="file prefix, e.g. lumen-carousel")
    ap.add_argument("--pack", help="style pack id to apply to every slide (e.g. quiet-rams)")
    ap.add_argument("--debug", action="store_true", help="draw the safe zone and margins")
    ap.add_argument("--pdf", action="store_true", help="also write <name>.pdf with one page per slide")
    ap.add_argument("--sheet", action="store_true", help="also write <name>-sheet.png at 30%% size")
    ap.add_argument("--budget", type=int, default=6000, help="ms to wait for fonts and images")
    args = ap.parse_args()

    browser = find_browser()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pngs: list[Path] = []

    for i, html in enumerate(collect(args.inputs), 1):
        src = html.read_text(encoding="utf-8")
        m = CANVAS_RE.search(src)
        if not m:
            print(f"skip {html.name}: no <meta name=\"canvas\">")
            continue
        w, h = int(m.group(1)), int(m.group(2))
        if args.pack:
            src = PACK_RE.sub(rf"\g<1>{args.pack}\g<2>", src)
        if args.debug:
            src = src.replace('class="canvas', 'class="debug canvas', 1)
        tmp = html.with_name(f".export-{html.stem}-{os.getpid()}.html")  # same folder so relative CSS and images resolve
        tmp.write_text(src, encoding="utf-8")
        target = out / f"{args.name}-{i:02d}.png"
        try:
            render(browser, tmp, target, w, h, args.budget)
        finally:
            tmp.unlink(missing_ok=True)
        pngs.append(target)
        print(f"{html.name} -> {target} ({w}x{h})")

    if args.pdf and pngs:
        pages = [Image.open(p).convert("RGB") for p in pngs]
        pdf = out / f"{args.name}.pdf"
        pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=72)
        print(f"pdf -> {pdf}")

    if args.sheet and pngs:
        thumbs = [Image.open(p).convert("RGB") for p in pngs]
        thumbs = [t.resize((round(t.width * .3), round(t.height * .3)), Image.LANCZOS) for t in thumbs]
        gap, cols = 16, min(5, len(thumbs))
        rows = -(-len(thumbs) // cols)
        tw, th = max(t.width for t in thumbs), max(t.height for t in thumbs)
        sheet = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * th + (rows + 1) * gap), (250, 250, 248))
        for k, t in enumerate(thumbs):
            r, c = divmod(k, cols)
            sheet.paste(t, (gap + c * (tw + gap), gap + r * (th + gap)))
        sheet_path = out / f"{args.name}-sheet.png"
        sheet.save(sheet_path)
        print(f"sheet -> {sheet_path}")


if __name__ == "__main__":
    main()
