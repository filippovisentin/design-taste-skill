# Visual system

Defaults when no brand identity exists. The chosen style pack (styles/<pack>.md) overrides background, palette, type pairing, object fill and layout specifics; the grid, scales and annotation rules below always apply.

Contents
- Colour and backgrounds
- Type: pairings and scales
- Grid and whitespace
- Slide furniture
- Annotations, callouts, dimension lines
- CMF board recipe
- Artistic, not catalog
- Recurring patterns (Behance and brand analyses)
- What to avoid

## Colour and backgrounds
- Base: studio-warm seamless #E7E4DF to #F4F2EE. Dark #111 / #0B0B0B (with 2-4% grain) only for a whole set, never for single slides.
- Neutrals: ink #161616, grey #6E6E6E (text >= 24 px only; about 4.6:1 on #F4F2EE), light grey #BDBBB7 (decoration only, never text), paper #F4F2EE.
- One accent, taken from the product, on a small surface (hairline, numeral, one part, one LED); 5-10% of the frame. Max 2 accent-colour slides per carousel or deck. Never two accents.
- Never orange, terracotta or coral as accent, brand or UI colour. If the product is that colour, the product carries it and labels, rules and background stay neutral.
- Contrast: body >= 4.5:1; text >= 24 px >= 3:1. Dark slides: text #EDEDED.

## Type: pairings and scales

One display voice + one working voice (+ optional mono). Max 2 families, 2 weights per family (regular and medium; bold is an ad tell). Sentence case or lowercase; ALL CAPS only for micro-labels (+8 to +12% tracking). Tight tracking on large sizes (-1 to -3%).

| # | Pairing | Mood | Note |
|---|---|---|---|
| T1 | Neue Montreal + Editorial New (foundry-recommended pair) | Gallery, premium | Serif for product name, sans for specs |
| T2 | Neue Haas Grotesk / Helvetica Now Display + same family text; JetBrains Mono | Rams-quiet, Swiss | One family, 3 sizes |
| T3 | Söhne (or Inter Tight) + GT Sectra (or Newsreader); DM Mono | Magazine, calm | Serif for pull-quotes only |
| T4 | PP Mori / Aeonik + PP Fragment Mono | Soft tech, friendly | Rounded geometry for pillowy forms |
| T5 | Dot-matrix face (Ndot-style) + clean grotesk + mono | Retro-futurist | Dot face only for numerals and labels |
| T6 | Condensed grotesk (Druk, Akzidenz Condensed) + wide mono | Brutalist | Huge cropped title, tiny captions |
| T7 | Didone serif (Bodoni, Didot-style) + Helvetica body | Fashion, luxury | For dark or surreal sets |
| T8 | Instrument Serif + Inter Tight + DM Mono | Safe free default | When no licence |
| T9 | Lowercase brand sans + tiny uppercase tags | Technical, playful | Teenage Engineering-like |
| T10 | Spaced caps (8-12%) for CMF tags + light serif title | Quiet luxury | Small caps only |

Scales
| Element | Social 1080 wide | Deck 1920 wide |
|---|---|---|
| Hook / project title | 72-96 px | 72-120 px |
| Statement / slide headline | 64-80 px | 40-56 px |
| Body | >= 32 px (never < 30), <= 20 words, 3 lines, 28-38 characters per line | 28-36 px (never < 20), <= 40 words, 45-60 characters per line |
| Labels (exploded, anatomy) | 26-30 px | 20-24 px |
| CMF / spec tags | 22-26 px mono or caps | 16-20 px |
| Slide number, credit | 20-24 px | 16-18 px |
| Micro-label (caps) | - | >= 16 px (smallest text >= 1.5% of slide height) |

- LinkedIn document pages: body >= 36 px, <= 40 words.
- Hierarchy: headline > one-line deck > caption; a fourth level means split the slide. At most 2 type sizes plus caps labels per slide.
- Left-aligned, ragged right; centred only for cover, closing and single-statement slides.
- Tabular figures for specs, units in lighter weight, "mm" not "millimetres".
- Phone check: export at 30% zoom (about 324 px wide); if the hook or a label cannot be read, enlarge it or cut words.
- Type layout patterns: title top-left in the quiet third and caption bottom-right; vertical hairline with specs; giant cropped numeral as texture; museum-label stripe; never over a shadow that is the subject.

