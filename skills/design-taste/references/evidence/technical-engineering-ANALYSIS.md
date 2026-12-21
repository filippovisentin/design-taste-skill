> Text only. The study images belong to their authors and are not included; file names are kept as citations.

# Technical and engineering family: visual taste pass

Packs: D19 Blueprint (`blueprint`), D20 Cutaway Technical (`cutaway-technical`), D21 Industrial Catalogue (`industrial-catalogue`).
Date: 2026-12-19. Every image below was opened and looked at. These are private study references and are never reused in published work.
Folders: `research/screenshots/styles/blueprint/` (21), `cutaway-technical/` (23), `industrial-catalogue/` (25).
Scores: 5 = target look, 4 = strong with one fault, 3 = one useful idea only, 2 = weak, 1 = what to avoid. Files scoring 1 or 2 are the counter-examples (COUNTER).
Hexes are estimated by eye. Fill % is the object's share of the frame.

---

## 1. Capture notes

**Sources that worked (direct image URLs fetched with curl, then checked as real images)**
- V&A collections. The IIIF image server `framemark.vam.ac.uk` returns full sheets up to 1400 px. Its search API `api.vam.ac.uk/v2/objects/search` returned the dyeline, blueprint and trade-catalogue items. This was the best source of real drawings: Eames, Enzo Mari, Robin Day, Heal's Utility, Kenneth Grange, Voysey and Foster.
- Google Patents drawing pages, from `patentimages.storage.googleapis.com`: Eames, Anglepoise.
- Wikimedia Commons `upload.wikimedia.org`, through category member lists (Blueprints, Technical drawings of furniture, Cutaway drawings). Access was intermittent: 429 errors and timeouts.
- Brand sites and CDNs: Herman Miller specs, Vitsoe (cloudfront), Sonos, Zeiss, Genelec (ctfassets), USM (kontainer), Artek (cloudinary), the iFixit guide-image CDN, khulsey.com, markfranklinarts.co.uk, xo3d, designboom, yankodesign.
- Headless Chrome screenshots worked for chrislemke (GitHub Pages), McMaster-Carr, item24, Teenage Engineering, and the Herman Miller specs grid.

**Sources that were blocked or failed (none of these blocks was bypassed)**
- Are.na API: 403, "automated access blocked".
- Behance: 429.
- Dribbble: 202 challenge page.
- Unsplash: 401.
- Met Museum API: empty response.
- Library of Congress: 403.
- en.wikipedia.org: no response, and the fetch tool refused it.
- Commons search API: "too busy".
- frame.work: 403.
- vitra: 403.
- keychron and nuphy: 429.
- Timeouts: kittl, festool, muji, braun, KEF, B&W, B&O, Sennheiser, Leica, Analogue, Devialet.
- Consent overlays spoiled the Fairphone and Nothing screenshots. Fairphone Gen 6 pages returned 404.
- Headless screenshots produced no file for the Vitsoe structures page, festool, wera and kittl.

**Gaps**
- There is no modern, social-format blueprint post of real quality in the set. The only social-style blueprint example (chrislemke) is a counter-example. The good blueprint references are all archival sheets.
- Cutaway Technical has few line-art examples on a light ground. Most are renders or illustrations on black or white.
- Five Khulsey images and the Genelec image are only 600-728 px wide. They are kept because they show the line weights well.

**Side note for the coordinator**
- A flatten and resize script I ran in this pass also matched files in other packs' folders under `styles/` (flash-editorial, pop-maximal, swiss-poster, neon-night, cut-and-paste-collage).
- Those images were downscaled to a long side of 1600 px or less. Some transparent PNGs were flattened onto white.
- Content and file names are unchanged.

---

## 2. Index tables

### D19 Blueprint (`blueprint/`)

