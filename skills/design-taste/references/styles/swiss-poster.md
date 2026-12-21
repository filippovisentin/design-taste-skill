# D14 Swiss Poster — style pack

Choosing this pack sets every rule below for the whole carousel, deck or launch page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: one iconic product with a strong silhouette (lamp, chair, speaker, kettle, tool), launches that need a poster-like cover, B2B or trade decks that must look confident and clear.
- **Avoid when**: the story is about context or atmosphere (use D12 or D2), or the product has no readable silhouette (soft textiles, flat panels).
- **Dominant decision**: one oversized product cutout + one very large name on a strict grid. Nothing else competes.
- **Accent use**: used as a whole pack; a single D14 poster slide may open a D1 Quiet Rams deck.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%), pick one per carousel | #EEEAE0 / #141414 / #1D3FAF | poster paper / black / ultramarine |
| Type (30%) | #141414 on paper; #FFFDF7 on black or ultramarine | ink / paper |
| Spot (10%), optional, one | #F2C400 or #2F5D46 | signal yellow / deep green |
| Product | its own colour | the main colour event |

Swiss red is excluded (house rule: red family and orange never used; D11 precedent): use signal yellow or deep green as the one spot. Spot colour never carries body text on paper (yellow 1.6:1); on black it may carry large type.

## Light and grade
- Product rendered as a clean cutout: soft key 100 cm at 10 o'clock, fill -1.5 stops, no environment reflections of a room (use a plain white/grey HDRI).
- Shadow: one simplified hard cast shadow (object-poster style) OR none; never a soft studio sweep.
- Grade: AgX Base Contrast, black point 3%, 5500 K, neutral; no grain, no fake lithograph texture.

## Set, materials, camera
- No set. Flat ground generated in HTML, product placed as a trimmed PNG (`templates/trim.py`).
- Materials it flatters: anodised and painted metal, glossy plastic, glass, solid wood with clear grain.
- Camera: 85-135 mm for strict frontal or profile; true top-down at 50 mm (Olivetti 1961 view); f/11, everything sharp.

## Type
- Neue Haas Grotesk Display or Akzidenz-Grotesk (Zürich line); Univers for a softer Basel line. One family only, 2 weights max (Bold + Regular). Free fallback: Inter Tight (Bold, Regular).
- Name set at 20-35% of canvas height in type mode (35-60% when cropped by an edge), or 5-8% in object mode; flush left, tight leading (0.85-0.9), tracking -2 to -4%.
- Spec line in the same family at 22-26 px (social) / 18-20 pt (deck), flush left on the grid.

## Grid and layout
- 8-column × 12-row modular grid; 1080 width, 64 px margins; content inside the central 1350 of the 1440 master.
- Object 45-65% of canvas, larger than life, may be cropped by one sheet edge (never by two).
- Name may run along the top or bottom band or vertically along one edge; it may sit BEHIND the product (product in front), never on top of it.
- Asymmetric balance: product and name on opposite grid zones. Every element snaps to a grid line.
- Carousel = poster wall: identical grid on every slide; only object view and ground change.

## Shot-list emphasis
Lead with the silhouette. Sequence: poster hero (name + object) → top-down view on the same grid → profile with 3 grid-aligned dimensions → detail crop as a second poster (one word) → colourway posters, one per slide → spec sheet slide (type only) → close: name + year + designer.

## Motion
Grid snap, 5-7 s: type blocks slide in along grid lines (linear-out ease, 250-350 ms each), product appears with a hard cut or a 1-cell slide; final 2 s static so it reads as a poster.

## Caption tone
Dry, exact, one fact per line. Example: `Arco 2. Desk lamp. Aluminium, anodised. 42 cm. Design: [name], 2026.`

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/graphic-colour-ANALYSIS.md (file names refer to that folder).
- Two modes: object mode (object 60-75%, name small, 5-8% of height) or type mode (name 35-60%, object cropped or absent). Medium-size names are the weak ones (savon-steinfels-01, olivetti-01; rothko-01, formfarbe-01; geneve-53e-01).
- Nothing competes for second place; decoration under the product weakens it, leave it empty or use a spec drawing (olivetti-01).
- Colour rationed: two inks + black, or one ground + tiny accents; more than four hues reads as illustration (gysin-vanetti-02, musicaviva-01).
- Rotated type (e.g. 45 deg) only when it follows a plane edge at the same angle (schweizer-mobel-01).
- A real photo or hyper-real render beats an illustration, a model photo or a pun (olivetti-01, savon-01 vs lahco-01).
- A deliberate repeat of the product into a texture is a valid slide; many tiny products are not (area-furniture-posters-01 vs teo-jakob-01).
- Object mode may sit on one soft airbrushed ground (savon-steinfels-01); no gradients, airbrush or halftone anywhere else.
- Alignment, not a visible grid: no strong image shows the 8x12 grid; they show flush-left bands.
- A series changes only the ink pair or the view, same grid (gysin-vanetti-02 vs -03).

## Pack quality gate
- [ ] One object, one name, one grid; nothing else larger than the spec line.
- [ ] All elements snap to the grid; product cropped by at most one edge.
- [ ] Name never over the product face (check.py text-over-product passes).
- [ ] Max 3 colours per slide plus product; no red, orange, coral, terracotta.
- [ ] Spec text ≥ 4.5:1; display name ≥ 3:1.

## Render prompt
`product isolated as a clean cutout, strict frontal view, neutral white studio light, soft key from upper left, crisp single cast shadow, no background set, 100 mm, f/11, 3:4, object poster style, Swiss Sachplakat, transparent background.`

## Web launch page
- **Hero**: one flat ground, product cutout at 60-70% viewport height on the right grid zone, name in display type at 18-22 vw on the left, flush left; one spec line under it.
- **Scroll sequence**: grid stays visible-in-spirit (consistent column snaps); each section is one "poster" at 100 vh with scroll snap; product rotates from front to profile to top-down between posters; type slides along grid lines.
- **Section rhythm**: hero poster → "one word" detail posters (2-3) → technical sheet (dimensions on the grid, type only) → colourway wall (posters tiled 3-up, Balmer Hählen mosaic logic) → order/contact poster.
- No decorative motion; prefers-reduced-motion = static posters.

## References
- The Swiss Grid (Poster House) — https://swissgrid.posterhouse.org/ (Zürich vs Basel grid, Akzidenz/Univers, Olivetti and Wagenfeld object posters)
- Swiss National Library, The object poster 1920-1950 — https://www.nb.admin.ch/en/the-object-poster-1920-1950 (single oversized realistic subject, brand-only slogan)
- Galerie 123, Swiss poster history — https://www.galerie123.com/en/poster-history/swiss-poster-history (Stoecklin, Leupin, Birkhäuser, Brun)
- AIGA Eye on Design, Swiss poster craft — https://eyeondesign.aiga.org/a-snapshot-of-switzerlands-rich-poster-craft-history/ (Stoecklin Binaca: object on black)
- Cooper Hewitt, Stoecklin 1928 — https://www.cooperhewitt.org/2013/10/20/a-rare-modernist-poster/ (single element, type on the object edge)
- AIGA Eye on Design, Balmer Hählen — https://eyeondesign.aiga.org/the-micro-and-the-macro-of-balmer-hahlens-award-winning-texture-heavy-prints/ (type builds the grid, tiling posters)
- Studio Feixen — https://studiofeixen.ch/ (contemporary Swiss, own fonts, furniture project)
- Red Dot, Furniture Posters for area ag — https://red-dot.org/project/furniture-posters-18702 (one-word double meaning)
