# D22 Outdoor Rugged — style pack

Choosing this pack sets every rule below for the whole carousel or deck. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: portable lighting, speakers, power, outdoor furniture, bottles and tools; products built to get wet, cold or dirty.
- **Avoid when**: fragile, glossy or indoor-only objects; quiet luxury (use D12 or D9).
- **Dominant decision**: weather. Real terrain and real weather are the set; the product survives them.
- **Accent slide allowed**: D10 (one CMF slide on a rock or slate surface). No light-studio packs mixed in.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #4A5058 / #2F3A33 | wet slate / pine shadow |
| Atmosphere | #C9CED1 | fog |
| Set (30%) | #5E6B4F / #2C3E57 | moss / blue-hour sky |
| Type | #EDEBE6 on dark, #1C1F22 on fog | bone / ink |
| Accent (10%) | product colour, or #C6E03A signal lime / #5FB8C9 glacier cyan | one hi-vis detail |

Never safety orange, rust, terracotta or sunset amber, even though gear brands use them.

## Light and grade
- Default: overcast. HDRI only (Poly Haven Misty Pines or Fouriesburg Mountain Cloudy), strength 0.8-1.2, no sun lamp; soft wrap, low contrast.
- Blue hour: Sky Texture (Nishita) with sun elevation -2 to -6°, or a dusk HDRI cooled to 7000-8000 K; the product's own light (lantern, LED) at 4500-5000 K, never below 4000 K, so it reads warm-white, not amber.
- Add volume: World Volume Scatter density 0.002-0.01 for mist; rain = particle streaks with motion blur, or water drops on the product (displacement + glass shader).
- Grade: AgX Base Contrast, black point 3-5%, 5800-7000 K, saturation -15% on landscape, product untouched, 3-5% grain.

## Set, materials, camera
- Real ground geometry under the product: scanned rock, moss, gravel, wet wood; HDRI only for the distance. Contact point always wet, dusty or mossy.
- Props: one rope, one boot, one hand; never a full person posing.
- Materials it flatters: anodised aluminium, rubber overmould, ripstop, powder coat, glass-filled nylon.
- Camera: 35 mm low at ground level for heroes (horizon low or cropped out); 85 mm f/2.8 for macro with background mist; drone-like top-down for furniture layouts.

## Type
- Condensed or sturdy grotesk in caps for headlines (GT America Condensed, Founders Grotesk Condensed) + mono for specs (JetBrains Mono). Free fallback: Barlow Condensed + Barlow + JetBrains Mono.
- Headlines: three short beats with full stops (`LIGHT. WATER. COLD.`). Body sentence case.
- Text on fog or slate panels; never over textured rock.

## Grid and layout
- Full-bleed landscape slides with a solid slate or fog band (20-25% height) carrying text.
- Object 25-45% of frame in context slides, 60-70% on cover and specs.
- Spec slide: product cut out on fog #C9CED1 with IP rating, runtime, weight as big numerals.
- Field-notes slide allowed once: coordinates, altitude, temperature in mono.

## Shot-list emphasis
Lead with the product in terrain. Sequence: hero on wet rock in mist → in use (hand, at rest in camp) → durability macro (drops, frost, dust) → product lighting the scene at blue hour → specs cut out on fog → lineup on a slate slab → close in landscape.

## Motion
Weather loop, 4-6 s: mist drifting, rain streaking, product still and sharp. Alternative: blue-hour switch-on, product light fades up over 2 s while sky darkens.

## Caption tone
Plain, physical, numbers first. Example: `Lantern F2. 40 hours, IP67, 380 g. Tested in rain at 2 °C. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/lifestyle-action-ANALYSIS.md (file numbers refer to that folder).
- Dark products: one soft top rim on dark rock, dark-on-dark, is the hero recipe (13).
- Water on the product itself: droplets or mist on its surface, not only on the ground; the contact surface is wet or textured (02).
- The product's own cyan emission is the accent, under about 5% of the frame (05).
- No faces; hands or clothing only (04, 14).
- No fire, flame or campfire light; no warm wood, granite or plaid: they read orange (bad-01, bad-02, 12).
- Context slides: object at least 30% of the frame (25% reads small, 01; good heroes 35-55%, 02, 13).

## Pack quality gate
- [ ] Product sits on real geometry; contact point dirty, wet or mossy, never floating on an HDRI.
- [ ] No orange anywhere: sample sky, lantern glow and rock; hue 10-40° at saturation > 25% gets cooled or desaturated.
- [ ] Weather visible in at least 2 slides (mist, rain, drops, frost).
- [ ] Landscape frames the product; nothing in the set competes for the eye.

## Render prompt
`rugged portable lantern on wet granite in a misty pine forest, overcast soft light, fine water drops on the housing, moss at the contact point, cool slate and moss palette, 35 mm low angle, f/4, 4:5, natural light, light grain, no sunset, no orange.`

## Web launch page
- Hero: full-bleed weather loop (mist or rain, 6 s, muted, poster frame for slow connections); product 30-40% of frame, three-beat caps headline in the slate band, one CTA.
- Scroll sequence: terrain hero → durability proof (scroll-scrubbed drop or frost macro) → product lights the scene (blue hour, scroll darkens the sky) → spec numerals on fog → field notes strip → colourways on slate → CTA.
- Section rhythm: alternate full-bleed landscape and calm fog sections 1:1; one data section per two image sections; never two text sections in a row.

## References
- Goal Zero — https://www.goalzero.com/ (three-beat caps claims, field heroes)
- Helinox — https://www.helinox.com/ (outdoor furniture heroes, neutral + one bright colourway)
- BioLite — https://www.bioliteenergy.com/ (lanterns and power in camp and trail scenes)
- Alex Waber — https://alexwaber.com/ (Arc'teryx; the quiet in-between moment)
- Michael Mueller Fotografie — https://www.michaelmuellerfotografie.com/ (natural light and weather as the set)
- Danthree Studio — https://www.danthree.studio/ (outdoor furniture placed on a CGI coast)
