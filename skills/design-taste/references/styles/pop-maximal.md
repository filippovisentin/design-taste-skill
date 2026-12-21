# D13 Pop Maximal — style pack

Choosing this pack sets every rule below for the whole carousel, deck or launch page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: playful homeware, lighting and furniture with bold colourways, youth or gift launches, consumer electronics with a colour story; covers that must stop the scroll.
- **Avoid when**: premium-restraint brands, technical or B2B decks, products whose finish is subtle (oak, linen, brushed steel): the set will out-shout them (use D1, D10 or D14).
- **Dominant decision**: a deliberate colour clash plus ONE graphic pattern; the product is the loudest element (strongest saturation or contrast); the set is one or two flats and one pattern at most.
- **Accent use**: used as a whole pack; not an accent slide for other packs.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%), pick one | #F5B8CF / #9FDCC8 / #C9B6EC | bubblegum / mint / lilac |
| Clash blocks and props (30%), pick two | #2446D8 / #F7D23E / #2E9E5B / #C2257A | cobalt / canary / leaf / magenta |
| Pattern and type (10%) | #141414 + #FFFDF7 | ink + paper |
| Product | its own colour | never repainted to match |

Memphis red and orange are replaced by magenta and canary (house rule: no orange, coral, terracotta or red-orange, ever). Max 4 colours per image including ground. Ink type on pastel grounds and canary (≥ 10:1); paper type only on cobalt (7:1); magenta and leaf carry no small text.

## Light and grade
- Hard key: small source (30-40 cm) at 10 o'clock, crisp cast shadows that read as graphic shapes; flat fill so shadows stay mid-grey, not black.
- Optional flash look: on-axis hard light, glossy specular dots (Toiletpaper-style) for one slide only.
- Grade: view transform **Khronos PBR Neutral**, look None (AgX turned the canary floor cream and the cobalt grey in tests); black point 2-3%, white balance off; no grain. Exception for the lit (glow) slide: WB 3400 K so the glow reads cream, never orange.
- Tested on AIRFORM (2026-12-20, `render-queue/airform_pop.py`): key 15 cm at 3.6 m (sharp shadow edge), very low key and fill (about 8% of a normal studio), one big wall-wash light so the wall shows its true hue; set colours measured within about 10/255 of the hex. Coloured surfaces bounce their hue onto a white product: keep the true colour for camera rays and 30% of its chroma for bounce light (Light Path "Is Camera Ray" mix).
- Detail kit: **graphic** (css/details.css): 3 px lines, 15 px dot ends, bold display numbers, bold drawn diameter sign.

## Set, materials, camera
- Flat colour wall and floor in two different hues (the seam is part of the composition); ONE pattern surface (grid, squiggle, sprinkle or worm print, drawn by us, black on white or one colour on white).
- Props (optional): 2-3 geometric solids (cone, cylinder, half-disc, arch, sphere) in the clash colours, always smaller than the product; one joke prop allowed per carousel.
- Materials it flatters: glossy and matte plastic, powder coat, laminate, lacquer, coloured glass.
- Camera: 50-70 mm, f/8-11, frontal or 30° high three-quarter; product slightly off-centre to leave a colour field for type.

## Type
- Display: ITC Avant Garde Gothic Demi or Futura PT Heavy, tight tracking, set big and short (1-3 words). Body: Neue Haas Unica. Free fallback: League Spartan + Inter.
- Type sits on a flat colour field, never on the pattern. Numbers can be set inside a geometric shape (circle, half-disc).

## Grid and layout
- 6-column grid at 1080 width, 72 px outer margin; content inside the central 1350 of the 1440 master.
- Hero: product 40-55% of canvas; editorial slides 30-45%.
- Each slide changes the colour pair but keeps camera height and prop count: the swipe reads as a colour change.
- One pattern per image; never pattern behind type.

## Shot-list emphasis
Lead with the set hero. Sequence: clash hero → product as character (pose, tilt, stacked) → colourway lineup on one baseline, each on its own colour tile → macro of finish on pattern → in use in a bright room → quiet slide (product alone on one flat) → close with name + colour list.

