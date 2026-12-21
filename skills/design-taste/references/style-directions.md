# Style directions — pick one style pack

Decision rule: style first, rules follow. For every project pick ONE style; its pack in `styles/` decides palette, light, set, materials, camera, type, layout, shot-list emphasis, motion, caption tone and extra quality-gate items. Product type only suggests styles; the chosen style decides. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where a pack differs, the pack wins.

One idea behind every pack: a catalogue image shows the object; an editorial image shows a decision. Every image carries ONE dominant decision (a light idea, a set idea, a colour idea or a crop idea); everything else stays quiet.

Contents
- Pick a style (selection table, rules; D1-D12 quiet and editorial, D13-D24 graphic, editorial-fashion, technical, lifestyle)
- Lighting recipes L1-L9 and shaping rules (shared vocabulary; each pack repeats its own setup)
- Palette safety

Type codes (T1-T10) are defined in visual-system.md and spelled out in each pack; D13-D24 name their own faces (licensed first, free Google fallback loaded by templates/css/packs.css). Hex values are design choices, checked to avoid orange, terracotta, coral, rust and peach. Warm greys and sand are neutral. The object's own CMF is always the accent.

## Pick a style

| Product / brief (suggestion only) | Style pack | Light | Type | Tone |
|---|---|---|---|---|
| Audio, tools, appliances, "pure" objects | D1 Quiet Rams — styles/quiet-rams.md | L1 | T2 | light |
| Premium object, launch hero, sculptural | D2 Gallery Plinth — styles/gallery-plinth.md | L3 | T1 | light |
| Wearable, earbuds, wellness tech | D3 Soft Tech — styles/soft-tech.md | L1 big | T4 | light |
| Transparent electronics, lab, bottles, lamps | D4 Translucent Lab — styles/translucent-lab.md | L5 + L2 | T5 | light |
| Synths, retro-inspired hardware, gaming | D5 Retro-Futurist Chrome — styles/retro-futurist-chrome.md | L2 + L8 | T5 / T9 | dark |
| Rugged, industrial, bags, tools | D6 Brutal Concrete — styles/brutal-concrete.md | L3 | T6 | light |
| Campaign concept, social cover | D7 Surreal Still Life — styles/surreal-still-life.md | L1 + one odd light | T7 | light |
| Vases, lamps, ceramics, carousel cover | D8 Shadow Theatre — styles/shadow-theatre.md | L7 | T10 | light |
| Premium dark electronics, watches | D9 Midnight Editorial — styles/midnight-editorial.md | L4 | T3 / T7 | dark |
| CMF stories, "three finishes" | D10 Material Study — styles/material-study.md | L3 + L1 | T2 | light |
| Colourways, poster-like launch | D11 Colour Block — styles/colour-block.md | L1 hard-ish | T4 / T6 | light |
| In-use, interiors, furniture, tableware | D12 Domestic Daylight — styles/domestic-daylight.md | L6 | T3 | light |
| Playful homeware, colourways, youth or gift launch | D13 Pop Maximal — styles/pop-maximal.md | L1 hard (small key) | League Spartan display | light |
| One iconic silhouette, poster cover, B2B trade deck | D14 Swiss Poster — styles/swiss-poster.md | L1 (cutout) | neo-grotesk, Archivo | light |
| Process, making-of, small-batch, handmade feel | D15 Cut-and-Paste Collage — styles/cut-and-paste-collage.md | L1 (transparent) | Courier Prime + grotesk | light |
| Furniture, lamps, objects with character, magazine feature | D16 Flash Editorial — styles/flash-editorial.md | L9 | grotesk | light |
| Premium/luxury furniture, lighting, audio, hands or model | D17 Luxury Campaign — styles/luxury-campaign.md | L1 low key + L4 | Bodoni Moda serif | dark |
| Editions, prototypes, collectable series, retro electronics | D18 Archive Catalogue — styles/archive-catalogue.md | L1 flattened (record light) | IBM Plex Sans/Mono/Serif | light |
| Geometry and dimensions are the story, system products | D19 Blueprint — styles/blueprint.md | L1 + L2 | grotesk + JetBrains Mono | dark (cyanotype) or light (paper) |
| Modelled interior, mechanism, "how it works" | D20 Cutaway Technical — styles/cutaway-technical.md | L2 + L1 | grotesk + mono | light (dark variant) |
| Families, modular systems, variants, specifier decks | D21 Industrial Catalogue — styles/industrial-catalogue.md | L1 even | neo-grotesk + IBM Plex Mono (tabular) | light |
| Portable light, speakers, outdoor gear built to get wet | D22 Outdoor Rugged — styles/outdoor-rugged.md | overcast HDRI / blue hour | Barlow Condensed | dark |
| Sport, fitness, wearables, earbuds, speed claims (never furniture) | D23 Kinetic Sport — styles/kinetic-sport.md | hard strobe key + rim | Anton condensed | dark (chalk variant light) |
| Gaming, LED and smart lighting, products with their own light | D24 Neon Night — styles/neon-night.md | emission + coloured area lights + cold rim | Space Grotesk | dark |