| file | source page URL | what it shows | the ONE dominant decision | line weights / label system | palette | object fill % | type | taste | why it works or fails |
|---|---|---|---|---|---|---|---|---|---|
| vam-eames-lounge-adaptation-14.jpg | https://collections.vam.ac.uk/item/O550539/ | Eames lounge chair, front and side elevations, sheet EA322 | Two elevations on one shared baseline | One thin line (about 1 px at 1080); detail strip of 3 joints across the top with underlined titles; title block bottom-right; revision table top-right | Cream #ECE8DE, violet-grey ink #5B5F9A | 45 | Hand stencil caps | 5 | One baseline and generous white space make the sheet read as a calm system rather than a dense drawing. |
| vam-eames-lounge-adaptation-19.jpg | https://collections.vam.ac.uk/item/O550538/ | Same series, sheet EA323 | Identical sheet template to sheet 14 | Same as sheet 14 | Same | 45 | Stencil caps | 5 | Proves the template: across a carousel, only the drawing changes and the frame stays fixed. |
| vam-enzo-mari-design-dyeline-24.jpg | https://collections.vam.ac.uk/item/O553412/ | Enzo Mari cookware, elevations A and B with plans | Each plan sits directly under its elevation | One weight (about 1 px); small details in the side margins; title block bottom-right | Bluish white #EEF0F6, blue-violet ink #4A4FB0 | 50 | Technical lettering | 5 | Vertical projection alignment makes the views explain each other without any arrows. |
| vam-rib-chair-plan-elevation-15.jpg | https://collections.vam.ac.uk/item/O177109/ | Robin Day chair, plan above side elevation | Two views on one vertical axis, only 2 dimensions | Outline about 2 px, dash-dot centrelines; "SCALE 1:5" and "ALL DIMS IN MM" in stencil caps | Off-white #EFEDE6, black ink | 55 | Stencil caps | 5 | Two dimensions are enough. Restraint reads as confidence. |
| vam-enzo-mari-design-dyeline-25.jpg | https://collections.vam.ac.uk/item/O553411/ | Mari sheet with a numbered 5-step process strip | Process told as a numbered strip along the bottom | Single weight; section marks; title block | Bluish white, blue ink | 40 | Technical lettering | 4 | A 5-panel strip already works like a carousel sequence. It loses a point for small panels. |
| vam-rib-chair-side-elevation-16.jpg | https://collections.vam.ac.uk/item/O177120/ | Rib chair, plan rotated 45°, section A-A | Labels in a right-hand column with horizontal leaders | 2 weights; section arrows; mixes mm and inches | Off-white, black | 50 | Stencil caps | 4 | The label column is right. The mixed units are a fault. |
| vam-heals-utility-dyeline-23.jpg | https://collections.vam.ac.uk/item/O1385282/ | Heal's Utility furniture, 3 pieces on one groundline | Family lineup on one groundline, full-size details below | Pencil, about 1.5 px | Cream #EDE6D3, graphite #3A3A3A | 55 | Lettered caps title | 4 | A drawn family lineup, the blueprint version of the catalogue pack. |
| commons-bronze-cross-blueprint-09.jpg | https://commons.wikimedia.org/wiki/Category:Blueprints | Real cyanotype of a bronze cross | Real Prussian ground with off-white line | Hand-inked line about 1.5 px; dashed centreline; no dimensions | #123F7E to #0C2F63, line #CFE3F2 | 40 | None | 4 | A palette reference: a true cyanotype is lighter and less saturated than #0E2F55, and its line is not pure white. |
| commons-dal-fabbro-tea-cart-diagrams-06.jpg | https://commons.wikimedia.org/wiki/Category:Technical_drawings_of_furniture | Dal Fabbro book plate, tea cart, several views | Heavy outline against thin dimension lines | Outline about 4 px at 1200; dimension ends are small ticks or crosses; 45° section hatch; scale bar | White, black | 60 | Hand caps | 4 | The contrast between thick and thin weights carries the hierarchy. Mixed perspective and ortho views cost a point. |
| patent-us3041109-eames-aluminum-chair-02.png | https://patents.google.com/patent/US3041109A/en | Eames Aluminum Group chair, hero perspective plus 2 enlarged sections | One big view plus 2 detail callouts on the right | Patent line about 1.5 px; underlined figure labels | White, black | 55 | Patent serif | 4 | Hero plus two enlarged details is a reusable slide layout. |
| hermanmiller-aeron-dimension-b-01.jpg | https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ | Aeron chair as a single-weight line drawing | One uniform line weight, 3/4 iso | About 2.7 px at 1080; no dimensions | White, near-black #1A1A1A | 60 | None | 4 | A single weight is enough for a product illustration, and it reads clearly at phone size. |
| patent-us2969831-eames-shock-mount-03.png | https://patents.google.com/patent/US2969831A/en | Eames shock mount, 6 figures, one exploded | Exploded parts on a dash-dot axis | Thick 45° section hatch; reference numerals | White, black | 35 | Patent serif | 3 | Use it for the screws-on-axis idea. The sheet has too many figures for a slide. |
| patent-us2090439-anglepoise-mechanism-04.png | https://patents.google.com/patent/US2090439A/en | Anglepoise lamp, side and front views | Dashed ghost of a second position shows the movement | About 25 numerals with curved leaders | White, black | 50 | Patent numerals | 3 | The ghost position is a strong idea. Twenty-five numerals is far too many for social. |
| commons-zonnebeke-cornice-cyanotype-12.jpg | https://commons.wikimedia.org/wiki/Category:Blueprints | Architectural cyanotype of a cornice | Lighter cyanotype with a title block | Thin, dense lines; red pencil arcs | #2F6BB8, white line, red annotation | 50 | Hand lettering | 3 | Shows the lighter cyanotype range. The red annotation pencil is the kind of extra colour the pack bans. |
| vam-kenneth-grange-design-22.jpg | https://collections.vam.ac.uk/item/O1034037/ | Grange pencil design sheet | One large elevation plus thumbnails | Faint pencil, construction lines | Cream, light graphite | 45 | Handwriting | 3 | Authentic, but the line is too faint to survive a phone screen. |
| vam-voysey-blueprint-17.jpg | https://collections.vam.ac.uk/item/O734797/ | Voysey blueprint panel on a cream mount | Cyanotype panel inset in a cream margin | Fine white line | #1F4A9A panel, #E9DFC7 margin | 35 | Hand lettering | 3 | Use the inset-panel framing idea only. |
| vam-eames-lounge-dyeline-spec-13.jpg | https://collections.vam.ac.uk/item/O550541/ | Eames lounge exploded spec dyeline | Exploded assembly with full callouts | About 30 leaders; title and revision blocks | Cream #ECE8DE, faint violet #5B5F9A | 60 | Stencil caps | 3 (COUNTER for labels) | Thirty leaders turn a good sheet into a texture: nothing can be read at 30% zoom. |
| chrislemke-blueprint-web-hero-26.png | https://chrislemke.github.io/website_designs/examples/Blueprint_Technical.html | Web template in a "blueprint" theme | Decoration (grid, coordinates, glow) with no drawing | Dashed rules, glowing cyan headline | #0A1628, cyan #22D3EE | 0 | Mono, glow | 2 (COUNTER) | A grid without an object is not a blueprint: there is nothing to measure. |
| commons-wangentisch-cad-drawing-07.png | https://commons.wikimedia.org/wiki/Category:Technical_drawings_of_furniture | Trestle table, vector CAD perspective | One flat vector line with grey fills | Uniform 2 px; no dimensions; perspective | White, mid-grey fills | 60 | None | 2 (COUNTER) | Looks like clip-art: one weight, flat grey and no projection logic. |
| commons-vorderansicht-front-view-08.jpg | https://commons.wikimedia.org/wiki/Category:Technical_drawings_of_furniture | Furniture front view with cm labels | Labels as big as the drawing | Pencil hatch; large italic Arial "106,6cm" | White, grey | 50 | Italic Arial | 2 (COUNTER) | Oversized italic labels compete with the object they measure. |
| commons-jasper-morrison-side-table-drawing-05.jpg | https://commons.wikimedia.org/wiki/Category:Technical_drawings_of_furniture | Working drawing with highlighter and notes | Working-process mess | Mixed hands, revisions, highlighter | White, black, orange highlighter | 45 | Handwriting | 2 (COUNTER; study only: orange) | Shows process, not a presentation: three hands and a highlighter break the single-ink rule. |

