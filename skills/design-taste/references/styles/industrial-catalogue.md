# D21 Industrial Catalogue — style pack

Choosing this pack sets every rule below for the whole carousel, deck or web page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins. This pack is the explicit exception to "Artistic, not catalog": the catalogue is its main language.

- **Pick when**: product families and modular systems, shelving, tools, accessories, hardware, variant ranges, B2B or specifier audiences, spec-sheet decks.
- **Avoid when**: one sculptural hero object, an emotional launch, a single product with no variants (use D1 or D2).
- **Dominant decision**: the system. Many parts, one grid, one code.
- **Accent slide allowed**: D10 Material Study; D11 colour pages only for finishes.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #F2F2EF | catalogue paper |
| Table band, card ground | #E4E4E0 | warm grey |
| Cards, image tiles | #FFFFFF | white |
| Ink, rules (30%) | #1A1A1A | ink |
| Secondary text | #555553 | grey (6.6:1 on paper) |
| Accent (10%) | one of: signal yellow #F0D21E, cobalt #1F3FBF, or the product colour | category tab, one highlight |
Safety orange, the usual industrial accent, is replaced by signal yellow (hue about 52 deg, kept away from amber). The accent only fills tabs and one highlight cell, with ink text on top; never text in yellow on paper.

## Light and grade
- L1 flat and identical on every shot: big soft key at 10-11 o'clock, white card fill, shadow kept short and soft. Consistency is the style: same light, camera, scale and shadow for every variant.
- Grade: AgX Base, neutral 5600 K, white point matched to the ground #F2F2EF, no grain.

## Set, materials, camera
- Seamless catalogue-paper sweep or cut-outs on white tiles; no props. One in-situ slide allowed.
- Materials it flatters: powder-coated steel, anodised aluminium, extrusions, plywood edges, fasteners, moulded ABS, rubber feet.
- Camera: ortho elevations (front and side, same scale), one 3/4 view at 85 mm, f/11, identical on every variant; macro of the connector or joint (the interface shot).

## Type
- T2 grotesk (Neue Haas Grotesk / Helvetica Now, or an Akzidenz-style) + a tabular mono for codes. Free fallback: Inter Tight + IBM Plex Mono (Barlow if a DIN-like feel is wanted).
- Codes, dimensions and table values in mono, tabular figures, 22-26 px (social) or 16-20 px (deck); names 26-30 px regular; units lighter. Sentence case; caps only for column headers.

## Grid and layout
- Social: 6 columns, 64 px margins, 24 gutters; a card is a 2-column span (301 px wide), image tile 1:1, code above, name below, W x H x D line last. Max 6 cards per slide (2 x 3); one index slide may carry 9 as a contact sheet.
- Deck: 12 columns; spec table 8 columns wide, 4 columns of data at most, row height 56 px (social) or 48 px (deck), 1 px ink rules, one #E4E4E0 band for the highlighted row, numbers right-aligned, ranges as "870-978 mm", units in the header.
- Family row: 3-5 variants on one baseline, same scale, dimension row under each; a unit grid overlay (e.g. 1 unit = 57 mm) stated once, everything else a multiple.
- Part codes `FAM-WWW-NN` (family, width in mm, variant); show the code key once. Codes are supplied by the user; if generated, mark them "placeholder" in the delivery note.
- Object fill 45-65% inside a photo card, 35-50% inside a line card; hero or interface slides 60-70%. Keep at least 3 of 10 slides at 0-3 words (one full-bleed product, one macro, one close).
- Line weights at 1080 wide: table rules 1 px, outline on drawings 2.5 px, dimensions 1 px.

## Shot-list emphasis
Lineup on one baseline, ortho elevations, variant grid, interface macro, 2-3 compositions built from the same parts, one in-situ. Sequence: family hero → how it works as a system (unit grid) → components grid → variant lineup → spec table → interface macro → three compositions → finishes → close.

## Motion
Grid build, 5-8 s: cards appear in reading order at 60 ms stagger, one card scales to the hero; or parts translate along one axis 400 ms and snap into a composition (160 ms ease-out), then swap a module.

