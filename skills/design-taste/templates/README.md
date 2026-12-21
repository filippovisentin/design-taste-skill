# Slide templates

Fixed-size HTML slides that read every colour, font and texture from the chosen style pack. Edit text and swap the placeholders for renders; never restyle per slide.

| File | Canvas | Use |
|---|---|---|
| social/01-cover.html | 1080×1440 | Cover: title in the quiet top third, CMF row and slide number. Object 25-45% (editorial hook) or 60-70% (utility cover): the pack decides (quiet-rams: 60-70%) |
| social/02-statement.html | 1080×1440 | One decision in one sentence, small object as anchor |
| social/03-cmf.html | 1080×1440 | Macro on top, three named finishes, CMF tag row |
| social/04-exploded.html | 1080×1440 | Parts on one axis, 3-5 labels on one column, 1 px leaders |
| social/05-lineup.html | 1080×1440 | 3 variants on one baseline, same light, names below |
| social/06-close.html | 1080×1440 | Hero echo, museum-label credit, ONE call to action |
| social/07-quiet.html | 1080×1440 | Quiet slide: zero words, object 25-45% cut 5-10% by one edge (place it where the rhythm needs a pause) |
| deck/01-cover.html | 1920×1080 | Deck cover with credit stripe |
| deck/02-specs.html | 1920×1080 | Feasibility: exploded or section + key-value specs on a hairline |
| deck/03-lineup.html | 1920×1080 | Finishes or variants on one baseline, title in the left column, names under each object |
| deck/04-dimensions.html | 1920×1080 | Dimension image: cut-out render with 2 arrows drawn on it (css/dims.css), name + ruled label stacks right. Prepare the render with `python dimbox.py render.png --out trimmed.png` and paste the printed style; numbers come from the model, never from pixels (references/product-sheet.md). Line ends and number style follow the pack's detail kit (css/details.css; editorial kit needs js/details.js) |

The other slides of the 10-slide template (narrative.md) are variations: copy the closest file. For 4:5 LinkedIn pages change the body class to `canvas canvas--social-45` and the meta to `1080x1350`.

## Use
1. Copy `templates/` into the project folder (e.g. `<project>/slides/`) and put renders in `<project>/renders/` (transparent PNG with a shadow-catcher shadow). Then `python templates/trim.py renders/` → `renders/trimmed/`: crops to the product plus a margin and fades the shadow to zero, so no darker rectangle shows on the slide.
2. Set the pack once for every slide: `data-pack="<pack id>"` on `<body>` (ids = file names in references/styles/), or pass `--pack` at export. Colour Block also takes `data-family="sage"` or `"lilac"` (default cobalt).
3. Replace each `<div class="placeholder">` with `<img src="../renders/trimmed/<file>.png" alt="...">`. Keep `<div class="contact-shadow">` only if the render has no shadow of its own. Size each object from the trimmed render: measure the product box (alpha, non-black pixels), then set the figure's left/top/width/height so the object meets the pack's fill. Exploded leaders point at part centres measured the same way.
4. Edit the copy; keep the word budgets of narrative.md. Text never goes over the product.
5. Export:
   ```
   python templates/export.py slides/ --name lumen-carousel --out out/ --sheet        # PNGs + 30% contact sheet
   python templates/export.py slides/ --name lumen-linkedin --pdf                     # + one PDF
   python templates/export.py slides/ --debug                                          # safe zone overlay
   ```
   Needs Edge or Chrome and Pillow; web fonts load from Google Fonts, so export online (or install the fonts).
6. `python templates/check.py slides/ --pack <pack>`: four renders per slide; reports text contrast, phone glyph size, margins and text over the product (exit 1 on FAIL). Run it alone, not in parallel with other exports.
7. Look at the contact sheet at 30% (the check cannot see a sticker box, a cut part or a dull lineup), then run the quality gate in SKILL.md and the pack's own gate.

## Rules built into the CSS
- Social master canvas 1080×1440 with all content inside the central 1350 (`.safe` = 45 px band + 64 px margin); deck 1920×1080 with 96 px margins.
- Type scale of visual-system.md (social hook 88, headline 68, body 34, label 28, tag 26, meta 24 px; deck 104 / 52 / 30 / 22 / 18 / 17).
- Backdrop falloff made by light (one darker corner, position per pack), 2-8% grain per pack.
- Secondary text tokens are checked >= 4.5:1 on every backdrop value of every pack. No orange, terracotta or coral token exists.
- Licensed faces first (Neue Haas, Editorial New, PP Mori, GT Sectra, Söhne, Druk), free fallbacks second (Inter Tight, Instrument Serif, Newsreader, DM Mono, Anton, Doto, Playfair Display).