### D20 Cutaway Technical (`cutaway-technical/`)

| file | source page URL | what it shows | the ONE dominant decision | line weights / label system | palette | object fill % | type | taste | why it works or fails |
|---|---|---|---|---|---|---|---|---|---|
| khulsey-engine-section-02.jpg | https://www.khulsey.com/exploded-illustrations.html | Engine line drawing with a coloured section | Colour only in the cut zone | Outline about 2 px, inner about 1 px; colour fill limited to the section | White, black line, blue-grey #6F8597 cut, copper exhaust | 70 | None | 5 | The eye goes straight to the colour, and the colour is exactly where the cut is. (The copper exhaust is orange-ish, so treat that part as a study note.) |
| genelec-8341-mdc-exploded-24.jpg | https://www.genelec.com/8341a | Studio monitor, 5 parts exploded on one horizontal axis | One axis, outer to inner, evenly spaced | Render; O-rings give rhythm; no labels | Gradient #D8D8D8 to #ECECEC, graphite parts | 85 | None | 4 | Even spacing on one axis reads instantly. The shell is cropped by the frame. |
| khulsey-lighting-fixture-exploded-01.jpg | https://www.khulsey.com/exploded-illustrations.html | Light fixture exploded, line only | Two sub-assemblies on parallel diagonal axes | 2 weights (2 px and 1 px) plus long thin assembly lines | White, black | 60 | None | 4 | Two weights and thin assembly lines are enough to explain the build without colour. |
| khulsey-unibody-frame-exploded-23.jpg | https://www.khulsey.com/exploded-illustrations.html | Car body-in-white, top view, doors exploded outward | Symmetric outward explode | Render line plus flat colour | White, grey body | 70 | None | 4 | Symmetry explains a symmetric product faster than a single axis would. |
| sonos-driver-explainer-16.jpg | https://www.sonos.com/en-us/blog/what-is-a-speaker-driver | Speaker exploded radially, about 20 parts | Black parts on white, framed by the white shell | Render; no labels | #FFFFFF, #111111, white shell | 75 | None | 4 | Premium because of a strict two-value palette, although the part count is high. |
| vam-foster-exploded-axonometric-20.jpg | https://collections.vam.ac.uk/item/O45964/ | Foster building system, vertical exploded axonometric | One vertical axis, labels in one right column with no leaders | Fine line, dotted assembly lines | Cream paper, black | 55 | Technical lettering | 4 | Labels aligned by height need no leaders, so the drawing stays clean. |
| markfranklin-aircon-cutaway-06.jpg | https://www.markfranklinarts.co.uk/category/cutaways-exploded-views/page/2/ | Air conditioner cutaway illustration | Thin highlight line along the cut edge | Illustrated; speckled insulation texture | Grey shell, orange impeller, yellow edge line | 65 | None | 4 (study only: orange) | A thin bright line on the cut edge makes the section plane readable. Take that idea only. |
| zeiss-otus-50-lens-drawing-13.jpg | https://www.zeiss.com/photonics-and-optics/en/photography/blog/distagon-sonnar-tessar.html | Lens: left half product photo, right half lens-element section | Split down the axis: outside and inside together | Thin grey outline #BDBDBD; elements as flat colour fills; no labels | Black product, white ground, element fills #8AA0D6, #B98DC4, #5EC4CE, yellow engraving | 95 | Lens engraving only | 4 | The half-and-half split is the clearest outside-inside device in the set. It is cropped hard, so the whole lens is never seen. |
| zeiss-tessar-section-14.jpg | https://www.zeiss.com/photonics-and-optics/en/photography/blog/distagon-sonnar-tessar.html | Historic Tessar lens, half section, half engraving | Section half hatched, other half shaded | 45° hatch on cut metal, glass left light | White, black | 45 | Script logo | 4 | The same split device a century earlier. The hatch alone marks the cut faces. |
| khulsey-sample-exploded-05.jpg | https://www.khulsey.com/exploded-illustrations.html | Brake assembly, about 30 chrome parts on black | Fasteners on their own axes | Render; crosshair watermark | Black, chrome greys | 70 | None | 3 | The fastener axes are correct. Thirty parts and the watermark take away the focus. |
| khulsey-car-section-03.jpg | https://www.khulsey.com/exploded-illustrations.html | Photoreal airbrushed car section | Everything rendered at full detail | Airbrush; no hierarchy | Mixed mid-values | 75 | None | 3 | Every part is at the same value, so there is no focal point at 30% zoom. |
| commons-harmonic-drive-cad-cutaway-08.png | https://commons.wikimedia.org/wiki/Category:Cutaway_drawings | Harmonic drive, CAD quarter-section | Cut faces as a lighter flat grey | Uniform 3 px black outline on every edge | Greys | 60 | None | 3 | Readable, but uniform black edges give it the CAD-screenshot look. |
| xo3d-camera-exploded-25.webp | https://xo3d.co.uk/resources/3d-rendering/product-rendering/exploded-views/ | Camera exploded on black | 4 groups on a loose axis | Render; no labels | Black, white shell, green PCB | 60 | None | 3 | The loose axis makes the explode look scattered rather than assembled. |
| ifixit-airpods-pro-xray-19.jpg | https://www.ifixit.com/Teardown/AirPods+Pro+Teardown/127551 | X-ray of the earbuds | An X-ray as the reveal | No labels possible; blown highlights | Greyscale | 55 | None | 3 | A mysterious hook image, but it cannot carry labels. |
| yankodesign-transparent-speaker-knolling-26.jpg | https://www.yankodesign.com/?p=617706 | Speaker parts laid flat, top-down knolling | Parts in a grid, not on an axis | Render; no labels; red and blue wires | Light grey #E6E6E6, white parts, black PCB | 70 | None | 3 | Clean, but knolling shows a parts inventory, not how the parts fit together. It belongs to the catalogue pack, not cutaway. |
| yankodesign-transparent-speaker-open-27.jpg | https://www.yankodesign.com/?p=617706 | Close-up of a clear shell with the inside visible | Transparent shell as the cutaway | Render; glare; regulatory marks | Silver, white, grey | 90 | Regulatory print | 3 | A transparent housing can replace a cut, but reflections hide the parts here. |
| commons-planetary-gearbox-cad-cutaway-09.png | https://commons.wikimedia.org/wiki/Category:Cutaway_drawings | Planetary gearbox, CAD cutaway | Two colours, navy and beige | Uniform black outline | Navy, beige | 60 | None | 2 (COUNTER) | Generic CAD: same edge weight everywhere and banded shading. |
| commons-inline-four-cad-cutaway-11.png | https://commons.wikimedia.org/wiki/Category:Cutaway_drawings | Engine, CAD cutaway | Three accent colours | Uniform outline | Cyan, gold, green | 65 | None | 2 (COUNTER) | Three accents and cut faces that look like any other face. |
| ifixit-airpods-pro-parts-layout-17.jpg | https://www.ifixit.com/Teardown/AirPods+Pro+Teardown/127551 | Teardown parts on a mat | Parts scattered diagonally | Photo; watermark | Mat grey, mixed | 60 | Watermark | 2 (COUNTER) | Uneven gaps and no axis: it reads as a workbench, not an explanation. |
| khulsey-electroplater-cutaway-04.jpg | https://www.khulsey.com/exploded-illustrations.html | Two dense cutaway scenes stacked | Two scenes in one frame | Illustration; purple highlights | Mixed, purple | 90 | None | 2 (COUNTER) | Two focal scenes cancel each other out. |
| commons-hydraulic-manifold-cad-cutaway-10.png | https://commons.wikimedia.org/wiki/Category:Cutaway_drawings | Hydraulic manifold, CAD cutaway | Everything the same grey | Uniform outline | Single grey | 60 | None | 1 (COUNTER) | The cut plane cannot be seen because the cut faces have the same value as the outside. |
| ifixit-airpods-pro-stem-open-18.jpg | https://www.ifixit.com/Teardown/AirPods+Pro+Teardown/127551 | Hands opening an earbud stem | A process photo | None | Skin tones, glue | 80 | None | 1 (COUNTER) | Hands and glue: this documents repair, not design. |
| markfranklin-hybrid-car-cutaway-07.jpg | https://www.markfranklinarts.co.uk/category/cutaways-exploded-views/page/2/ | Ghosted car with about 25 photo thumbnails | Callouts as photos | Crossing leaders in 3 colours (one orange) | Grey, multi-colour | 50 | Small sans | 1 (COUNTER; study only: orange) | Crossing leaders and 25 callouts make it unreadable. |

