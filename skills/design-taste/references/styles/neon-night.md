# D24 Neon Night — style pack

Choosing this pack sets every rule below for the whole carousel or deck. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: gaming peripherals, LED and smart lighting, audio, products with their own light (LED strips, screens, glowing logos), night-use objects.
- **Avoid when**: natural materials and calm homeware (use D12); the product has no light and no gloss to catch it (use D9 Midnight Editorial for pure rim light).
- **Dominant decision**: emission. Coloured light from the product or practicals paints the scene; reflections double it.
- **Dark pack**: use for the whole set; never one neon slide among light ones. No accent slide from another pack.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #07080C / #0E1426 | night black / deep navy |
| Surfaces (30%) | #1A1D24 | wet asphalt / gloss black |
| Type | #F2F4F8 | cold white (secondary #A9B0C0, >= 24 px) |
| Glow pair (10%): one lead (~8%) + one support (~2%, practicals only) | #19E3FF cyan · #FF2BD6 magenta · #7A4DFF violet · #B6FF3B lime | product light + practical |

Max two glow hues + white per set. Never amber, sodium orange, red-orange or red glow; no rainbow RGB. Coloured glow is this pack's decision; a white rim with no glow is D9 Midnight Editorial.

## Light and grade
- Emission first: LED strips and product lights as Emission shaders (strength 5-30) plus matching coloured area lights so they actually light the set.
- Split: hue A from one side or the front, hue B from the back or the other side; one cold-white rim (L4) to hold the silhouette.
- World: near black, or Shanghai Bund / Zwinger Night HDRI at 0.1-0.3 for reflections only, white balance pushed to 7000-8000 K and warm lamps desaturated.
- Haze: World or box Volume Scatter density 0.01-0.03 so beams read; wet floor = roughness 0.05-0.15 broken by a noise texture into puddles.
- Compositor: Glare node Fog Glow (threshold ~1, size 7-9) + optional Streaks at low mix; lower world, not lamps, if bloom is too strong.
- Grade: AgX High Contrast, black point 0-2%, keep saturation on glow only, 2-3% grain.

## Set, materials, camera
- Wet street, concrete alcove, glossy black desk, glass block wall; one practical (light bar, tube, sign shape) in the second hue.
- Materials it flatters: gloss and frosted plastic, smoked acrylic, anodised metal, glass, knit fabric over LEDs.
- Camera: 50 mm low over the wet floor for heroes (reflection in frame); 100 mm f/2.8 for LED macro with bokeh from practicals.

## Type
- Wide or technical grotesk (Neue Machina, Monument Extended or PP Neue Montreal) + mono for data; dot-matrix only for numerals. Free fallback: Space Grotesk + JetBrains Mono.
- Type in cold white; glow colour only for one keyword or a thin rule. No glow effects on body text.

## Grid and layout
- Object 40-60%, centred or on the reflection axis; text in the darkest quadrant, never on bloom.
- Light-is-the-logo slide allowed once: product off vs on, same framing.
- Every slide keeps the same two hues on the same sides so the swipe feels like one space.

## Shot-list emphasis
Lead with the product's own light. Sequence: hero glowing on a wet floor → off/on pair → LED macro with bokeh → product in a dark desk or room scene → specs in cold white on navy → lineup lit by its own LEDs → close on a single glow.

## Motion
Power-on, 3-5 s: scene dark, product LED sweeps on, reflection follows, haze catches the beam. Alternative: slow dolly over the wet floor, 6 s.

## Caption tone
Cool, precise, a little cinematic. Example: `Light bar N3. 16.8 M colours, 2 ms response. Built for the late shift. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/lifestyle-action-ANALYSIS.md (file numbers refer to that folder).
- Tint the room, not only the product: a wall or haze in the lead glow hue gives the set its mood (03).
- Hue budget: one lead hue about 8% of the frame, one support hue about 2%, used only as a practical (12, 15).
- Gloss floor with reflection streaks is the default depth cue, ahead of a wet floor (01, 02).
- Set every product lighting profile to one hue before rendering: no per-key rainbow RGB, even if the product ships that way (bad-02).
- No red keycaps or legends, no flame or lava on screens, no amber dial glow (bad-01, bad-03, 01).
- Light-as-logo slide: pair the on state with the off state in the same framing (02, 03).
- Evidence is thin (5 good frames): revisit after a Behance pass on wet-street neon and LED-strip renders.

## Pack quality gate
- [ ] Two glow hues maximum + white; same sides across the set.
- [ ] No amber, sodium or orange light: sample HDRI lamps, reflections and bloom.
- [ ] Real blacks (0-2%) with silhouette readable; product edges not lost in bloom.
- [ ] Text on dark only, contrast >= 4.5:1; no glow on text.

## Render prompt
`gaming headset glowing with cyan LEDs on a wet black floor, magenta light bar behind, thin haze catching the beams, mirror-like reflection, deep navy night, 50 mm low angle, f/2.8, 4:5, high contrast, premium, no orange, no rainbow.`

## Web launch page
- Hero: page loads black; the product powers on (2 s), glow and reflection appear, headline fades in cold white; dark mode only.
- Scroll sequence: power-on hero → off/on scrubbed by scroll → light zones (each section lights a different LED zone) → specs on navy with mono numerals → in-room scene → colourways lit by their own LEDs → CTA with a thin glow rule.
- Section rhythm: long dark sections, glow used as the section transition; one bright moment per screen; reduced-motion users get static on/off pairs.

## References
- Liam Wong, TO:KY:OO — https://www.thisiscolossal.com/2016/05/the-neon-glow-of-tokyos-night-life-captured-by-liam-wong/ (neon-noir night city)
- Geoff Ang x CUM Creative for Razer — https://fstoppers.com/bts/how-commercial-photographer-geoff-ang-shot-razer-campaign-308404 (edge-lit plates + composited CGI glow)
- Nanoleaf — https://nanoleaf.me/ (light products sold through desk and gaming scenes)
- Govee — https://us.govee.com/ (gaming light bars, coloured backlight)
- imeshh lighting tricks — https://imeshh.com/blog/pro-lighting-tricks-to-instantly-boost-your-renders (dusk HDRI, stacked Glare nodes, cool rim)
- Poly Haven Shanghai Bund — https://polyhaven.com/a/shanghai_bund (neon reflections HDRI; cool its warm lamps)
