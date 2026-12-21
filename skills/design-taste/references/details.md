# Details: symbols, numbers, dimension marks

Small marks are read at the end, but they show care. A Ø typed from the keyboard, "180x180", "661mm" or a fat
arrowhead makes a good render look like a draft. This file sets the rules; `templates/css/details.css` draws them;
`templates/typeset.py` finds and fixes the text. Specimen: `test-lumen/export/detail-kits-01.png`.

## 1. Why the signs are drawn, not typed
Checked with fontTools across every face we ship (2026-12-20): **no font has U+2300 ⌀ (diameter sign) or U+202F
(narrow no-break space)**, and most lack the thin space and →. A missing glyph falls back to a system font with
another weight and size. So:
- the diameter sign is an SVG mask (`<span class="dia"></span>`) in three weights that follow the type weight;
- the space between number and unit is a margin (`<span class="u">mm</span>`), not a character;
- Ø (U+00D8) is a Danish letter, not a diameter sign: never use it in final slides.
If a house font gains these glyphs (see house_fonts.py, open item), the typed characters can come back.

## 2. Typesetting rules (all packs)
| Thing | Write | Never | Markup |
|---|---|---|---|
| Diameter | ⌀ 661 (drawn sign, small gap) | Ø661, ø 661, "D 661" | `<span class="dia"></span>661` |
| Number and unit | 661 mm (narrow gap) | 661mm, 661 MM | `661<span class="u">mm</span>` |
| Size | 356 × 150 × 503 mm (W × D × H) | 356x150x503 | `356<span class="x">×</span>150…` |
| Range | 2700–3000 K | 2700-3000 K | `2700<span class="rng">–</span>3000` |
| Negative | −5 °C (minus U+2212) | -5 °C | typed − |
| Inches, feet | 5″, 3′ | 5", 3' | typed ″ ′ |
- Units: SI, lowercase where SI says so (mm, kg, lm, W, K); one unit per table ("Dimensions in mm") instead of a unit on every value of a drawing.
- **No units on the image itself.** Numbers on dimension lines are bare; the unit sits once in the spec stack or a footnote.
- Figures: tabular and lining in tables, spec stacks and dimension numbers (`.num`, automatic in `.dim` and `.stack dd`).
- Caps labels: tracked +6–10% (0.08 em default); never track lowercase.
- Order of a size: W × D × H, say so in the label once ("Size W × D × H").
- Rotated numbers (height) read bottom to top, parallel to the line (ISO 129 reading direction).
- A number never crosses the product, a line never crosses a number.

## 3. Dimension marks (ISO 129 based)
- Terminations: closed filled arrowhead with about a 15° half angle (DIN-style; ISO allows 15–90°, open or closed), a 45° oblique stroke, or an origin dot. One kind per slide.
- Proportions used here: arrow length about 10× the line weight, dot about 5× the line weight, oblique tick about 16 px at 1 px line.
- Lines are lighter than the type they label; extension lines leave a gap from the object and overshoot the dimension line slightly.
- Measure on the model, draw on an orthographic elevation (shot-list.md, lesson "Dimension images"), crop with `dimbox.py`; the line ends are the measured extremes.

## 4. Detail kits (one per project, set by the pack)
Each pack picks a kit in `details.css`; force another with `data-detail="<kit>"` on the slide.

| Kit | Packs | Ends and line | Numbers | Spec rules |
|---|---|---|---|---|
| precise | quiet-rams, soft-tech, translucent-lab, material-study, industrial-catalogue | closed arrows 15×8 px, 1.5 px | sans, units in ink-2 | 1 px solid |
| drafting | blueprint, cutaway-technical, retro-futurist-chrome | arrows 13×7, 1 px, extension stubs 30 + 8 px overshoot | mono, ABOVE the line | dotted |
| architect | gallery-plinth, brutal-concrete, domestic-daylight, archive-catalogue | 45° ticks 16 px, stubs 24 + 12 | sans 300 | 1 px solid |
| editorial | surreal-still-life, shadow-theatre, midnight-editorial, flash-editorial, luxury-campaign | thin end bars, 1 px | display face set IN a gap of the line (italic in luxury, midnight) | none |
| graphic | pop-maximal, colour-block, swiss-poster, kinetic-sport | dots 15 px, 3 px line | bold display, bold sign | 3 px solid |
| field | outdoor-rugged, neon-night, cut-and-paste-collage | bars 18 px, 2 px | mono 500 | dashed |

Use: link `css/details.css` (every template does) and `css/dims.css` for dimension figures; the editorial kit needs
`js/details.js` (measures the gap for the number). Markup in `templates/deck/04-dimensions.html`.

## 5. Gate (add to step 8)
1. `python templates/typeset.py <slides>` reports nothing (or each remaining item is a deliberate choice).
2. No Ø letter, no "x" for times, no hyphen for minus or range, no number glued to its unit.
3. One kit across the whole set; arrowheads and ticks come from the kit, never drawn ad hoc in an image editor.
4. Dimension numbers are bare, tabular, never over the product; the unit appears once.
5. Zoom to 200% on one dimension end and one ⌀: clean edge, sign weight matches the number weight.
