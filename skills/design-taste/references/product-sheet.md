# Product sheet, dimension image and product in space

Field study 2026-12-20 (data sheets of Santa & Cole, Louis Poulsen, Flos; small studios KASCHKASCH, BIG-GAME, Muller Van Severen, Lambert & Fils, FRAMA, Analogue). Evidence and images: vault `40 Analyses/Product presentation field study.md`; rule notes `Product sheet anatomy`, `Product in space`.

## 1. Product sheet (deck spec slide, PDF data sheet, launch-page section)
Calm and exact; the slides around it carry the mood. Never mix the sheet mood and the marketing mood on one slide.

Blocks, top to bottom, all on one column width:
1. Header: name (bold, medium) / designer + year / category left; brand mark right; one hairline rule. Repeat on every page.
2. Image band: cut-out hero on the pack ground (35-45 % width) + 1-2 finish CROPS (real material, italic caption) + variants as line drawings at ONE scale, letter-labelled.
3. Claim: 1-2 short paragraphs (what it is, where it comes from); one designer quote allowed.
4. Key-value blocks: muted small label, ink value, hairline or dashed rule between blocks; zebra rows only for long code tables; tabular figures; units once per block.
5. Dimensions: elevation drawing(s) with Ø/H/W in mm (+ inches for US) OR the dimension image (section 2).
6. Codes/finishes table beside the drawing; downloads last.

Header variants: ruled label stacks (tiny caps label on a thin rule, value under it, right column beside the name); mono meta row `NAME · CLIENT · TYPE · YEAR`; name and meta/price on the same baseline left/right.
Lighting: light source, lm/W, CRI, CCT, dimming, IP, class, cable length; photometric diagrams on their own page. Only values the user supplies or that are measured on the model; never invent.

## 2. Dimension image (the spec hero)
- Orthographic elevation from the alpha set (camera level, `front_ortho` in render-queue), on the pack ground, cropped with `templates/dimbox.py --thin 0` so the image edges are the measured extremes.
- 2-3 arrows drawn ON the image: height left of the silhouette (number rotated, reading bottom-to-top), width or ⌀ under the lowest point, 40 px off the object (76 px in the drafting kit). Line weight, ends and number style come from the pack's detail kit (references/details.md).
- Numbers only on the image ("452", drawn ⌀ + "661"); units once in the spec stack ("Dimensions in mm, from the 3D model"). Numbers come from the model, never from pixels; check pixels per mm agree on both axes.
- Template: `templates/deck/04-dimensions.html`. Tested: `test-lumen/export/lumen-dims-01.png` (precise kit), `test-airform-pop/export/airform-pop-dims-01.png` (graphic kit).

## 3. Presentation building blocks
- Zoom-in triplet: whole object → object cut by the frame edge → macro where two materials meet. Same light and ground on all three.
- Context ladder (one location): object → pair/group → room → room in use with people. Never three unrelated interiors.
- Sheet last: the spec slide closes the deck before the closing hero.
- Pair overlap: two colourways overlapping and tilted, for electronics and dark packs.
- Cluster lineup (asymmetric heights, overlaps, one colour per object) only in colour-led packs (D11, D13, D14); otherwise the equal-spacing lineup.
- Irregular image boxes are allowed when every caption sits on one shared baseline.

## 4. Product in space
1. One location for the whole set; the product is the lightest or most saturated element; the room may be darker and warmer.
2. Light and architecture may lead (window, skylight, blinds, a gobo patch on a coloured wall); crop the product at the bottom edge rather than shrinking it.
3. Room shot scale: 15-30 % of frame width for furniture and pendants; 40-60 % for the pair/group step.
4. Thin, line-like products need pale, empty walls.
5. People only in the last step, doing the real task, faces away or cropped, product sharp.
6. Max 3 props from the product's world, none brighter or more saturated than the product; one wall colour from the pack; never orange, terracotta or coral.