## Pack layouts (v4.1)
`css/layouts.css` changes composition per pack (packs.css only changes colour and type). Add the role class to <body>:
`slide--cover` on the social cover (1080 x 1440), `slide--deck-cover` on the deck cover (1920 x 1080). Each of the
24 packs has its own cover decision (e.g. swiss-poster huge name at the foot, blueprint sheet + title block,
luxury-campaign credits stack, industrial-catalogue tile + tab). Inner slides still share one layout per role.
Decoration lives in pseudo-elements; draw frame lines with gradients, not `border` (check.py reads a border as text).

## Full-bleed renders (v4.1)
A render that fills the canvas (studio sweep baked in) is part of the background, so check.py cannot see the product.
Measure it with `python bbox.py render.png` (edge-based box, mapped to the canvas for `object-fit: cover`) and paste the
printed `<div class="product product-box" style="...">` into the slide (one box per part if needed, e.g. an exploded stack).
check.py paints these boxes in an extra shot and fails any text on them. Note: the pack cover layouts in css/layouts.css
style the CSS placeholder; with a full-bleed render the cover decision comes from crop and type (see references/taste.md).
Tested on AIRFORM v6 (`test-airform/`, 8 slides, quiet-rams).

Never set a text colour with `!important`: check.py finds text by repainting it magenta with `!important`, so an
`!important` colour hides that text from the gate (found on the AIRFORM deck close slide: "0 text blocks").

## Fonts (v4)
The free fallback faces are local: `fonts/*.woff2` (latin + latin-ext, SIL OFL) declared in `css/fonts.css`, imported by `base.css`. No network is needed to export or check, and the headless screenshot no longer races a web-font download (that race gave false "text too small" fails). To add a face: download its latin woff2 from Google Fonts into `fonts/` and add an `@font-face` block to `css/fonts.css`. Licensed faces named first in each pack still win when installed on the machine.

## House fonts
`python house_fonts.py` builds the system's own faces from OFL sources in `fonts/src/` into `fonts/house/` and `css/house-fonts.css` (imported by base.css). A recipe = source + fixed axes + stylistic sets frozen as defaults + new name (the OFL requires renaming a modified font). v1: **Plinth Grotesk** 400-700 and **Plinth Grotesk Condensed** 600-700, from Instrument Sans (single-storey a, straight y, clean K/k, spurless G, crossing-tail Q). Used first in soft-tech and colour-block. v2: **Plinth Serif** 300-600 (Fraunces, opsz 144, SOFT 50, leaning h/m/n, classic &; 48 px and up), **Plinth Serif Text** 400/600 (Fraunces opsz 24, upright; 18-44 px) and **Plinth Mono** 300-500 (Martian Mono, wide 112.5, square-dot zero, lighter interpunct). Recipes can also `swap` single alternates and run glyph `edits`. Proposed pack mapping: `research/house-fonts-v2.md`. Never use a proprietary face as a source. `python fontcheck.py [pack]` shows which face really renders per role.

## Details (references/details.md)
- `css/details.css` (linked by every template): drawn diameter sign `<span class="dia"></span>`, unit gap `<span class="u">mm</span>`, `<span class="x">×</span>`, `<span class="rng">–</span>`, tabular figures, and six detail kits (precise, drafting, architect, editorial, graphic, field) chosen by `data-pack`; force one with `data-detail="<kit>"`.
- `js/details.js`: sizes the gap in the line for the editorial kit (number set inside the line).
- `python typeset.py <slides>` lists Ø letters, "x" sizes, glued units, hyphen minus and ranges; `--fix` rewrites them (keeps a .bak; delete it after checking). Dates and codes such as 2026-12-20 or AF-01 are left alone.

## Placing alpha renders (v4.4)
`python place.py render.png <left> <top> <width> [--canvas 1080x1440] [--split 60] [--segments]` prints the `<img>` style and the
`product-box` divs for a transparent render placed at left/top/width on the canvas: one box for the body (rows wider than
`--split` px in the source) and one for a thin cord or stem above it; `--segments` gives one box per vertical run (exploded stacks).
Positions inside `.safe` are offset by 109 px (45 px band + 64 px margin). Display faces such as League Spartan may need a
2-8 px inset to pass the margin check. On saturated full-bleed sets (pop-maximal) `bbox.py` can box the floor edge instead of
the product: measure those boxes by eye on a 100 px grid. Tested on the LUMEN (quiet-rams) and AIRFORM (pop-maximal) carousels.
