# D1 Quiet Rams — style pack

Choosing this pack sets every rule below for the whole carousel or deck. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: audio, tools, appliances, deck openers, any product meant to read as "pure".
- **Avoid when**: the brief needs emotion, nightlife or novelty.
- **Dominant decision**: restraint. Light is soft and even; the object's proportions are the story.
- **Accent slide allowed**: D10 Material Study (one CMF slide).

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #E8E6E1 | paper grey |
| Ground variant | #D6D3CB | warm grey |
| Plinth / secondary | #BFBDB8 | stone |
| Captions, rules | #6E6D69 | mid grey (text >= 24 px, on paper grey only) |
| Type | #2B2B2A | ink |
| Accent (10%) | product colour only (example olive #6B7A4B) | on one part, numeral or hairline |

## Light and grade
- L1 big soft top-left: 120×120 cm softbox at 10-11 o'clock, 45° up, about 1× product size away; white card fill at 3 o'clock; no rim.
- Plus one wide strip behind the product for a subtle wall gradient; backdrop 1 stop darker in one corner.
- Grade: AgX Base Contrast (Blender 5.1 has no "Medium Contrast" look; Base is the middle one), black point 4-6%, 5200-5600 K neutral light AND neutral white balance, saturation -10%, 2% grain.
- Tested on LUMEN RIBS (2026-12-20): key 1.2 m square at 45° elevation, 200 W, no rims; hero camera 10° above; lit shots dim the world to 12% so the shade glows without blue spill. Judge the wood under this neutral light: if it reads grey, fix the material (albedo), never warm the light.
- Detail kit: **precise** (css/details.css): closed 15° arrowheads, 1.5 px lines, sans numbers, units in ink-2.

## Set, materials, camera
- Grey seamless sweep, one rule line, optional 3-tile plinth. No props.
- Materials it flatters: matte ABS, anodised aluminium, light wood, grey fabric; soft bevels, clear seams.
- Camera: 85-135 mm, f/8, hero 25-30° off axis and 10-15° above; orthographic profile for the form slide.

## Type
- T2: Neue Haas Grotesk or Helvetica Now Display, one family at 3 sizes; JetBrains Mono for specs. Free fallback: Inter Tight + DM Mono.
- Sentence case; caps only for micro-labels. Regular and medium weights only.

## Grid and layout
- 6-column social grid, 64 px margins; title top-left in the quiet third, spec column on a vertical hairline at the right.
- Object 25-40% on editorial slides, 60-70% on cover/specs; centred on the lower third.
- Same background on every slide; at most one D10 macro slide as contrast.

## Shot-list emphasis
Lead with orthographic profile and hero 3/4. Sequence: hero → front/side/top ortho at one scale → controls macro → exploded (line-led, thin outlines) → in hand → one quiet empty slide → lineup → close.

## Motion
Turntable, 8-10 s per 360°, constant speed, light fixed to the world; no text.

## Caption tone
Factual, short, numeric. Example: `Radio R1. One dial, one speaker, nothing else. Aluminium, anodised. Design: [name] · 2026`.

## Pack quality gate
- [ ] No props anywhere in the set.
- [ ] Every surface shows a soft gradient (no flat even light).
- [ ] Specs set in tabular mono, units lighter.
- [ ] The accent colour appears on one element per slide at most.

## Render prompt
`product on a seamless warm grey backdrop, large soft top-left key, subtle gradient wall, matte ABS and anodised aluminium, 85 mm, f/8, centred on lower third, 4:5, calm Rams-like minimalism, no props, no orange cast.`

## References
- Vitsoe / Dieter Rams — https://www.vitsoe.com/dieter-rams (grey backgrounds, archive photography)
- Design Museum: Dieter Rams — https://designmuseum.org/designers/dieter-rams
- Jasper Morrison — https://www.jaspermorrison.com/ (plain documentation as confidence)
- Ronan & Erwan Bouroullec — https://www.bouroullec.com/ (sparse grid of objects)
