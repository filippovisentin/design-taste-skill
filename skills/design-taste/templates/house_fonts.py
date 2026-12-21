"""Build the house fonts of the product-design-content system from OFL sources.

Usage (from templates/):  python house_fonts.py
Sources live in fonts/src/ (OFL faces + their OFL.txt). Each recipe instances a variable source at fixed axis
values, freezes chosen stylistic sets into the default glyphs (cmap remap), swaps single alternates (swap), applies
small glyph edits (edits: functions in EDITS), optionally bakes tracking, renames the family (the OFL requires
a new name for a modified version) and writes WOFF2 files to fonts/house/ plus the @font-face blocks in
css/house-fonts.css. Proprietary faces are never used as sources. Needs fontTools + brotli.
"""
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
SRC = HERE / "fonts" / "src"
OUT = HERE / "fonts" / "house"

# One recipe per style. name = new family name; source = file in fonts/src; axes = fixed values per weight;
# freeze = stylistic sets made default; note = what was changed (goes into the font's description).
RECIPES = [
    {
        "name": "Plinth Grotesk",
        "source": "InstrumentSans[wdth,wght].ttf",
        "weights": [400, 500, 600, 700],
        "axes": {"wdth": 100},
        "freeze": ["ss02", "ss03", "ss04", "ss07", "ss09"],
        "note": "single-storey a, straight-tail y, clean K/k, spurless G, crossing-tail Q as defaults",
    },
    {
        "name": "Plinth Grotesk Condensed",
        "source": "InstrumentSans[wdth,wght].ttf",
        "weights": [600, 700],
        "axes": {"wdth": 80},
        "freeze": ["ss02", "ss03", "ss04", "ss07", "ss09"],
        "note": "width 80 instance for titles, numerals and spec slides; same alternates as Plinth Grotesk",
    },
    {
        "name": "Plinth Serif",
        "source": "Fraunces[SOFT,WONK,opsz,wght].ttf",
        "weights": [300, 400, 500, 600],
        "axes": {"opsz": 144, "SOFT": 50, "WONK": 1},
        "freeze": [],
        "swap": {"ampersand": "ampersand.alt"},
        "note": "display cut for 48 px and up: optical size 144, half-soft serifs (SOFT 50), leaning h/m/n kept "
                "(WONK 1), classic ampersand as default",
    },
    {
        "name": "Plinth Serif Text",
        "source": "Fraunces[SOFT,WONK,opsz,wght].ttf",
        "weights": [400, 600],
        "axes": {"opsz": 24, "SOFT": 50, "WONK": 0},
        "freeze": ["ss01"],
        "note": "text cut for 18-44 px: optical size 24, half-soft serifs, upright h/m/n/s and classic ampersand frozen",
    },
    {
        "name": "Plinth Mono",
        "source": "MartianMono[wdth,wght].ttf",
        "weights": [300, 400, 500],
        "axes": {"wdth": 112.5},
        "freeze": [],
        "edits": ["square_dot_zero", "light_interpunct"],
        "note": "wide 112.5 instance; zero with a square centre dot instead of a slash; interpunct reduced to 60% "
                "so tag-row separators stay quieter than the words; tabular by construction",
    },
]
STYLE = {300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold"}


def track(font: TTFont, em_fraction: float) -> None:
    """Bake tracking into the font: add the same amount to every non-zero advance width."""
    delta = round(em_fraction * font["head"].unitsPerEm)
    hmtx = font["hmtx"].metrics
    for g, (adv, lsb) in hmtx.items():
        if adv > 0:
            hmtx[g] = (max(0, adv + delta), lsb)


def freeze(font: TTFont, tags: list[str]) -> None:
    """Make the substitutions of the given features the default glyphs, by remapping the cmap."""
    gsub = font["GSUB"].table
    sub = {}
    for fr in gsub.FeatureList.FeatureRecord:
        if fr.FeatureTag in tags:
            for li in fr.Feature.LookupListIndex:
                for st in gsub.LookupList.Lookup[li].SubTable:
                    st = getattr(st, "ExtSubTable", st)
                    if hasattr(st, "mapping"):
                        sub.update(st.mapping)
    for table in font["cmap"].tables:
        if table.isUnicode():
            for cp, g in list(table.cmap.items()):
                # follow chains (a -> a.ss02, ydieresis.ss01 -> ...ss03)
                seen = 0
                while g in sub and seen < 4:
                    g, seen = sub[g], seen + 1
                table.cmap[cp] = g



def swap(font: TTFont, mapping: dict[str, str]) -> None:
    """Point the cmap at alternate glyphs (e.g. ampersand -> ampersand.alt)."""
    order = set(font.getGlyphOrder())
    for table in font["cmap"].tables:
        if table.isUnicode():
            for cp, g in list(table.cmap.items()):
                if g in mapping and mapping[g] in order:
                    table.cmap[cp] = mapping[g]


def _contours(glyph):
    start = 0
    for end in glyph.endPtsOfContours:
        yield start, end
        start = end + 1


def _area(pts) -> float:
    return sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2


def square_dot_zero(font: TTFont) -> None:
    """Replace the slash of the zero (its 4-point third contour) with a square dot centred in the counter.

    Size follows the weight: side = 1.3 x the stem of the bar glyph. Winding is kept from the old slash."""
    glyf = font["glyf"]
    zero, bar = glyf["zero"], glyf["bar"]
    bar.recalcBounds(glyf)
    stem = bar.xMax - bar.xMin
    spans = list(_contours(zero))
    if len(spans) != 3 or spans[2][1] - spans[2][0] != 3:
        raise ValueError("zero does not have the expected ring + counter + slash structure")
    cs, ce = spans[1]
    counter = [zero.coordinates[i] for i in range(cs, ce + 1)]
    cx = (min(p[0] for p in counter) + max(p[0] for p in counter)) / 2
    cy = (min(p[1] for p in counter) + max(p[1] for p in counter)) / 2
    h = round(stem * 1.3 / 2)
    ss, se = spans[2]
    old = [zero.coordinates[i] for i in range(ss, se + 1)]
    sq = [(cx - h, cy - h), (cx - h, cy + h), (cx + h, cy + h), (cx + h, cy - h)]  # clockwise
    if (_area(sq) > 0) != (_area(old) > 0):
        sq.reverse()
    for k, (x, y) in enumerate(sq):
        zero.coordinates[ss + k] = (round(x), round(y))
        zero.flags[ss + k] = zero.flags[ss + k] | 1  # on-curve
    zero.recalcBounds(glyf)


def light_interpunct(font: TTFont, scale: float = 0.6) -> None:
    """Shrink the middle dot about its centre, so tag-row separators are quieter than the words."""
    glyf = font["glyf"]
    for name in ("periodcentered",):
        g = glyf[name]
        if g.isComposite():
            continue
        g.recalcBounds(glyf)
        cx, cy = (g.xMin + g.xMax) / 2, (g.yMin + g.yMax) / 2
        for i, (x, y) in enumerate(g.coordinates):
            g.coordinates[i] = (round(cx + (x - cx) * scale), round(cy + (y - cy) * scale))
        g.recalcBounds(glyf)


EDITS = {"square_dot_zero": square_dot_zero, "light_interpunct": light_interpunct}

def rename(font: TTFont, family: str, style: str, note: str, source_family: str) -> None:
    name = font["name"]
    full = f"{family} {style}"
    ps = f"{family.replace(' ', '')}-{style}"
    for rec in list(name.names):
        if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 21, 22, 25):
            name.removeNames(nameID=rec.nameID)
    for nid, val in ((1, family), (2, style if style in ("Regular", "Bold") else "Regular"), (3, f"house;{ps}"),
                     (4, full), (6, ps), (16, family), (17, style),
                     (10, f"House font of the product-design-content system. Modified version of {source_family} "
                          f"(SIL OFL 1.1): {note}. Renamed as the OFL requires.")):
        name.setName(val, nid, 3, 1, 0x409)
    if style not in ("Regular", "Bold"):
        name.setName(f"{family} {style}", 1, 3, 1, 0x409)
    font["OS/2"].usWeightClass = {v: k for k, v in STYLE.items()}[style]