## Motion
Pop cuts, 6-8 s: hard cuts every 0.5-0.8 s between colour pairs, product stays pinned; props drop in with one bounce (overshoot 8-10%); pattern slides 1 tile per beat. No slow dissolves.

## Caption tone
Bright, short, a little cheeky; facts stay exact. Example: `Bloop Lamp in mint, lilac and canary. Blown glass, steel base. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/graphic-colour-ANALYSIS.md (file names refer to that folder).
- The product is the loudest element (strongest saturation or value contrast); the set is one or two flats and one pattern at most (riviera-03, tagada-4, sowden-lights-01).
- Never the same hue for product and ground: it disappears. Check at 25% thumbnail (target-goodrich-02, tagada-1).
- Count colour events, not colours: 2-3 per image; 4+ events (second pattern, card, print, hook) kill the hero (charlie-firth-lamps-01).
- A black or white product is the anchor that lets 3-5 small props be loud (hyatt-debelle-01, -02).
- Pop means near full chroma; dusty khaki or grey-blue is not pop (bleachedmemphis-ashton-2, -3).
- Hard key with a long crisp shadow adds a free graphic shape; flat shadowless light looks cheap (riviera-03).
- One soft gradient on the ground is allowed when the product is the only saturated thing (riviera-03).
- Fill: object alone 55-70%; object on a pedestal set 25-45% (tagada-cover, tagada-4).
- Geometric prop solids are optional: none of the 40 strong images uses them; a plain table and wall is enough.
- Fail modes: museum glass, warm tungsten room, beige ground, evenly spaced clip-art shapes (sottsass-mandarin-01, memphis-triangle-pattern-neon-01).
- Humour is one slide and never the first: a chaos picture hides the silhouette (hyatt-debelle-04).

## Pack quality gate
- [ ] Max 4 colours per image incl. ground; exactly one pattern surface.
- [ ] Product is the loudest element; no pattern behind its silhouette, props smaller than it, product hue differs from its ground.
- [ ] No orange, coral, terracotta or red-orange anywhere (set, props, type, UI).
- [ ] Every text block passes 4.5:1 on its own colour field.
- [ ] One quiet slide (product on one flat colour, no props) per carousel.

## Render prompt
`product on a two-tone flat colour set, mint wall and bubblegum floor, one black-and-white squiggle pattern panel, a cobalt cone and a canary half-disc as props, hard key light with crisp graphic shadows, glossy highlights, 60 mm, f/8, 3:4, playful Memphis-inspired still life, no orange.`

## Web launch page
- **Hero**: full-bleed colour field (ground value), product cutout at 45-55% viewport height, product name in display type across the free field, colourway dots under the name.
- **Scroll sequence**: background hard-cuts to the next clash pair at each section boundary (no gradients); props enter on scroll with a single bounce; a pinned product rotates 90° per section to show sides.
- **Section rhythm**: hero → colourway switcher (click a dot, ground and product swap) → "character" section (2-3 playful poses) → pattern band with 3 key facts in circles → specs on a quiet paper section → buy / store finder on the ground colour.
- Respect prefers-reduced-motion: cuts become instant colour swaps, no bounce.

## References
- Memphis As Seen By (Sixtysix): Mattia Balsamini, Alecio Ferrari with Danila Saulino, Louis De Belle — https://sixtysixmag.com/memphis-as-seen-by/ (three moods: isolated, character, domestic)
- Memphis Milano — https://memphis.it/ (pattern-as-set lineage; draw our own)
- Adi Goodrich / Sing-Sing for Target — https://mirror80.com/2015/08/target-goes-new-memphis/ (hand-built vignette per product)
- Camille Walala — https://www.camillewalala.com/ (pattern at architectural scale)
- Stamuli Tagadà — https://designwanted.com/design/stamuli-tagada-furniture/ (full, non-tonal colour)
- Toiletpaper — https://www.toiletpapermagazine.org/ (hard flash, humour, saturated)
- Gufram — https://www.gufram.it/ (pop furniture in single saturated colourways)