Rules
- ONE style per carousel or deck. Read only that pack file.
- Each pack names the one contrasting style it allows on a single accent slide (usually D10 for CMF, D8 or D11 for one cover or colourway). Dark packs and dark variants (D5, D9, D17, D19 cyanotype, D22, D23 dark default, D24) allow none: the whole set stays dark.
- Variants: packs with a light and a dark variant (D19 cyanotype or drafting paper, D20, D23) use ONE variant for the whole project.
- D14: the product name may sit BEHIND the product (product overlaps the type), never on top of it.
- D21 is the explicit exception to "artistic, not catalog": the catalogue is its language; max 6 cards per slide, one 9-card index slide at most.
- D23 is never used for furniture. D24 = coloured glow from the product's own light; D9 = white rim light only, no glow. D11, D13 and D24 exclude red as well as orange.
- Lighting products: one "lit" slide in low key (the light switched on) is allowed as the accent slide in any light pack, because the light is the product. Keep the set neutral; the warm glow belongs to the product and must not spill an orange cast onto the set.
- If the product is orange, red or coral itself, use a neutral pack (D1, D2, D10): the product carries the colour, the set stays neutral.
- State the chosen style to the user in one line with the reason (product type + mood). If two packs fit equally, offer both in one line and take the first unless the user picks.
- Every render prompt says 4:5: render on the extended 3:4 canvas (2160×2880) and crop to 4:5 or 3:4 (shot-list.md, Render production).
- A pack's object-fill values override the defaults in visual-system.md.
- Changing style mid-project means re-checking every slide against the new pack.

## Lighting recipes

Principles
1. Big and close = soft; small and far = hard. Soft: light edge >= 1x the product's longest side, 0.7-1.5x product size away. Hard: light edge <= 0.15x product size, 3-5x product size away. (start value)
2. Light the shape: a gradient on every surface reads as form. Flat even light reads as catalogue; controlled falloff reads as editorial.
3. Key brighter than fill (1:2 soft tech, 1:4 to 1:8 drama). Reflective materials (metal, glass, gloss) are lit by what they reflect: put strips and flags in the reflection, not on the object.
4. Add a faint HDRI for bounce, a clear primary direction, caustics for glass. Gobos work in Cycles through light node textures; EEVEE ignores them.
5. Three-point is the floor, not the ceiling: lead with one recipe and add only what it needs.

| # | Recipe | Setup (camera at 6 o'clock) | Use |
|---|---|---|---|
| L1 | Big soft top-left (default) | Key 120x120 cm softbox at 10-11 o'clock, 45 deg up, ~1x product size away; white card fill at 3 o'clock; no rim; backdrop lit by spill only so it falls off | Hero, lineup, calm editorial |
| L2 | Gradient wrap | Two strips 30x150 cm at 9 and 3 o'clock, slightly behind the subject plane (100-120 deg), key strip +1.5 stops; optional low top softbox | Metal, glass, curved plastic |
| L3 | Raking hard light | One small hard source (area 0.05-0.15 m or sun lamp 0.5-1 deg) at 80-90 deg to lens axis, 10-25 deg above table; fill 1:8 or darker | Texture, relief, long graphic shadow |
| L4 | Rim-only | Two strips behind at 7 and 5 o'clock (100-135 deg), faint top softbox, black backdrop, black flags, small front bounce card at 5-10% | Dark tech, audio, watches |
| L5 | Backlit translucency | Large softbox or emissive plane behind (or under acrylic), ~1x product size; front fill 10-20%; transmission + volume absorption, low subsurface | Frosted plastic, glass, resin, lampshades |
| L6 | Window light | Window-shaped area light ~1.2x1.8 m from 8-9 o'clock, 5000-5600 K, optional frame gobo, floor bounce, faint cool sky fill | In-use, linen, wood, ceramics |
| L7 | Shadow-as-subject | Small hard source low and to the side, gobo (leaf, blinds, arch, slit) 30-60 cm from it, product in a wall-floor corner | Pure forms, gallery sets |
| L8 | Colour wash split | Neutral white key; two gels (backdrop + rim) in the product's CMF hue family, saturation < 40%; never orange or coral gels | Flat-accent, retro-futurist |
| L9 | Direct flash | Bare small source (3-5 cm) on the lens axis, 10-20 cm above the camera, aimed at the object; ambient 1.5-2.5 stops under; hard shadow tight behind and slightly below the object; no softbox, no fill card | D16 Flash Editorial only |

Shaping rules
- Falloff: backdrop 1-2 stops darker at one corner, made by light (gradient emission or flagged spill), not by post.
- White on white: keep a thin shadow side or a dark card reflected in the edge; do not blow the highlight.
- Contact shadow: always a tight dark occlusion where object meets surface plus a wider soft shadow. No floating without intent.

## Palette safety
- Sample the background: if its hue is between 10 and 40 degrees at saturation > 25%, desaturate it to neutral warm grey.
- Orange appears in studied brands (Teenage Engineering, Trozk, Margin): study-only colour. Copy their light, grain and framing, never their hue as UI or set accent.
- Palette discipline 60/30/10: 60% neutral backdrop, 30% product, 10% accent from the product's CMF.