### D21 Industrial Catalogue (`industrial-catalogue/`)

| file | source page URL | what it shows | the ONE dominant decision | line weights / label system | palette | object fill % | type | taste | why it works or fails |
|---|---|---|---|---|---|---|---|---|---|
| hermanmiller-aeron-dimension-grid-12.png | https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ | 4×2 grid of Aeron variants as line drawings with dimension lists | Card = identical line drawing + bold name + dimension ranges | Single weight about 1.5 px; dimensions written as ranges ("870mm–978mm"); no rules | White, ink #222222 | 35 per card | Bold grotesk name, regular grotesk list | 5 (study only: orange, for the logo and button on the source page; the crop shows none) | Same angle, same scale and the same text order make eight variants comparable at a glance. |
| vitsoe-606-bay-widths-drawing-05.png | https://www.vitsoe.com/gb/606/structures | Shelf bays with "Narrow bay" and "Wide bay" dimension arrows | Words in place of numbers on the dimension line | One weight about 1.5 px; dimension arrows; bold labels centred over each span | White, black | 80 | Bold grotesk (Helvetica-like) | 5 | Naming the span ("Wide bay") is clearer than a number for a system choice. |
| vitsoe-606-desk-wall-drawing-01.png | https://www.vitsoe.com/gb/606 | Wall-mounted 606 shelving and desk, iso line drawing | Module system shown as one assembly in iso | Single weight about 1 px; holes on the tracks drawn | White, black | 60 | None | 5 | A thin single line plus the track holes shows the system logic with no labels. |
| vitsoe-606-freestanding-drawing-04.jpg | https://www.vitsoe.com/gb/606/structures | Free-standing 606 configuration, line drawing | Repeated modules in one frontal-iso view | Single weight about 1.5 px | White, black | 65 | None | 5 | The repeat shows modularity better than words could. |
| usm-2d-library-dwg-07.webp | https://www.usm.com/en/architects-and-designers/homepage | USM table and cabinets, elevations and plans | Elevation with its plan directly below | Single weight about 2 px | Pale cyan #F0FAFA, ink #1A2A2A | 40 | None | 4 | A tinted ground plus aligned ortho views. Cropped at the edges. |
| hermanmiller-aeron-dimension-a-01.jpg | https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ | One Aeron line drawing | One weight, white card | About 3 px at 1600 | White, #1A1A1A | 65 | None | 4 | This is the single card unit the grid is built from. |
| vam-trade-catalogue-16.jpg | https://collections.vam.ac.uk/item/O783085/ | Georgian trade catalogue page, hinges and hooks with size and price rows | Size row + code row + price row under one drawing | Engraved line and hatch; numbers in a 3-row table | Cream paper #EDE6D6, sepia ink | 70 | Copperplate script and figures | 4 | The original "one drawing, many sizes" table. Script type is the fault. |
| usm-configurator-09.webp | https://www.usm.com/en/architects-and-designers/homepage | USM exploded iso with coloured panels | Panels exploded off a white frame, colour codes variants | Thin black outline; 4 assembly arrows | Cream #EFEBE0, red #9A0000, olive #5A6540, grey #B7BDB8 | 60 | None | 4 | A colour per variant makes the configuration readable. The red is deep crimson, not orange. |
| sonos-family-lineup-05.jpg | https://www.sonos.com/en-us/blog/what-is-a-speaker-driver | Sonos speaker family in one iso grouping | One colour (black) for every product, iso grid | Render; no labels | #E7E7E7 ground, #111111 products | 55 | None | 4 | A single finish lets the shapes and sizes become the content. The rows step in two depths, not on one baseline. |
| vam-utility-furniture-specification-14.jpg | https://collections.vam.ac.uk/item/O20144/ | Utility furniture spec booklet: iso drawing, numbered balloons, parts table | Balloon numbers keyed to a parts table | Thin line; circled numbers with horizontal leaders; ruled table | Cream #E9E4D2, black | 55 | Stencil caps | 4 | A numbered balloon plus a table row is the cleanest way to label many parts. |
| commons-plastpot-scale-comparison-06.png | https://commons.wikimedia.org/wiki/Category:Technical_drawings_of_furniture | Planter range next to a human figure | Range on one groundline with a human for scale | Single weight; one variant shown in solid black hatch | White, black | 55 | None | 4 | One groundline and a figure give size with no numbers. The robot mannequin is distracting. |
| artek-stool-60-cutout-11.jpg | https://www.artek.fi/en/products/stool-60 | Stool 60 cut out on white | Pure product cut-out, front view | Photo | White, warm birch | 80 | None | 4 | The neutral unit card. Too warm and too large to sit beside line cards without a rule. |
| teenage-engineering-op1-page-19.png | https://teenage.engineering/products/op-1 | OP-1 product page, top view on grey | Top-down product as a flat diagram | Render; tiny line-icon nav | Grey #D2D3D5, product greys, orange key | 50 | Thin grotesk lowercase | 4 (study only: orange) | A top view reads like a technical plate. The orange key and screen colours are excluded by house rule. |
| usm-haller-lookbook-08.webp | https://www.usm.com/en/architects-and-designers/homepage | USM units in green and blue in a dark studio | Saturated product colour on a dark set | Photo; no labels | Teal-dark #1F3F45, green #3DB04A, blue #2050C0 | 55 | None | 3 | A strong mood shot, but a lookbook, not a catalogue. |
| yankodesign-transparent-speaker-variants-22.jpg | https://www.yankodesign.com/?p=617706 | Three colourways in a diagonal row | Colourways in a row | Render; no labels | Amber #E8A93A, white, slate #4F6A8A | 70 | None | 3 (study only: orange, amber borderline) | The diagonal row hides two of the three products behind the first. |
| hermanmiller-aeron-feature-02.jpg | https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ | Aeron back detail photo | Tight crop of the mechanism | Photo | White, graphite | 95 | None | 3 | A good detail card, but it is a crop, not a catalogue unit. |
| hermanmiller-aeron-option-03.jpg | https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ | Aeron rear view, option photo | Frontal rear view on white | Photo | White, graphite | 85 | None | 3 | It fills the frame too much to sit in a grid with breathing room. |
| vitsoe-606-bay-widths-drawing-06.png | https://www.vitsoe.com/gb/606/structures | Bay-width strip, second variant | Same as -05 | Same | White, black | 80 | Bold grotesk | 3 | A duplicate of -05, kept as the second frame of the sequence. |
| vitsoe-606-in-situ-living-02.jpg | https://www.vitsoe.com/gb/606/structures | 606 in a living room with books | In-situ proof | Photo | White wall, oak floor, multicolour books | 40 | None | 3 | Context photo. It belongs on a closing slide, not in the grid. |
| vitsoe-606-in-situ-gallery-03.jpg | https://www.vitsoe.com/gb/606/structures | 606 along a gallery wall | In-situ, long run | Photo | White, parquet | 45 | None | 3 | Shows scale. The books add colour noise. |
| designboom-layer-chargers-system-20.jpg | https://www.designboom.com/?p=1196666 | LAYER charging family on white | Family scattered in depth | Photo; no labels | White, slate blue, green, yellow, orange | 45 | None | 3 (study only: orange) | Pleasant, but the depth scatter breaks the shared baseline. |
| designboom-layer-sockets-variants-21.jpg | https://www.designboom.com/?p=1196666 | LAYER socket variants | Colour variants | Photo | Orange, green, grey | 45 | None | 3 (study only: orange) | Colour study only. |
| mcmaster-screws-catalogue-grid-17.png | https://www.mcmaster.com/products/screws/ | Web catalogue: 3-column cards of grey screw photos with text | Maximum density, identical cards | 1 px card borders; bold name, description, count | White, grey photos, green/yellow UI | 15 per card | Bold condensed name, regular body | 2 (COUNTER for social) | Consistent and useful, but 24 cards and three text levels are too dense for a slide. Taken from it: identical product angle in every card. |
| item24-profile-technology-grid-18.png | https://www.item24.com/en-de/profile-technology/ | Web catalogue: 4-column photo tiles | Tiles with mixed angles, crops and backgrounds | Drop-shadow cards | Mixed greys, brand red | 60 | Grotesk captions | 2 (COUNTER) | Every tile uses a different camera, crop and light, so the grid looks random. |
| wera-kraftform-kompakt-application-10.jpg | https://www.wera.de/en-au/tools/tool-types | Tool pouch on a workbench | Colour-coded tools in a set | Photo | Red, yellow, green, blue on grey | 60 | None | 2 (COUNTER) | Many colours and a context scene: the opposite of a clean catalogue plate. |

