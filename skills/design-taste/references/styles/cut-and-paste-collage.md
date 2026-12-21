# D15 Cut-and-Paste Collage — style pack

Choosing this pack sets every rule below for the whole carousel, deck or launch page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: process and making-of stories, design-audience launches, stationery-like homeware, small-batch lighting and furniture, any set where clean CGI needs a handmade feel.
- **Avoid when**: luxury or premium-tech positioning, spec-heavy B2B decks, products whose finish must be read precisely (the texture layer competes).
- **Dominant decision**: the product is a clean cut-out photo taped onto scanned paper; all mess lives around it, never on it.
- **Accent use**: used as a whole pack; one collage "process" slide may sit inside D10 Material Study.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%), pick one | #E9E4D8 / #FFFDF7 / #BDBAB3 | newsprint / white stock / grey board |
| Secondary images and type (30%) | #141414 | photocopy black (halftone, grain) |
| Stickers and tape (10%), one fluoro at most | #FF5FA8 / #D9F24A / #2B4BFF | fluoro pink / fluoro lime / electric blue |
| Tape | #ECE3C6 at 70-80% opacity | masking tape |
| Product | its own colour | the only full-colour photo |

Kraft brown and fluoro orange (the usual collage stock) are replaced by grey board and fluoro pink/lime (house rule: no orange, coral, terracotta or red-orange). Ink text on all grounds and on pink/lime stickers; paper text only on electric blue.

## Light and grade
- Product render: soft key 120 cm at 10 o'clock, gentle fill, neutral 5500 K, rendered on transparent; it must look like a good photo, not a texture.
- Collage layer: real flatbed scans (paper fibre, tape edge, sticker sheet) at 600 dpi; a single soft drop shadow under cut-outs (2-4 px offset, 15-25% opacity) to show paper thickness.
- Grade: product AgX Base Contrast, untouched by grain; secondary images B/W with halftone (45°, 30-45 lpi look) or photocopy grain.

## Set, materials, camera
- No physical set: the "set" is the paper stack. Layers: ground scan → secondary B/W images (sketches, process photos, drawings) → product cut-out with 6 px paper border, rotated ≤ 4° → 1-2 tape strips on the border only → stickers.
- Materials it flatters: paper, cardboard, ceramics, painted wood, textiles, matte plastic.
- Camera: 50-85 mm, f/8; frontal or three-quarter; same angle for every product cut-out in a set.

## Type
- Information layer: ABC Monument Grotesk or Neue Haas Unica. Found layer (headlines only): ITC American Typewriter or cut letters from a condensed serif. Free fallback: Archivo + Courier Prime + Instrument Serif.
- Max 3 faces per slide; one headline may mix them ("ransom note"), body never.
- Data lives on stickers: round dot for a number, label strip for a material, price-tag shape for dimensions.

## Grid and layout
- 6-column grid at 1080 width, 72 px margins; content inside the central 1350 of the 1440 master. The grid is never visible but every cut-out edge and sticker aligns to it.
- Hero: product cut-out 40-55% of canvas; editorial and process slides 30-45%.
- Max 7 elements per slide (ground excluded); one clear entry point (the product).
- Tape and stickers may overlap the cut-out border, never the product's face.

## Shot-list emphasis
Lead with the taped hero. Sequence: taped hero + name stickers → sketch and process scans around a small product cut-out → exploded parts as separate cut-outs laid like specimens → material swatches (real scans) with sticker labels → product in use as a B/W photo with the product kept in colour → quiet slide (one cut-out on plain stock) → close with a stamped name and year.

## Motion
Stop-motion, 6-8 s at 8-12 fps: layers drop in one by one (paper, images, product, tape, stickers), each with a 1-2° jitter; final hold 2 s. No smooth tweening.

## Caption tone
Warm, first-hand, process-aware; facts still exact. Example: `Paper Lamp P2, from sketch to shade. Washi paper, oak base. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/graphic-colour-ANALYSIS.md (file names refer to that folder).
- Confidence medium: no published image shows this exact recipe; test it on the first render before trusting it.
- One handmade rule repeated: one tape weight, one stamp perforation, one grain (seletti-02, hutchinson-01 vs hutchinson-03).
- Real, slightly irregular cut edges; vector-smooth tears and airbrush gradients read as fake (hollings-chairs-01 vs garella-04). The cut edge matters more than paper grain.
- Two or three inks on a pale or black field; one fluoro at most (hutchinson-01 vs boyo-01).
- Grain belongs to secondary images and type; it never touches the hero product (cobe-01, maitland-03).
- A visible order under the mess (3x3 stamps, tile floor, number rail) makes it look designed (hutchinson-01, lazenby-01).
- One sticker or seal per image, under 8% of the area (boyo-03).
- Overlaps stay at the border; never over the product (boyo-01).
- Key content at least 30% darker than the ground; washed scans fail (garella-01).
- A product made of paper or tape is a valid shot: black tape outline instead of a collage layer (seletti-02).
- Handwriting for a spec line only; mixed faces in one headline at most; max about 7 elements (lazenby-01, maitland-01).

## Pack quality gate
- [ ] Product face clean: no tape, sticker, grain or halftone over it (check.py text-over-product passes).
- [ ] Textures are real scans, not filters; one ground stock per carousel.
- [ ] ≤ 7 elements and ≤ 3 typefaces per slide; one clear entry point.
- [ ] No orange, coral, terracotta, red-orange or kraft-brown ground.
- [ ] One quiet slide per carousel.

## Render prompt
`product on transparent background, neutral soft studio light from upper left, true colours, crisp edges for cut-out, three-quarter view, 70 mm, f/8, 3:4, clean product photo for a paper collage layout, no shadow on ground.`

## Web launch page
- **Hero**: scanned paper ground full-bleed; product cut-out at 50% viewport height, slightly rotated, two tape strips; name in mixed headline type; one fluoro sticker with the launch date.
- **Scroll sequence**: elements stick to the page and peel in on scroll (translate + 1-2° rotate, 8-12 fps stepped easing); process scans slide under the product like a stack of papers.
- **Section rhythm**: taped hero → "from sketch" strip (horizontal scroll of process scans) → specimen board of parts with sticker labels → material swatches → specs on a clean typed sheet → stamp-style order block.
- prefers-reduced-motion: layers appear in place, no peel.

## References
- Adobe Express, Unfinished Article — https://www.adobe.com/express/learn/blog/microtrend-unfinished-article (torn paper, tape, layered type with hierarchy)
- Pentagram (Marina Willer) × Pith, Sketching with Stickers — https://pentagram.com/work/sketching-with-stickers (sticker patterns as a system)
- Jacob Hutchinson — https://www.itsnicethat.com/articles/jacob-hutchinson-graphic-design-discover-040925 (stamps, stickers, scans on a Swiss grid)
- Alexis Mark, Cobe identity — https://www.itsnicethat.com/articles/alexis-mark-cobe-branding-graphic-design-project-130426 (systematic collage, one blue)
- BOYO Studio — https://www.itsnicethat.com/articles/boyo-studio (scalpel, photocopy, masking tape)
- Mat Maitland — https://www.itsnicethat.com/articles/mat-maitland-collages-for-magazines-publication-project-041124 (3D renders inside collage)
- Louis Garella — https://www.itsnicethat.com/articles/louis-garella-graphic-design-discover-070126 (low-ink scans with 3D renders)
- Seletti Cut-Paste by Annebet Philips — https://www.azuremagazine.com/article/selettis-cut-paste-collection-elevates-basic-materials-to-star-status/ (homeware made as cut-and-paste)
