# D18 Archive Catalogue — style pack

Choosing this pack sets every rule below for the whole carousel, deck or web page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: furniture, lamps, ceramics, glass, iconic or retro electronics; editions, prototypes and design-led portfolios; "the object as a collectable" stories; series of related objects.
- **Avoid when**: a product system of many parts for specifiers (use D21 Industrial Catalogue); geometry and drawings are the story (D19 Blueprint); emotional in-use stories (D12); the user cannot give real dimensions and materials (never invent them).
- **Dominant decision**: the record. Every object gets a number, a label and its real data.
- **Accent slide allowed**: D10 Material Study (one macro, same card background).

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #DCD9D3 | museum grey card |
| Ground variant | #ECE9E2 | archival board (label slides) |
| Label card (30%) | #FAF9F6 | label white |
| Ink | #1C1C1C | record text |
| Secondary text | #4E4B47 | pencil grey (>= 4.5:1 on all three grounds) |
| Rules | #A7A39C | hairlines only, never text |
| Accent (10%) | #2F4A8A | archive-stamp blue: number stamp or one rule |

## Light and grade
- Record light (L1 flattened): large top softbox plus two side softboxes at 9 and 3 o'clock, 1:2 ratio; soft short contact shadow straight down; no rim, no gobo.
- Colour-accurate: 5000 K, neutral grey card checked to RGB-equal; no creative cast.
- Grade: AgX Base Contrast, black point 2%, global saturation 0, no grain, no vignette.

## Set, materials, camera
- Seamless grey card or a museum plinth in the same grey; optional scale bar (10 cm, black and white) and a small grey/colour checker on one documentation slide only.
- Materials it flatters: wood, ceramic, glass, metal, aged plastic, textiles: anything with honest surface detail.
- Camera: 120-150 mm, f/11; standard views: front elevation (lens at mid-height), side, top, 3/4 at 30°, detail, maker's mark. Same camera height and distance across a series so scale stays true.

## Type
- Grotesk + typewriter-like mono: Suisse Int'l + Suisse Int'l Mono, or Neue Haas Unica + GT America Mono; optional text serif (Tiempos Text) for the one essay slide. Free fallback: IBM Plex Sans + IBM Plex Mono + IBM Plex Serif.
- Sizes small and even (label text 24-28 px, numbers 64-120 px mono); tabular figures; no display headlines.

## Grid and layout
- Record slide: object 45-60% in the upper zone; label card below or right with fields in this order: No. · Title · Designer / maker · Date · Materials and techniques · Dimensions H × W × D cm (in) · Edition or status · Inventory code.
- Collection grid: equal cells (2×2, 3×3 or 4×3), every object at the same scale factor, numbers in the cell corner.
- Numbering runs across the whole set (No. 001-012) and matches the inventory code (e.g. `PD-LMP-001`). Thin hairline rules separate fields.

## Shot-list emphasis
Lead with the record and the series. Sequence: cover record (front elevation + label) → collection grid at true scale → side and top views → detail of material → maker's mark or signature detail → parts laid out as specimens, each numbered → essay slide (one paragraph, serif) → documentation slide with scale bar → close (index of numbers).

## Motion
Index flip, 6-8 s: specimens hard-cut in the same cell every 0.4 s while the mono number counts up; or a stepped turntable in 45° steps (8 stills), no easing, label fixed.

## Caption tone
Factual, catalogue-precise, no adjectives. Example: `No. 004 · Table lamp "Lumen" · [name], 2026 · Opal glass, anodised aluminium · H 42 × Ø 24 cm (16½ × 9½ in) · Prototype 2 of 3.`

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/editorial-fashion-ANALYSIS.md (thin: stopped early by a network cut-off); file numbers refer to the pack folder.
- Unverified: label card, scale bar and numbered grid are not yet checked against real catalogue pages (only 3 booklet spreads collected). Treat them as hypotheses.
- Caption order under the object: name, designer, number (03).
- Alternative layout: a small credits list in a column beside the specimen (02).
- Specimens on a quiet pale card with generous margin (02, 03).
- Frames and hairlines in the archive blue, never red (02, 03 use red; replaced).
- Headings small, 2-3x body, plain sans; no display type (01, 02).
- No hands, no humour: specimen only.

## Pack quality gate
- [ ] Every product slide has a number and a label with real data (no invented dimensions or provenance).
- [ ] Same background, light and camera height across the set; grid objects at true relative scale.
- [ ] Neutral grade: grey card reads neutral; no colour cast.
- [ ] Label text >= 24 px and >= 4.5:1; hairlines never carry information alone.
- [ ] No real museum's or auction house's name, logo or record format passed off as ours.

## Render prompt
`design object on a seamless neutral grey card, even museum record lighting from a large top softbox and two side softboxes, soft short contact shadow, colour-accurate neutral grade, front elevation at mid-height, 135 mm, f/11, 4:5, archival documentation photograph.`

## Web launch page
- Hero: one record (object front elevation + label card) on grey, with "No. 001" large in mono; small index link top-right.
- Scroll sequence: hero record → collection grid (click a cell opens its record) → views strip (front, side, top, detail) → materials and making as numbered notes → essay → full data table (downloadable spec PDF) → enquiry.
- Section rhythm: calm, equal spacing; records slide up 8 px with a 200 ms fade; the index number stays sticky in the corner.

## References
- V&A object record, Philips table lamp — https://collections.vam.ac.uk/item/O374158 (field order, accession number)
- Phillips Design, lot 191 — https://phillips.com/detail/jean-prouve/UK050113/191 (lot number, cm + inch, essay)
- Sotheby's Important Design, lot 364 — https://sothebys.com/en/buy/auction/2022/important-design-2/poppy-table-lamp (provenance, literature)
- Vitra Design Museum collection — https://www.design-museum.de/en/collection.html (inventory codes)
- Design Museum Gent collection — https://www.designmuseumgent.be/en/collection (collection cards)
- The Henry Ford, "Tabla" lamp — https://www.thehenryford.org/collections/explore/artifact/563129?AssetId=THF804300 (multi-view record)
- Hermès home, Milan 2025 — https://www.wallpaper.com/design-interiors/hermes-home-milan-design-week-2025 (one object per box)