---

## 3. Eye rules

### D19 Blueprint
1. One drawing per slide carries the slide. A grid, coordinates or glow without an object fails (`chrislemke-blueprint-web-hero-26.png` vs `vam-rib-chair-plan-elevation-15.jpg`).
2. Views are aligned by projection: plan directly above or below its elevation, and elevations on one shared baseline (`vam-enzo-mari-design-dyeline-24.jpg`, `vam-eames-lounge-adaptation-14.jpg`).
3. Use 2 to 4 dimensions per view. If you can count more than 6 leaders at phone size, cut them (`vam-rib-chair-plan-elevation-15.jpg` good, `vam-eames-lounge-dyeline-spec-13.jpg` too many).
4. Labels are clearly smaller than the drawing and never italic. Label cap height should be at most a quarter of the outline-to-outline gap they sit in (`commons-vorderansicht-front-view-08.jpg` fails).
5. Weight contrast must be visible at 30% zoom: the outline at least twice the dimension line, or one single weight throughout. Never two weights that are almost equal (`commons-dal-fabbro-tea-cart-diagrams-06.jpg`, `hermanmiller-aeron-dimension-b-01.jpg`).
6. Use orthographic views for spec sheets. Use perspective only for the hero, and never mix both in one view group (`commons-wangentisch-cad-drawing-07.png` fails, `patent-us3041109-eames-aluminum-chair-02.png` keeps the hero separate).
7. Use one ink colour. A second colour is allowed only as a single accent mark, never as handwritten notes or highlighter (`commons-jasper-morrison-side-table-drawing-05.jpg`, `commons-zonnebeke-cornice-cyanotype-12.jpg`).
8. The title block sits bottom-right, covers about 15 to 20% of the width, and repeats identically on every slide (`vam-eames-lounge-adaptation-14.jpg`, `vam-eames-lounge-adaptation-19.jpg`).
9. Details go in a strip or margin of 2 to 3 enlarged boxes, each with an underlined title, and never over the main view (`vam-eames-lounge-adaptation-14.jpg`, `patent-us3041109-eames-aluminum-chair-02.png`).
10. Motion is shown with a dashed ghost position, not with arrows (`patent-us2090439-anglepoise-mechanism-04.png`).
11. A cyanotype ground is mid Prussian blue, not navy, and the line is off-white (`commons-bronze-cross-blueprint-09.jpg`).
12. State units once in the title block, in one system only (`vam-rib-chair-plan-elevation-15.jpg` good, `vam-rib-chair-side-elevation-16.jpg` mixes mm and inches).

