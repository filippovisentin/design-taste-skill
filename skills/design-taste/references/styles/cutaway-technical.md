# D20 Cutaway Technical — style pack

Choosing this pack sets every rule below for the whole carousel, deck or web page. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: electronics, speakers, lamps, appliances, mechanisms (springs, hinges, tilt), anything with a modelled interior and a "how it works" story.
- **Avoid when**: the interior is not modelled (never fake internals), or the object is a solid, sealed form with no story inside. For material transparency and glow use D4; this pack is about sections and mechanisms.
- **Dominant decision**: one section plane, one story. Cut once, show one mechanism.
- **Accent slide allowed**: D10 Material Study (one macro of the cut part).

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #EDEFF0 | cool paper |
| Ground variant | #F8F9F9 | white |
| Shell, ghost (30%) | #C3C9CE | pale steel |
| Internal parts | #7C8790 | mid steel |
| Cut faces, type | #1E2429 | graphite ink |
| Leaders, assembly lines (not text) | #8A949B | grey |
| Accent (10%) | one component or one flow path: product colour, else acid lime #B8D44A | highlight |
Safety orange, common on cutaways and warning labels, is replaced by acid lime; no red or amber arrows. Dark variant (whole set only): ground #101418, shell #3B454D, parts #8A949B, ink #EDEDED, same accent.

## Light and grade
- L2 gradient wrap on metal and glossy plastic, plus L1 key; fill card at 3 o'clock so the cut faces stay readable.
- Shell ghost: Layer Weight / Fresnel alpha 25-35% (X-ray) or removed by a Boolean cut; internals fully opaque.
- Cut faces flat graphite #1E2429 (or 45 deg hatch, 1 px at 8 px pitch); no shading on the section.
- Grade: AgX Base, black point 3%, 5600 K, no grain, no glow.

