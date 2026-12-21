# D19 Blueprint — style pack

Choosing this pack sets every rule below for the whole carousel, deck or web page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: furniture, lighting, tools or devices whose geometry is the story; dimension-led launches; "made to measure" and system products; portfolio or engineering-audience decks.
- **Avoid when**: the product is organic and has no clean silhouette; the user has no real dimensions (never invent them); a warm, emotional or lifestyle story (use D12).
- **Dominant decision**: the drawing is the hero. Line drawing and render share one scale, one axis and one sheet.
- **Accent slide allowed**: D10 Material Study (one macro, in the light variant only).

## Palette (60 / 30 / 10)
Pick ONE variant per project. Dark = cyanotype, light = drafting paper.
| Role | Cyanotype (dark) | Drafting paper (light) |
|---|---|---|
| Ground (60%) | #0E2F55 Prussian | #F1EFE8 vellum |
| Ground variant | #0A2342 deep | #E7E4DF |
| Grid, hatch (not text) | #2A5A8F | #C9D3DC |
| Lines and type (30%) | #F2F6FA | #1B2A3A |
| Secondary text, dimensions | #9DBBD6 (6.7:1) | #4A5A6A (6.2:1) |
| Accent (10%) | product colour, else signal yellow #E3D13F | product colour, else cobalt #1F3FBF |
Safety orange and "annotation red", common in technical graphics, are replaced by signal yellow or cobalt. Never mix both variants in one set.