### D20 Cutaway Technical
1. The cut faces must differ in value from the outer surfaces, either darker, hatched or coloured, so the cut can be found in under a second (`khulsey-engine-section-02.jpg` vs `commons-hydraulic-manifold-cad-cutaway-10.png`).
2. Colour lives only in the cut or the hero part. Everything else is line or neutral grey (`khulsey-engine-section-02.jpg`, `zeiss-otus-50-lens-drawing-13.jpg`).
3. Edges are not uniform: outline heavier than internal edges. A uniform black outline on every edge equals the CAD-screenshot look (`khulsey-lighting-fixture-exploded-01.jpg` vs `commons-planetary-gearbox-cad-cutaway-09.png`).
4. An explode follows one axis, or a symmetric pair of axes, with even gaps between parts (`genelec-8341-mdc-exploded-24.jpg`, `khulsey-unibody-frame-exploded-23.jpg` vs `ifixit-airpods-pro-parts-layout-17.jpg`).
5. One focal scene per frame. Two scenes, or a section in which every part has equal detail, fail (`khulsey-electroplater-cutaway-04.jpg`, `khulsey-car-section-03.jpg`).
6. Leaders never cross, and they all use one colour (`markfranklin-hybrid-car-cutaway-07.jpg` fails).
7. For a vertical explode, labels go in one column, aligned to the height of their part. Leaders are optional (`vam-foster-exploded-axonometric-20.jpg`).
8. The whole product stays inside the frame. A cropped shell hides the "how it fits" message (`genelec-8341-mdc-exploded-24.jpg` loses a point, `zeiss-otus-50-lens-drawing-13.jpg` too).
9. A split down the axis (outside half, section half) is the fastest outside-inside device (`zeiss-otus-50-lens-drawing-13.jpg`, `zeiss-tessar-section-14.jpg`).
10. Use at most 12 parts in an explode for social; group fasteners on their own axis (`khulsey-sample-exploded-05.jpg`, `sonos-driver-explainer-16.jpg` sits at the limit).
11. No hands, tools, glue, watermarks or workbench (`ifixit-airpods-pro-stem-open-18.jpg`).
12. A thin bright line along the cut edge marks the section plane on renders (`markfranklin-aircon-cutaway-06.jpg`, study only: orange).

