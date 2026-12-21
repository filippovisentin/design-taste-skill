# D23 Kinetic Sport — style pack

Choosing this pack sets every rule below for the whole carousel or deck. Shared mechanics (grid, type scales, annotation, caption order, base quality gate) stay in visual-system.md, narrative.md and SKILL.md; where they differ, this pack wins.

- **Pick when**: sport and fitness gear, wearables, earbuds and headphones, bikes and scooters parts, any product sold on speed, lightness or performance.
- **Avoid when**: furniture, calm homeware, heritage objects (use D12 or D2); the product has no performance claim.
- **Dominant decision**: speed. The product is frozen and sharp; the world moves around it.
- **Accent slide allowed**: none from other packs. The accent colour is the pack's own.

## Palette (60 / 30 / 10)
| Role | Hex | Name |
|---|---|---|
| Ground (60%) | #0E0E0F or #F5F5F2 | track black or chalk (pick one per set) |
| Surfaces (30%) | #8A8D91 / #2A2C30 | concrete / asphalt |
| Type | #F5F5F2 on black, #0E0E0F on chalk | — |
| Accent (10%), pick ONE | #D4FF3A volt / #2B5BFF electric blue / #E5007E magenta | speed lines, numerals, one product detail |

Never orange, red-orange or coral as the accent; grade running tracks and courts to grey or blue.

## Light and grade
- Strobe-style hard key: small area light (10-20 cm) at 45° high, plus one or two hard rim strips; fill 1:6. Reads as freeze-flash.
- Optional accent gel on the backdrop only, in the chosen accent hue.
- Grade: AgX High Contrast (or Punchy look), black point 1-3%, 5600-6500 K, clarity up, 4-6% grain.
- Motion blur (Cycles): Motion Blur on, shutter 0.5-1.5 frames; animate the world (set, speed-line planes, particles) past a static product so only the world smears. Pan look: animate camera and product together, set static.
- Speed lines: thin emissive planes in the accent colour moving fast across frame, or a Directional Blur node on a mask that excludes the product.
- Frozen splash or chalk burst: particles at shutter 0.05-0.1 frames; product layer composited sharp on top.

## Set, materials, camera
- Seamless or abstract set (track lines, gym rubber, concrete) or an athlete fragment: a wrist, an ear, a stride.
- Materials it flatters: knit, TPU, carbon fibre, matte soft-touch plastic, anodised colour.
- Camera: 24-35 mm very close and low, or 135 mm compressed; one diagonal per slide (light arc, body line or a tilt of 8-15° on at most a few slides); crop the person, not the product (product crop 10-20% only on abstract slides) except on the cover and specs.

## Type
- T6-style: Druk Condensed or Knockout for titles and numerals + Neue Haas Grotesk text + mono for data. Free fallback: Anton + Inter Tight + JetBrains Mono.
- Titles in caps, giant, may be cropped by the frame edge or run behind the product (never over it). Condensed only >= 48 px on 1080 canvas.

## Grid and layout
- One diagonal per slide, same angle (8-15°) across the whole set; type baselines may follow it.
- Object 50-75%, often cropped; big numeral slide allowed (`212 g`, `0.8 s`, `IPX7`).
- Swipe continuity: speed line or blur exits one slide and enters the next at the same height.

## Shot-list emphasis
Lead with speed. Sequence: frozen hero with world blur → athlete fragment in use → performance numeral slide → macro of the grip or vent with blur in the background → exploded or feature callouts on chalk → colourway strip → close with the claim.

## Motion
Whip and freeze, 3-5 s: whip pan with blur, hard stop on the sharp product, numeral slams in. Cut on beat; total length under 8 s for Reels.

## Caption tone
Short, imperative, numbers. Example: `Earbud K1. 4.1 g. Stays in at 18 km/h. Design: [name] · 2026`.

## Eye rules (taste pass, 2026-12-19)
Evidence: references/evidence/lifestyle-action-ANALYSIS.md (file numbers refer to that folder).
- Volt #D4FF3A is the first accent; apply it to the whole product, not a detail. No secondary accent (05, 18, 19).
- Speed recipe: a white light arc behind the product on black (emissive torus or curved plane, strength 20-40). Cheaper and better than speed-line planes (18, 19).
- Motion blur: only the far part of the product or the world smears; the near edge never does (13, 18).
- Lifestyle slides crop the person, never the product; the product stays whole. Product crop only on abstract slides (07, 16).
- One diagonal per slide, from light, body or tilt; none of the good frames uses a Dutch angle on every slide (18, 19 vs 15).
- Spec slide default: chalk ground with about 70% negative space (05).
- No coral, orange or skin-toned props or clothing in frame (bad-01).

## Pack quality gate
- [ ] The product itself is sharp in every frame; blur only on world, trails and secondary parts.
- [ ] One diagonal angle and one accent colour across all slides.
- [ ] Every claim has a number.
- [ ] No orange, red-orange or coral: check tracks, skin-adjacent surfaces and gels.

## Render prompt
`frozen performance earbud in sharp focus, background streaking with motion blur, thin volt speed lines, hard strobe key with rim light, black seamless, white light arc behind the product, 35 mm close and low, tight crop, 4:5, high contrast, no orange.`

## Web launch page
- Hero: product enters with a whip-pan blur and locks sharp in under 1 s; giant condensed claim cropped by the viewport; volt CTA.
- Scroll sequence: speed hero → numeral strip (scroll-counting numbers) → feature chapters, one per screen, each with its own motion loop → athlete fragment video → exploded view on chalk → colourways → CTA.
- Section rhythm: fast-slow-fast: two kinetic full-bleed sections, then one calm chalk data section; respect prefers-reduced-motion (swap loops for stills).

## References
- ManvsMachine — https://mvsm.com/ (Nike Air Max CGI systems and kit of parts)
- MvsM Air Max Day 2018 — https://www.itsnicethat.com/news/manvsmachine-air-max-day-2018-graphic-design-160418 (type as frame, saturated accents on grey)
- Builders Club x Beats 360 — https://www.adsoftheworld.com/campaigns/builders-club-x-beats-360 (live action + CGI, one motif)
- FutureDeluxe, Powerbeats Pro 2 — https://www.adsoftheworld.com/campaigns/powerbeats-pro-2 (chapters per feature, data as visual driver)
- Tim Tadder — https://timtadder.com/blog/the-art-of-sports-photography (defined light, athletic action)
- SLR Lounge motion blur — https://www.slrlounge.com/artistic-motion-blur-in-the-studio-how-i-shot-and-edited-it/ (blur + freeze, rear curtain)