## Set, materials, camera
- Seamless cool-paper sweep, soft contact shadow; no set props.
- Materials it flatters: metal, moulded plastic, PCBs, springs, magnets, fabric mesh, visible fasteners.
- Camera: ortho side elevation for the section, 3/4 high at 85-100 mm, f/8 for exploded and hero.
- Blender: Boolean difference with a box cutter (exact solver; cut faces take the cutter's material: verify in 5.1), then a second render of the shell at low alpha. Export section lines with Freestyle at 2.5 px.

## Type
- T2 or T9: a clean grotesk for sentences, mono for labels and part numbers. Free fallback: Inter Tight + DM Mono.
- Labels 26-30 px regular in #1E2429, +8% tracking caps only for the section marker; legend numbers 1-9 in mono.

## Grid and layout
- Product centred, labels on one column (right or left), leaders horizontal or 45 deg, 3-4 px dot on the part, 1 px line, never crossing, one silhouette crossing at most (visual-system).
- Object 40-60% on anatomy slides, 25-40% on editorial ones. 3-5 labels per cutaway or exploded slide; more than 6 parts means a numbered legend 1-9 on a separate plate.
- Line weights at 1080 wide: outline 2.5 px; internal edges 1.5 px; leaders and assembly lines 1 px; flow arrow 3 px in the accent.
- Section marker "A-A" with a 2.5 px cut line and a small plan thumbnail (about 160 px) showing where the plane runs.
- Exploded: one axis (or a symmetric pair, or radial for round products), even spacing, assembly order, dash-dot assembly lines between parts; shell on top, lighter than the core.

## Shot-list emphasis
Closed hero, section plane, cutaway with 3-5 callouts, exploded on one axis, macro of the key part, one flow path (air, sound, light or force), quiet slide, close. Highlight ONE component per slide; grey the rest.

## Motion
Section sweep, 6-10 s: a cut plane slides across the product over 2 s revealing the interior, hold 1.5 s while 3-5 labels fade in with 60 ms stagger, then explode 1.5 s along the axis and reassemble. Alternative: shell fades from 100% to 25% alpha.

## Caption tone
Explanatory, one fact per sentence, a count where possible. Example: `Section A-A. Six drivers, one chassis: four tweeters fire forward, sideways and up. Aluminium, moulded polymer. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/technical-engineering-ANALYSIS.md (69 images); file names refer to the pack folder.
- Cut faces differ in value from the outside (darker, hatched or coloured); the cut is found in under a second (khulsey-engine-section-02 vs commons-hydraulic-manifold-cad-cutaway-10).
- Colour only in the cut zone or on the hero part; the rest line or neutral grey (khulsey-engine-section-02, zeiss-otus-50-lens-drawing-13).
- Outline heavier than internal edges; a uniform black outline on every edge or banded CAD shading is the screenshot look (khulsey-lighting-fixture-exploded-01 vs commons-planetary-gearbox-cad-cutaway-09).
- Explode on one axis, a symmetric pair of axes for symmetric products, or radial for round ones; even gaps; max 12 parts, fasteners on their own axis (genelec-8341-mdc-exploded-24, khulsey-unibody-frame-exploded-23, sonos-driver-explainer-16).
- Leaders never cross and share one colour; for a vertical explode a label column aligned to part height, leaders optional (vam-foster-exploded-axonometric-20).
- One focal scene per frame; the whole product inside the safe zone (khulsey-electroplater-cutaway-04, genelec-8341-mdc-exploded-24).
- Half-and-half split down the axis (outside half, section half) is the fastest outside-inside device (zeiss-tessar-section-14).
- Optional thin highlight line on the cut edge in the accent colour, never orange (markfranklin-aircon-cutaway-06, study only).
- No hands, tools, glue, watermarks or workbench; knolling belongs to D21 (ifixit-airpods-pro-stem-open-18).

## Pack quality gate
- [ ] Only modelled internals; nothing invented or decorative inside.
- [ ] One section plane per slide; cut faces flat or hatched, never shaded.
- [ ] One component (or one flow path) in the accent; the rest grey.
- [ ] 3-5 labels, aligned on one column; legend plate if more than 6 parts.
- [ ] Exploded stays on one axis with even spacing; assembly lines present.
- [ ] No orange, red or amber arrows; no glow or lens flare.

## Render prompt
`product cutaway on a cool white sweep, one clean section plane, graphite cut faces, ghosted pale steel shell, internal parts in mid steel, one component highlighted in acid lime, soft contact shadow, 85 mm, f/8, 4:5, technical but calm.`

## Web launch page
- Hero: the closed product at 50% of the frame; at 15% scroll a section plane starts sweeping, scrubbed by scroll.
- Scroll sequence: 1 closed hero → 2 pinned section reveal (300-400 vh, labels per stage) → 3 pinned exploded scrub along one axis → 4 chapters, one component each (sticky drawing left, one sentence right) → 5 one flow path animated → 6 specs → 7 CMF → 8 close.
- Section rhythm: pinned sequences alternate with quiet 0-3 word render sections; each chapter has a number "03 / Driver array".
- Mobile: swap pinned scrubs for 3 stills (closed, cut, exploded) with at most 3 labels; reduced motion shows the cut state.

## References
- K. Hulsey Illustration — https://www.khulsey.com/exploded-illustrations.html (lighting fixtures exploded isometric, helmet fit system, construction lines)
- Mark Franklin Arts — https://www.markfranklinarts.co.uk/category/cutaways-exploded-views/page/2/ (full-colour air-conditioner cutaway, hybrid car)
- iFixit AirPods Pro teardown — https://www.ifixit.com/Teardown/AirPods+Pro+Teardown/127551 (numbered steps, X-ray video, part IDs)
- V&A Eames Lounge Chair exploded specification drawing — https://collections.vam.ac.uk/item/O550541/drawing-eames-charles/
- Zeiss lens designs — https://www.zeiss.com/photonics-and-optics/en/photography/blog/distagon-sonnar-tessar.html (cross-sections; name, structure, number of elements)
- Sonos driver explainer — https://www.sonos.com/en-us/blog/what-is-a-speaker-driver (driver counts and firing directions as copy)
- Herman Miller Aeron specs — https://www.hermanmiller.com/en_eur/products/seating/office-chairs/aeron-chair/specs/ (feature block: image, name, 1-2 sentences)
- Nothing design interview — https://www.dezeen.com/2024/02/20/nothing-tech-smartphone-design-adam-bates-interview/ (transparent back showing internals)
- Cutaway conventions — https://en.wikipedia.org/wiki/Cutaway_drawing; exploded views — https://en.wikipedia.org/wiki/Exploded-view_drawing