### D21 Industrial Catalogue
1. Every card uses the same view angle, scale logic, background and light. One odd tile breaks the grid (`hermanmiller-aeron-dimension-grid-12.png` vs `item24-profile-technology-grid-18.png`).
2. Every card follows the same order: drawing or product, then bold name, then specs. The name is never the biggest element (`hermanmiller-aeron-dimension-grid-12.png`).
3. Write dimensions as ranges or named spans when the product adjusts or comes in sizes ("870–978 mm", "Wide bay") (`hermanmiller-aeron-dimension-grid-12.png`, `vitsoe-606-bay-widths-drawing-05.png`).
4. Use a family lineup on one groundline, not scattered in depth or set on a diagonal (`commons-plastpot-scale-comparison-06.png` vs `designboom-layer-chargers-system-20.jpg`, `yankodesign-transparent-speaker-variants-22.jpg`).
5. Keep one finish across the family so shape and size carry the message (`sonos-family-lineup-05.jpg`). Colour is used only to code variants (`usm-configurator-09.webp`).
6. Use 4 to 8 cards per slide, with only two text levels in a card. 24 cards with three text levels is a web page, not a slide (`mcmaster-screws-catalogue-grid-17.png`).
7. For many parts, use numbered balloons keyed to a table rather than text labels on the drawing (`vam-utility-furniture-specification-14.jpg`).
8. One drawing with a size row under it beats repeating the drawing once per size (`vam-trade-catalogue-16.jpg`).
9. Show a modular system as one assembled configuration in a thin single-weight iso line (`vitsoe-606-desk-wall-drawing-01.png`, `vitsoe-606-freestanding-drawing-04.jpg`).
10. Line cards and photo cards are not mixed in one grid. Choose one per slide (`hermanmiller-aeron-dimension-a-01.jpg` vs `hermanmiller-aeron-option-03.jpg`).
11. In-situ photos are for the closing slide only, never in the grid (`vitsoe-606-in-situ-living-02.jpg`).
12. No context scene and no multi-colour product set in a catalogue plate (`wera-kraftform-kompakt-application-10.jpg`).

---

## 4. Good vs bad pairs

### D19 Blueprint
| good | bad | the specific difference |
|---|---|---|
| vam-rib-chair-plan-elevation-15.jpg | chrislemke-blueprint-web-hero-26.png | The good sheet has a real object in two aligned views with 2 dimensions. The bad one has a grid, coordinates and glow with nothing to measure. |
| vam-eames-lounge-adaptation-14.jpg | vam-eames-lounge-dyeline-spec-13.jpg | Same chair, same office. The good sheet has 2 elevations and a 3-box detail strip. The bad one has about 30 leaders, and no single label can be read at phone size. |
| hermanmiller-aeron-dimension-b-01.jpg | commons-wangentisch-cad-drawing-07.png | Both use a single weight. The Aeron line is traced from the form, with curves, overlaps and no fills. The table has flat grey fills and a perspective with no projection logic, which looks like clip-art. |

### D20 Cutaway Technical
| good | bad | the specific difference |
|---|---|---|
| khulsey-engine-section-02.jpg | commons-hydraulic-manifold-cad-cutaway-10.png | The good one has colour only on the cut parts, with line elsewhere. The bad one has the same grey on cut and uncut faces, so the cut cannot be seen. |
| genelec-8341-mdc-exploded-24.jpg | ifixit-airpods-pro-parts-layout-17.jpg | The good one has 5 parts on one axis with even gaps. The bad one has parts scattered diagonally with uneven gaps and a watermark. |
| vam-foster-exploded-axonometric-20.jpg | markfranklin-hybrid-car-cutaway-07.jpg | The good one has a label column aligned by height with no crossings. The bad one has 25 photo callouts with crossing leaders in 3 colours. |

