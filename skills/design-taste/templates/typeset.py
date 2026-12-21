"""Typeset the small things in a slide (references/details.md): diameter sign, units, ×, minus, ranges.

Usage
  python typeset.py slide.html            # report only (exit 1 if something needs fixing)
  python typeset.py slide.html --fix      # rewrite the file in place (a .bak copy is kept)

Why: none of our fonts has U+2300 (diameter sign) or U+202F (narrow no-break space). A typed "⌀" or narrow
space falls back to a system font with the wrong weight; "Ø" is a letter, not the sign. css/details.css draws
the sign (.dia) and spaces units with a margin (.u), so the HTML should use those spans.
Rules applied to text outside tags (never inside <style>, <script>, attributes or comments):
  Ø 661 / ⌀661 / ø 661        -> <span class="dia"></span>661
  180 x 180 / 180x180 / 180×180 -> 180<span class="x">×</span>180
  661 mm / 661mm / 2700 K        -> 661<span class="u">mm</span>   (SI units after a number)
  -5 (hyphen before a digit)     -> −5 (U+2212)
  2700-3000 K (number-number)    -> 2700<span class="rng">–</span>3000   (only when both sides are 2-5 digits and
                                    not part of a date such as 2026-12-20)
Report-only items: a double space, " - " used as a dash, straight quotes after a number (use ″ ′).
"""
import argparse
import re
import shutil
import sys

UNITS = r"(?:mm|cm|m|km|kg|g|W|kW|Wh|mAh|lm|lx|K|V|Hz|kHz|dB|h|min|s|ms|cd|Ra|IP\d\d|°C|%)"
SKIP = re.compile(r"(<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->|<[^>]+>)", re.S | re.I)

RULES = [
    ("diameter sign", re.compile(r"[ØøⰀ⌀]\s?(?=\d)"), '<span class="dia"></span>'),
    ("multiplication sign", re.compile(r"(?<=\d)\s?[x×]\s?(?=\d)"), '<span class="x">×</span>'),
    ("number-unit space", re.compile(r"(?<=\d)[ \u00a0\u2009\u202f]?(" + UNITS + r")(?![\w])"), r'<span class="u">\1</span>'),
    ("minus sign", re.compile(r"(?<![\w\-–])-(?=\d)"), "−"),
    ("range dash", re.compile(r"(?<![\d\-])(\d{2,5})\s?[-–]\s?(\d{2,5})(?![\d\-])"), r'\1<span class="rng">–</span>\2'),
]
WARN = [
    ("double space", re.compile(r"\S  +\S")),
    ("hyphen used as a dash", re.compile(r"\s-\s")),
    ("straight quote after a number (use ′ ″)", re.compile(r"\d['\"]")),
]


def process(text, fix):
    out, issues = [], []
    pos = 0
    for m in SKIP.finditer(text):
        chunk = text[pos:m.start()]
        out.append(fix_chunk(chunk, fix, issues))
        out.append(m.group(0))
        pos = m.end()
    out.append(fix_chunk(text[pos:], fix, issues))
    return "".join(out), issues


def fix_chunk(chunk, fix, issues):
    if not chunk.strip():
        return chunk
    for name, rx, rep in RULES:
        for m in rx.finditer(chunk):
            issues.append((name, m.group(0).strip() or m.group(0)))
        if fix:
            chunk = rx.sub(rep, chunk)
    for name, rx in WARN:
        for m in rx.finditer(chunk):
            issues.append((name + " (check by hand)", m.group(0)))
    return chunk


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--fix", action="store_true")
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        src = open(f, encoding="utf8").read()
        new, issues = process(src, a.fix)
        for name, s in issues:
            print(f"{f}: {name}: {s!r}")
        if a.fix and new != src:
            shutil.copyfile(f, f + ".bak")
            open(f, "w", encoding="utf8").write(new)
            print(f"{f}: fixed ({len(issues)} items), backup {f}.bak")
        bad += bool(issues) and not a.fix
        if not issues:
            print(f"{f}: clean")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