## Light and grade
- Render on L1 with contrast lowered about 20%; the render is the quiet half of the sheet.
- Dark variant: map the render to a duotone (shadows #0A2342, highlights #F2F6FA) so it sits on the blue; keep the contact shadow soft.
- Light variant: full-colour render, AgX Base, 5600 K, no grain. Lines are never glowing or blurred.

## Set, materials, camera
- No set: the sheet is the set. Seamless ground, optional 24 px minor / 120 px major grid at 6-8% opacity, masked out under text columns.
- Materials it flatters: anodised metal, sheet steel, wood joints, extruded parts, fasteners.
- Camera: orthographic front, top and side (same ortho scale), plus one 3/4 hero at 85 mm, f/8.
- Line drawings come from the model: Blender Freestyle (silhouette, crease 30 deg, border) or Grease Pencil Line Art on an ortho camera, rendered at 2x width; or SVG paths exported from the CAD. Never re-trace by hand.

## Type
- T2 (Neue Haas Grotesk / Helvetica Now + JetBrains Mono), or T3 mono-led. Free fallback: Inter Tight + IBM Plex Mono (Space Mono also works for labels).
- Labels and the title block in mono caps, +8% tracking, 22-26 px; headlines in sentence case. Tabular figures; "mm" only.

## Grid and layout
- 1080 x 1440 master, content in the central 1350; sheet border 1.5 px at 48 px inset, zone ticks 20 px along the border, title block bottom-right about 200 x 80 px (15-20% of the width) (Product / Sheet / Scale / Projection).
- Line weights at 1080 wide: outline 2.5 px; hidden and construction 1 px dashed (6-4); centre lines 1 px dash-dot (14-3-3-3); dimension and extension lines 1 px; leader 1 px; grid 1 px. Three steps only. Render at 2x and scale the stroke with it.
- Dimensions follow visual-system: 3-5 per view, first line 40-48 px off the outline, ticks or 8-10 px arrowheads, units once ("All dimensions in mm"), state first-angle (ISO) or third-angle. One dimension in the accent: the one the story is about.
- Object fill 60-70% on drawing sheets, 25-40% on the quiet slides; max 3 views per slide, same scale, aligned.

## Shot-list emphasis
Ortho trio, one dimensioned hero, one section or exploded sheet (3-5 labels), macro of a joint. Sequence: render hero → front elevation with 3 dimensions → three-view sheet → exploded sheet → render beside its line twin → spec title block → one-line close.

## Motion
Draw-on, 6-9 s: outline strokes draw in 0.8 s per view (dash offset), render cross-fades in at 400 ms, dimensions land last with 60 ms stagger, hold 1.5 s. Alternative: line twin wipes into the render left to right.

## Caption tone
Sheet-like, factual, no adjectives. Example: `Sheet 03/08. Lumen lamp, front elevation. Anodised aluminium. All dimensions in mm. First-angle projection. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/technical-engineering-ANALYSIS.md (69 images); file names refer to the pack folder.
- One drawing per slide carries it; a grid, coordinates or glow with no object fails (vam-rib-chair-plan-elevation-15 vs chrislemke-blueprint-web-hero-26).
- Views aligned by projection: plan directly above or below its elevation, elevations on one baseline (vam-enzo-mari-design-dyeline-24, vam-eames-lounge-adaptation-14).
- 2-4 dimensions per view; more than 6 leaders at phone size is too many (vam-rib-chair-plan-elevation-15 vs vam-eames-lounge-dyeline-spec-13).
- Line weights: outline at least 2x the dimension line, or one single weight throughout; never two near-equal weights, never uniform black CAD edges (hermanmiller-aeron-dimension-b-01).
- Labels clearly smaller than the drawing, never italic, units stated once in one system (commons-vorderansicht-front-view-08, vam-rib-chair-side-elevation-16).
- Orthographic views for spec sheets, perspective only for the hero, never mixed in one view group (commons-wangentisch-cad-drawing-07).
- One ink; a second colour at most one accent mark per slide; no highlighter or handwritten notes. No reference uses signal yellow.
- Title block bottom-right at 15-20% of the width (about 200x80 at 1080), identical on every slide (vam-eames-lounge-adaptation-14, -19).
- Details in a strip of 2-3 enlarged boxes with underlined titles, never over the main view; motion as a dashed ghost position, not arrows (patent-us2090439-anglepoise-mechanism-04).
- Cyanotype ground is mid Prussian blue (#123F7E to #2F6BB8, suggest #1A4A8A), not navy; line off-white #CFE3F2 to #E6F0F8 (commons-bronze-cross-blueprint-09). Token in packs.css still #0E2F55: update after a contrast check.
- Light variant option: blue-violet dyeline ink #4A4FB0 on bluish white #EEF0F6 (vam-enzo-mari-design-dyeline-24).

## Pack quality gate
- [ ] Views share one scale and one axis; none rotated or rescaled.
- [ ] Only three line weights; no glow, gradient strokes or drop shadows on lines.
- [ ] Every dimension supplied by the user; units stated once; projection named.
- [ ] One blue family; no red, orange or amber markup; accent on at most one dimension and one part.
- [ ] Title block on the closing slide and at most one other; grid never behind body text.
- [ ] Line art generated from the model, matches the render's perspective-free silhouette.
- [ ] Reads at 30% zoom: outline and the one accent dimension visible.

## Render prompt
`orthographic front elevation of the product as a crisp white technical line drawing on deep Prussian blue, thin dimension lines, 24 px grid, title block bottom-right, soft duotone render of the same product beside it, flat, 4:5, drawing-board look.`

## Web launch page
- Hero: full-bleed single-line elevation on the ground, product name in mono caps, outline draws on load in 1.2 s; the render cross-fades in at 10% scroll. CTA only after the hero.
- Scroll sequence: 1 hero line → 2 render with 3 dimensions → 3 pinned three-view sheet that scrubs front to top to side → 4 exploded sheet (3-5 labels) → 5 spec table styled as the title block → 6 CMF → 7 closing sheet with ordering.
- Section rhythm: label each "Section 02 // Elevation" in mono; alternate dense sheets with 0-3 word full-bleed render sections; dark variant stays dark throughout.
- Build: inline SVG with `vector-effect: non-scaling-stroke` so lines stay 2 px at 390 wide; sheet index "03/07" fixed in a corner; reduced motion shows the finished drawing.

## References
- K. Hulsey Illustration — https://www.khulsey.com/exploded-illustrations.html (blueprint-style exploded line art, construction lines)
- Vitsœ 606 — https://www.vitsoe.com/gb/606/structures (bay widths 66.7 and 91.2 cm, system drawing supplied)
- Herman Miller Aeron specs — https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ (12 line drawings, dimension lists with ranges)
- V&A Eames dye-line specification drawing — https://collections.vam.ac.uk/item/O550541/drawing-eames-charles/
- Cyanotype (Prussian blue, blueprint history) — https://en.wikipedia.org/wiki/Cyanotype
- Kittl blueprint trend — https://www.kittl.com/blogs/blueprint-graphic-design-trend-stl/ (1-2 px strokes, 45 deg, node dots)
- Teenage Engineering OP-1 — https://teenage.engineering/products/op-1 (all-caps spec lines; study only, its brand colour is orange)