def build() -> list[str]:
    OUT.mkdir(parents=True, exist_ok=True)
    built = set()
    css = ["/* House fonts (generated by house_fonts.py). Modified OFL faces, renamed. */"]
    for r in RECIPES:
        for w in r["weights"]:
            f = TTFont(SRC / r["source"])
            src_family = f["name"].getDebugName(16) or f["name"].getDebugName(1)
            axes = {**r["axes"], "wght": w}
            f = instancer.instantiateVariableFont(f, axes)
            freeze(f, r["freeze"])
            if r.get("swap"):
                swap(f, r["swap"])
            for e in r.get("edits", []):
                EDITS[e](f)
            if r.get("track"):
                track(f, r["track"])
            rename(f, r["name"], STYLE[w], r["note"], src_family)
            fn = f"{r['name'].replace(' ', '')}-{STYLE[w]}.woff2"
            f.flavor = "woff2"
            f.save(OUT / fn)
            built.add(fn)
            css.append(f"@font-face {{ font-family: '{r['name']}'; font-style: normal; font-weight: {w}; "
                       f"font-display: block; src: url(../fonts/house/{fn}) format('woff2'); }}")
    (HERE / "css" / "house-fonts.css").write_text("\n".join(css) + "\n", encoding="utf-8")
    used = {r["source"].split("[")[0] for r in RECIPES}
    for lic in SRC.glob("*OFL*.txt"):
        if lic.name.split("-OFL")[0] in used:
            (OUT / lic.name).write_bytes(lic.read_bytes())
            built.add(lic.name)
    for old in OUT.iterdir():  # drop outputs of recipes that no longer exist
        if old.is_file() and old.name not in built:
            old.unlink()
    return css[1:]


if __name__ == "__main__":
    for line in build():
        print(line[:110])