## Grid and whitespace
- Social: master canvas 1080x1440; content inside the central 1080x1350 (y 45-1395); 6 columns, 64 px margins, 24 px gutters. Nothing important in the outer 5%.
- Deck: 12 columns, 96 px (5%) margins, 24 px gutters, 8 px baseline. Social at 1080x1350 scales proportionally.
- Hang every text block from the same left column line as the images; caption 16-24 px from its image, same distance every time.
- Product in the lower two thirds, text in the empty top or side area. Text never sits on the product, across a texture, a gradient or a shadow. No drop shadows, outlines or scrims; if text must sit on a photo use the quietest flat area or a solid tile.
- Image sizes: max 3 per deck, all on grid fractions (1/3, 1/2, 2/3). Max 6 images on a slide (more is a contact sheet). Lineup 3-5; sketches 3-6 with one dominant at 2-3x the rest.
- Whitespace budget (share of frame the object's bounding box fills):
  - Editorial slides (hook, statement, quiet, macro-led): object 25-45%, 50-65% empty.
  - Cover, specs, lineup, exploded and other utility slides: object 60-70%.
  - Process and technical slides: 25-40% empty.
  - If there is no empty space, remove content; do not shrink it.
- Rhythm: alternate full-bleed and boxed, dense and quiet, wide / tight / blank. Never the same layout three slides in a row. At least 3 of 10 slides carry 0-3 words.

## Slide furniture
- Slide number `01 / 08`, same corner, same size on every slide; or a rotated folio on the left edge with the project name.
- Caption block (museum label):
```
Product name                 (regular, ink)
by Designer · 2026           (regular, grey)
Material · finish · dimensions (mono, grey, optional)
```
- Pill caption in an image corner for full-bleed images; hairline rules; spec table (Client / Type / Date / Credits in 3-4 columns) instead of paragraphs for credits.
- CMF tag row, mono or small caps, grey, under macro shots, optional 16-24 px swatch circles:
```
ALUMINIUM · ANODISED · SAND  |  OAK · OILED  |  PET FELT · GREY
```

## Annotations, callouts, dimension lines
Annotate one thing that matters, not every feature.
- Outline 2-3 px; dimension and extension lines 1 px hairline, mid-grey #8A8A8A on light so the outline reads first.
- First dimension line 40-48 px outside the outline, next ones 28-32 px apart; extension-line gap 4-6 px, overshoot 6-8 px; arrowheads or ticks/dots 8-10 px, consistent. Extension lines break where they would cross arrowheads. (start values)
- Dimensions sit outside the views, text centred above the line, horizontal where possible, units stated once ("all dimensions in mm"). Show only 3-5 dimensions (overall W x H x D, one key proportion, one detail), and only values the user supplied. One accent on the dimension the story is about.
- State the projection (first-angle ISO or third-angle US) when showing drawings. Orthographic views: same scale, aligned on shared axes, never rotated or rescaled between views.
- Leader lines: thin, straight, horizontal or 45 degrees, never curved; 3-4 px dot on the part; label at the free end, left-aligned, labels aligned on one vertical; lines never cross each other and cross the silhouette at most once; route through empty background.
- Labels: part + material or finish (+ one purpose phrase), max 6 words, <= 5 labels per social slide. Numbered legend 1-9 for exploded views with more than 6 parts.
- No shadows or glows on annotations. A scale cue (hand silhouette or scale bar) where size matters.
- Exploded artwork stays unlabelled when it is the hero; put labels on a separate plate (see shot-list.md).

## CMF board recipe
1. Left 55-60%: the product, one 3/4 hero in the colourway discussed, clean shadow.
2. Right 40-45%: a column of 3-6 swatch chips (circle or rounded rectangle, 96-128 px), each labelled role (Body / Accent / Control / Light), material, finish and process; colour codes (Pantone, RAL, NCS) only if provided.
3. Optional strip below: 1-2 macro photos of real material samples. Samples are the proof; never a hex-code grid.
4. Colourways: one product per page, same camera and light; a final lineup page on one sweep with shared shadows. 2-5 colourways per deck, 3-6 swatches each; name them like objects ("Chalk", "Basalt", "Moss"), code in the label.
5. Moodboard variant: 4-5 inspiration images + 2-3 named chips beside the hero.
6. Show gloss vs matte vs texture as side-by-side macro crops. One swatch-in-context image so the board is not abstract. Write the reason (cost, wear, priority, differentiation) in the caption.

## Artistic, not catalog

| Catalog | Editorial / gallery |
|---|---|
| Many products or views per page | One object, one idea per page |
| Uniform centred cut-outs, same size | Scale contrast: one huge, one small |
| White fill, flat light | Stone, shadow, plinth, material surface; light with a direction |
| Spec bullets beside the image | One sentence, then silence; specs on a separate quiet page |
| Same layout every page | Rhythm: loud/quiet, full-bleed/boxed, wide/tight |
| Label every feature | Annotate one thing |
| Hex colour squares | Real material samples, named colourways |
| Whole centred object always | Crops with intent: edge, corner, silhouette cut by the frame (5-10% crop reads deliberate, 1-2% reads as a mistake) |
| Every view because we have it | Selection: 1 hero, 1 macro, 1 use; cut the rest |
| Brand adjectives | Concrete nouns and numbers; credit and year in caption style |

Artistic tells to use: restraint (one object, one background, one light, 50-65% empty); partial views; real shadows and a believable surface; colour sampled from the object, matte and slightly desaturated; scale cues resolved once; a human trace (hand, fingerprint, sketch); rhythm and silence; museum-label type; honest process; editing over accumulating; consistency over novelty.
Ad tells to avoid: logo bursts, price, "NEW", feature-bullet icon rows, gradient glow or lens flare, floating cut-out with a generic drop shadow, headline banner, CTA on slide 1, neon backgrounds, bold or all-caps shouting, emoji, stock mock-ups, over-retouched shadowless object, same layout on every slide.
Test: cover the logo and caption; if it still looks like a gallery wall or magazine plate it is editorial, if it looks like a banner it is an ad.

## Recurring patterns (Behance and brand screenshot analyses)
1. One hero per frame, centred or on a clear third; ground is a quiet gradient or one flat sweep.
2. Dark gallery stage for statement pieces: one hard light, long falling shadow, 30-60% of the frame falls to near-black; light mode #E0E0E0-#F4F4F4.
3. Gradient sweep (black to blue-white, white to grey) so the object floats in atmosphere; keep one lit edge so the product never disappears into the dark.
4. Exploded: components along ONE axis, even spacing, assembly order, lighter or transparent shell on top; start frontal, then rotate to 3/4. Poster variant: floating part cluster overlapping giant type, covers only.
5. Cutaway without cutting: transparent shell, ghost/X-ray shader, or a shell hovering above internals.
6. Orthographic trio (left/front/right): pale grey line art on near-white, thin leader lines, one caption word per view.
7. Macro crops as detail grammar: equal squares with A/B/C labels, or two diagonal tight crops split by a hairline.
8. Type overlaps product only on covers and then as the largest element; light-weight display, tracked micro-caps, thin or light weights.
9. Furniture is minimal and systematic: rotated folio, pill captions, hairlines, 70 px margins, spec table on a dark strip.
10. Serial repetition reads as gallery: a pattern wall, a 3x3 grid, a pile; the repeating-pattern still of a component as wallpaper.
11. Tone-on-tone product on a backdrop of the same hue (the one-colour-family lesson works in any non-orange hue).
12. Fashion or portrait casting with the product small (5-15% of frame) only for mood slides; keep one lit edge on the object.
13. Alternate dense and quiet sections (in light packs, a light and a mid tone); never more than two same-tone sections in a row. Dark packs (D5, D9) stay dark throughout.
14. Frosted-glass text card overlapping the hero edge (use sparingly).
15. Index and recap slides may use a catalogue grid; the main language never.

## What to avoid
- Corporate case-study templates (nav tabs, brief/problem boxes, bubble charts, tilted photo cards, keyword clouds, CV slides) and tall single-image stacks with tiny text.
- Clip-art or stock next to a 3D product; circular call-out photo collages; over-labelled exploded views.
- Busy multi-colour backgrounds, 3+ accents, 3+ fonts, rainbow or neon gradients, glitch and chromatic aberration on technical pages (cinematic teasers only).
- Saturated single-colour backdrops with generic glossy 3D and floating particles (template look).
- Cookie, modal or price overlays inside artwork; type overflowing on mobile.