### D21 Industrial Catalogue
| good | bad | the specific difference |
|---|---|---|
| hermanmiller-aeron-dimension-grid-12.png | item24-profile-technology-grid-18.png | The good one has the same angle, line weight and text order in all 8 cards. In the bad one each tile has its own camera, crop and light. |
| commons-plastpot-scale-comparison-06.png | designboom-layer-chargers-system-20.jpg | The good one has the range on one groundline with a scale figure. In the bad one the family is scattered in depth, so relative size cannot be read. |
| sonos-family-lineup-05.jpg | wera-kraftform-kompakt-application-10.jpg | The good one has one finish on a plain ground. The bad one has four product colours in a workbench scene. |

---

## 5. Corrections to the draft packs (list only; the drafts were not edited)

Draft files: `research/art-direction/new-families/packs-draft/blueprint.md`, `cutaway-technical.md`, `industrial-catalogue.md`.

### D19 Blueprint
1. **Cyanotype ground.** The draft's #0E2F55 is darker and more navy than every real cyanotype seen. Real ones run from #123F7E to #2F6BB8 (`commons-bronze-cross-blueprint-09.jpg`, `commons-zonnebeke-cornice-cyanotype-12.jpg`, `vam-voysey-blueprint-17.jpg`). Suggest #1A4A8A as the default and keep #0E2F55 as a "night" option.
2. **Line colour.** Use off-white #CFE3F2 to #E6F0F8 rather than #F2F6FA, which reads as digital.
3. **Light variant ink.** Add blue-violet ink #4A4FB0 on bluish white #EEF0F6 as an option, the dyeline look (`vam-enzo-mari-design-dyeline-24.jpg`), next to the draft's #1B2A3A on vellum.
4. **Line weights.** The draft's rule of exactly three weights is too strict. Allow a single-weight option for illustration line (`hermanmiller-aeron-dimension-b-01.jpg`, the Mari sheets). If you use several weights, the outline must be at least twice the dimension line.
5. **Dimension count.** Change "3-5 dimensions per view" to "2-4". Two can be enough (`vam-rib-chair-plan-elevation-15.jpg`).
6. **Layout rules to add.**
   - Projection alignment: plan directly under or over its elevation; elevations on one baseline.
   - Dashed ghost position to show articulation.
   - A detail strip of 2-3 enlarged boxes.
   - A numbered process strip as a carousel device (`vam-enzo-mari-design-dyeline-25.jpg`).
7. **Title block.** The draft's 360×120 at 1080 wide (33%) is larger than the references, which are 15-20% wide. Suggest about 200×80.
8. **Accent.** No reference uses signal yellow. Real sheets use one ink only. Keep the accent optional, with one mark per slide at most.
9. **Banned items to add.** Glow, a grid with no object, mixed units, italic labels, highlighter or handwritten notes.

### D20 Cutaway Technical
1. **Colour rule.** Add "Colour only in the cut zone or on the hero part; everything else line or neutral" (`khulsey-engine-section-02.jpg`). The draft's lime #B8D44A is fine as that single colour.
2. **Explode axes.** The draft allows only one axis. Allow a symmetric outward explode for symmetric products (`khulsey-unibody-frame-exploded-23.jpg`) and a radial explode for round products (`sonos-driver-explainer-16.jpg`).
3. **Labels.** Add a no-leader option: a column aligned to part height for vertical explodes (`vam-foster-exploded-axonometric-20.jpg`). Keep the draft's 3-5 labels.
4. **Split device.** Add a half-and-half split down the axis as a named layout (`zeiss-otus-50-lens-drawing-13.jpg`, `zeiss-tessar-section-14.jpg`).
5. **Fill.** The draft's 40-60% is confirmed. The 85-95% fills in the references crop the product. Add "whole product inside the safe zone".
6. **Cut-edge line.** Add an optional thin highlight line on the section edge, in the accent colour, never orange (`markfranklin-aircon-cutaway-06.jpg`).
7. **Banned items to add.**
   - Uniform black outline on every edge (the CAD-screenshot look).
   - Banded CAD shading.
   - More than 12 parts.
   - Process photos, hands or watermarks.
   - Knolling: move it to D21 (`yankodesign-transparent-speaker-knolling-26.jpg`).

### D21 Industrial Catalogue
1. **Card anatomy.** Define it as: drawing or product, then bold name, then 3-6 spec lines in ranges (`hermanmiller-aeron-dimension-grid-12.png`). The draft has no fixed text order.
2. **Cards per slide.** The draft's maximum of 6 is fine. Allow 8 when the cards are line drawings with short spec lists (the HM grid reads at 4×2).
3. **Fill per card.** 45-65% is too high for line-drawing cards. The HM grid sits at about 35%. Suggest 35-50% for line cards and 45-65% for photo cards.
4. **Line and photo.** Add "line cards and photo cards are never mixed in one grid".
5. **Table rules.** The 1 px table rules are not needed in the card grid; references use white space, not rules. Keep rules for spec tables only (`vam-utility-furniture-specification-14.jpg`).
6. **Variant colour.** Allow colour as a variant code on an exploded configurator view (`usm-configurator-09.webp`). Otherwise keep one finish across the family (`sonos-family-lineup-05.jpg`).
7. **Scale figure.** Add a scale figure or common object on the family groundline as an option (`commons-plastpot-scale-comparison-06.png`).
8. **Named spans.** Add named spans ("Narrow bay / Wide bay") as an alternative to numeric dimensions for system choices (`vitsoe-606-bay-widths-drawing-05.png`).
9. **Banned items to add.**
   - Mixed camera angles or backgrounds across cards.
   - Diagonal or depth-scattered family shots.
   - Context or workbench scenes in the grid.
   - More than two text levels per card.