## Caption tone
Terse, counts and codes, no adjectives. Example: `System S1. 36 modules, 4 depths, 43 finishes. Steel, powder-coated. All dimensions in mm. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/technical-engineering-ANALYSIS.md (69 images); file names refer to the pack folder.
- Every card shares view angle, scale logic, background, light and one groundline; one odd tile breaks the grid (hermanmiller-aeron-dimension-grid-12 vs item24-profile-technology-grid-18).
- Card anatomy: drawing or product, then bold name, then 3-6 spec lines in ranges ("870-978 mm") or named spans ("Wide bay"); the name is never the biggest element (vitsoe-606-bay-widths-drawing-05).
- 4-8 cards per slide (8 only for line cards with short specs), two text levels per card.
- Fill per card: line cards 35-50%, photo cards 45-65%; line cards and photo cards never mixed in one grid (hermanmiller-aeron-dimension-a-01 vs -option-03).
- Family lineup on one groundline, never scattered in depth or on a diagonal; a scale figure or common object on the groundline is optional (commons-plastpot-scale-comparison-06).
- One finish across the family; colour only codes variants (sonos-family-lineup-05, usm-configurator-09).
- Many parts: numbered balloons keyed to a table; one drawing with a size row beats one drawing per size (vam-utility-furniture-specification-14, vam-trade-catalogue-16).
- Modular system: one assembled configuration in thin single-weight iso line (vitsoe-606-desk-wall-drawing-01).
- Card grids use white space, not 1 px rules; rules only in spec tables. In-situ photo on the closing slide only; no context scenes in the grid (vitsoe-606-in-situ-living-02).

## Pack quality gate
- [ ] Same camera, light, scale and shadow on every variant; shared baseline.
- [ ] Codes and values in tabular mono; no invented dimensions or SKUs.
- [ ] 6 cards or fewer per slide (one 9-card index at most); table readable at 30% zoom.
- [ ] Accent on tabs and one highlight only; no orange or amber.
- [ ] At least 3 of 10 slides at 0-3 words; not the same grid three slides in a row.
- [ ] One unit or module rule stated once and obeyed on every drawing.

## Render prompt
`modular product family on a flat catalogue-paper sweep, identical 3/4 angle for every variant, soft short shadows, even light, 85 mm, f/11, 4:5, orderly and utilitarian, no props.`

## Web launch page
- Hero: the family lineup on one baseline with one system claim in numbers ("36 modules, 4 depths, 43 finishes"); a fixed left index with section codes A, B, C.
- Scroll sequence: 1 lineup → 2 system and unit grid (grid draws in) → 3 component browser (filterable cards with codes, click opens a spec drawer) → 4 three presets, each generating a parts list → 5 spec table with sticky header → 6 downloads strip (drawings, 3D, PDF) → 7 finishes → 8 where to buy.
- Section rhythm: dense table sections alternate with 0-3 word full-bleed product sections; tables are real HTML tables, images lazy-loaded.
- Mobile: cards 2 per row, table scrolls horizontally with the first column pinned.

## References
- USM architects and designers — https://www.usm.com/en/architects-and-designers/homepage (2D DWG library, configurator, 2D and 3D downloads)
- Vitsœ 606 — https://www.vitsoe.com/gb/606/structures (E-Track, X-Post, H-Post; bay widths centre to centre)
- Montana system — https://www.montanafurniture.com/en/montana-system and https://www.montanafurniture.com/en/montana/guidelines-12mm-modules (36 modules, 4 depths, 43 finishes; 5.7 cm pilot-hole grid; codes SS10, SS60)
- Bosch Rexroth profile kit — https://www.boschrexroth.com/en/de/c/aluminium-profile-kit/ (catalogue with material numbers and dimensional drawings)
- item24 — https://www.item24.com/en-de/ (4,500 components, parts list generated from the design)
- Wera tool types — https://www.wera.de/en-au/tools/tool-types (family name + item number; SA/SB/SC drive codes; foam-insert numbers mirror the sets)
- Festool Systainer — https://www.festool.com/ (size-coded system S, M, L, XXL)
- McMaster-Carr — https://www.mcmaster.com/ (category lists, CAD links)
- Herman Miller Aeron specs — https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ (12 variants, size A/B/C, line drawings, dimension ranges)
