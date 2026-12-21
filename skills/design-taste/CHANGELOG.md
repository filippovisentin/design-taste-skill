# Changelog

## v4.6 (2026-12-21) - technical line for technical slides
- shot-list.md: technical slides use a technical line (heavy mask contour, constant-width visible edges, dashed hidden internals, ISO 128 centre line, front and side at one scale and height, drafting-kit dimensions in the type colour), not the crayon texture. Learned on the AIRFORM black + cobalt carousel, where the user rejected crayon lines on the exploded and dimension slides.

## v4.5 (2026-12-21) - line drawings from the 3D model
- shot-list.md: new section "Line drawings from the 3D model" (Freestyle with holdout surfaces, separate line sets for hardware and membranes, edge marks for smooth fillets, silhouette-mask contour, ortho elevation for dimensions). Learned on the AIRFORM black carousel: the first drawings traced from render outlines had specks, a broken arch and a flat base, and the user called the details random.
- New templates/line_texture.py: mask contour, speck and short-mark removal, crayon grain at 2x final size.

## v4.4 (2026-12-21) — two finished carousels, AI video lessons
- Two carousels made end to end with the skill: LUMEN RIBS in quiet-rams (precise kit) and AIRFORM in pop-maximal (graphic kit), 8 slides each at 1080 × 1440; check.py OK 16/16, typeset clean, taste means 4.1 and 4.2. Web preview of both: `posts/preview.html`.
- New templates/place.py (from the posts work): product boxes for an alpha render placed on a slide; README section with the `.safe` offset, display-face inset and the bbox.py limit on saturated sets.
- shot-list.md: Blender white-balance direction (higher = warmer), lit products in front of a real dark wall, emitters off in exploded states, last-resort warm-hue fix.
- shot-list.md: new section "AI video from renders" (Google Flow / Veo frames-to-video): good for real hands, bad for shape changes and mechanisms; describe kept geometry; full-res side-by-side, colour and cut checks; no crossfade into a moving camera.

## v4.3 (2026-12-20) — details: symbols, numbers, dimension marks; two styles tested in Blender
- New references/details.md: none of our fonts has U+2300 (diameter sign) or U+202F, so the sign is drawn (SVG mask, 3 weights) and unit gaps are margins; typesetting table (⌀, units, ×, en dash ranges, minus, primes); ISO 129 based dimension ends; six detail kits mapped to all 24 packs; gate items. Linked from SKILL.md (step 8 checklist + reference list) and product-sheet.md.
- New templates/css/details.css (linked by every template): `.dia`, `.u`, `.x`, `.rng`, tabular figures, kits precise / drafting / architect / editorial / graphic / field via CSS variables, `data-detail` to force a kit. templates/css/dims.css rewritten on the kit variables (clip-path ends, extension stubs, number in a line gap, number above the line). New templates/js/details.js (gap width for the editorial kit).
- New templates/typeset.py: lists and fixes Ø letters, "x" sizes, glued units, hyphen minus and ranges (skips tags, CSS, dates, codes). Templates fixed (04-exploded, 02-specs); check.py OK in quiet-rams, pop-maximal, blueprint.
- AgX look name fixed in 13 packs and shot-list.md: "Medium Contrast" does not exist in Blender 5.1, now "Base Contrast" (vault style notes and Colour grading mirrored).
- Styles chosen for the two test products: LUMEN RIBS = quiet-rams (precise kit), AIRFORM = pop-maximal (graphic kit). quiet-rams.md: AgX Base Contrast (5.1 has no Medium Contrast), neutral light and WB, tested light recipe. pop-maximal.md: Khronos PBR Neutral + look None, small far key, wall wash, camera-ray bleed control, lit WB 3400 K. shot-list.md: five new Blender lessons (look names, albedo check under neutral light, lit-shot WB, saturated sets, orthographic dimension renders).
- Tests: `test-lumen/export/detail-kits-01.png` (six kits on one render), `lumen-dims-01.png`, `test-airform-pop/export/airform-pop-dims-01.png` (AIRFORM measured on the model: 356 × 150 × 503 mm, base ⌀ 150). check.py OK on all.

## v4.2 (2026-12-20) — product presentation field study
- Field study of data sheets and small studios (Santa & Cole, Louis Poulsen, Flos, Lambert & Fils, KASCHKASCH, BIG-GAME, Muller Van Severen, Note, Analogue, FRAMA, Form Us With Love): vault note `40 Analyses/Product presentation field study.md`, 30 images in `90 Attachments/field-study/`, new rule notes `Product sheet anatomy` and `Product in space`.
- New references/product-sheet.md: sheet anatomy, dimension image, zoom-in triplet, context ladder, cluster lineup, product in space. Linked from SKILL.md (reference list + step 4).
- New templates/deck/04-dimensions.html + css/dims.css (arrows on the image, ruled label stacks) + templates/dimbox.py (crops to the product box with no margin, finds the body without a cord or stem, prints aspect and --dim-* values). Tested on LUMEN RIBS front ortho (test-lumen/): sizes measured on the model (shade Ø 661 × 452 mm, canopy Ø 130 mm), pixel scale H/W agree within 0.5 %; check.py OK on the test and the template.

## v4.1 (2026-12-19) — AIRFORM end-to-end test
- First real test of v4: AIRFORM inflatable lamp, 8-slide carousel in quiet-rams with real Blender renders (`test-airform/`): check.py OK on all 8, taste.md mean 3.98, cover 4/4 after one redo.
- templates/css/layouts.css: per-pack cover compositions for all 24 packs (scoped to `.slide--cover`), linked by every template.
- New templates/bbox.py: product box in a full-bleed render (edge-based), printed as a `product-box` div. check.py: `product-box` divs join the product mask (negative test: text on the box → FAIL).
- export.py: retries reading a screenshot locked by Windows for a moment (PermissionError seen in checks); temp browser profiles tolerate cleanup errors (Crashpad folder) in export.py, check.py, fontcheck.py.
- taste.md: failure row "cover passes check.py but reads as a template" → name at product width.
- Deck covers: layouts.css gains `slide--deck-cover` compositions for all 24 packs (landscape versions of the social cover decisions); deck/01-cover.html uses it.
- export.py: renders in a window 120 px taller than the canvas and crops. Headless sometimes returned a viewport ~15 px short; the old pad-to-size silently moved every bottom-anchored element up and made check.py flaky (blueprint deck cover failed 1 run in 3 with a phantom "text" line). It also waits for the screenshot file to stop growing; check.py retries a locked read.
- Social cover type pass: 14 covers scored E3 ("medium name + line top left") → name at product scale (soft-tech, translucent-lab, surreal-still-life, colour-block, domestic-daylight, midnight-editorial, neon-night, retro-futurist-chrome, cutaway-technical, cut-and-paste-collage) or small on the grid (quiet-rams, gallery-plinth, material-study, shadow-theatre).
- House fonts v2: Plinth Serif 300-600 + Plinth Serif Text 400/600 (from Fraunces, opsz 144 / 24, SOFT 50, classic &) and Plinth Mono 300-500 (from Martian Mono, wide, square-dot zero); Newsreader-based serif dropped. Font mapping v2 in packs.css (research/house-fonts-v2.md): no display face serves more than 2 packs (was Inter Tight in 9).
- fonts.css: the 14 variable woff2 files now declare their full wght range (they were declared at one weight, so every 600-800 was a synthesised bold).
- Blueprint cyanotype ground #1A4A8A (hi #20559C, lo #143C72), ink #E6F0F8, ink-2 #C4DAEE (>= 5.1:1 everywhere); title block widened to 440 px for the wide mono.
- Deck type: --t-tag 18 → 24 px, --t-meta 17 → 24 px (caps measured below the 1.5 %-of-height check.py threshold on every pack).
- Parallel checks are safe again (local fonts + taller-window export): full sweeps run with 10 workers.

## v4 (2026-12-19)
- 12 new style packs D13-D24 in references/styles/, beyond minimal, in four families: graphic and colour (pop-maximal, swiss-poster, cut-and-paste-collage), editorial and fashion (flash-editorial, luxury-campaign, archive-catalogue), technical and engineering (blueprint, cutaway-technical, industrial-catalogue), lifestyle and action (outdoor-rugged, kinetic-sport, neon-night). 24 packs total.
- templates/css/packs.css: tokens for all 12 new packs incl. family and variant overrides (every ink/ink-2 >= 4.6:1 on ground/hi/lo, no orange hue, script-checked); Google Fonts @import for the free fallbacks (League Spartan, Archivo, Courier Prime, Barlow, Barlow Condensed, Space Grotesk, JetBrains Mono, Bodoni Moda, IBM Plex Sans/Mono/Serif).
- style-directions.md: picker rows D13-D24; light recipe L9 Direct flash (D16); dark-pack rule extended (D17, D19 cyanotype, D22, D23 dark, D24); one variant per project; D14 name may sit behind the product, never on it; D21 catalogue exception (max 6 cards, one 9-card index slide); D23 never for furniture; D24 coloured glow vs D9 white rim; red excluded in D11, D13, D24.
- Fonts are now local (templates/fonts + css/fonts.css, 78 faces, 1.4 MB): exports and checks work offline, and the false check.py fails caused by web fonts loading after the screenshot are gone (a slide check went from ~28 s to ~4 s).
- House fonts v1: templates/house_fonts.py builds renamed, modified OFL faces; Plinth Grotesk (+ Condensed) from Instrument Sans, first free face in soft-tech and colour-block (both pass check.py). templates/fontcheck.py reports which face renders per pack role.
- Fix: cut-and-paste-collage mono token was Courier Prime (fails glyph size at tag size; pack says typewriter is headlines only) → DM Mono.
- Taste pass: eye rules from lifestyle-action-ANALYSIS.md added to outdoor-rugged, kinetic-sport, neon-night.
- references/taste.md (draft): six-axis critique rubric (decision, light, colour, crop/fill, type, finish; 1-5, thresholds), 14 cross-pack eye rules and typography rules with image citations; linked from SKILL.md step 8. Eye rules sections added to pop-maximal, swiss-poster, cut-and-paste-collage from graphic-colour-ANALYSIS.md.
- Eye rules sections from editorial-fashion-ANALYSIS.md (thin) and technical-engineering-ANALYSIS.md (69 images) added to D16-D21; taste.md now cites all four family analyses (21 cross-pack rules).
- SKILL.md step 3: 24 packs, extended dark list.
- Vault: 12 short notes in 20 Style Directions/ and a D13-D24 table in the Style Directions MOC.

## v3.2 (2026-12-18)
- templates/check.py: automatic gate (4 renders per slide: text contrast on the stroke core, phone glyph size, margins with the 3:4 band, text over the product). Idea taken from the AIRFORM v5 check; verified on a deliberately broken slide.
- export.py falls back to Chrome when Edge headless exits without a screenshot (seen on AIRFORM).
- Tags 26 px and meta 24 px (top of the visual-system ranges) for phone readability.
- Lessons from AIRFORM v5 (made with skill v1): exploded gate (whole stack in the safe zone, 3-5 labels), lit-slide exception for lighting products.
- First end-to-end test (`test-carousel/`): desk lamp modelled and rendered headless in Blender 5.1 (L1, quiet-rams), 7-slide carousel exported and checked. Found and fixed: dynamic enums in 5.1 (parse the TypeError), shadow-catcher "sticker box" (new templates/trim.py), profile framed too tight, exploded parts touching, finishes too similar under metallic 0.8, cover template sized for editorial while quiet-rams wants 60-70%, lineup grid sizing, check.py polarity on thin light text, check.py unstable with parallel browsers (run alone).
- New template social/07-quiet.html (zero words, partial crop). shot-list.md Render production marked tested, with the 5.1 notes.

## v3.1 (2026-12-18)
- templates/: 6 social slides (1080×1440) and 2 deck slides (1920×1080) driven by style-pack tokens (css/packs.css, all 12 packs), base.css with safe zone, grid, type scale, light falloff, grain, debug overlay; export.py (headless Edge/Chrome → PNG, optional PDF and 30% contact sheet). Tested: all 12 packs render; secondary text >= 4.5:1 on every backdrop value.

## v3 (2026-12-18)
- Style first, rules follow: 12 self-contained style packs in references/styles/ (palette 60/30/10, light and grade, set and camera, type with free fallback, layout, shot-list sequence, motion, caption tone, pack gate, prompt, references with URLs).
- style-directions.md is now the pack picker plus shared light recipes and palette safety.
- SKILL.md step 3 picks one pack; steps 4-8 follow it.
- Filled TODO hooks: Render production (shot-list.md), Award boards and portfolio sequences (narrative.md), Library top 20 (inspo-sources.md).

## v2 (2026-12-18)
Direction change: from catalogue-style product posts to artistic, editorial, gallery-like content.

Added
- references/style-directions.md: 12 named directions (palette, materials, light, set, type, when/when not, prompt line), product-type selection table, light recipes L1-L8.
- SKILL.md: step 3 "Choose a style direction"; "Artistic, not catalog" quality gate; reference list updated; workflow now 9 steps.
- shot-list.md: X-ray/cutaway, in-hand scale and axonometric views; composition, camera and lens rules; set design kit; material realism checklist; grading; motion section; TODO hook "Render production".
- narrative.md: 10-slide carousel template, swipe cues, grid and feed rules, presentation sequences A-C, platform captions, alt text; TODO hook "Award boards and portfolio sequences".
- visual-system.md: type pairings T1-T10 and scales, whitespace budget, annotation/callout/dimension-line style, CMF board recipe, catalog-vs-editorial table, 15 recurring patterns from the Behance and brand analyses.
- formats.md: 2026 specs with source URLs (Instagram 3:4 grid, Reels safe box, LinkedIn document limits, Pinterest 1000x1500, Behance cover >= 808x632).
- inspo-sources.md: compact best-reference tables with URLs, anti-references, pointer to the Obsidian vault `Product Design Vault`; TODO hook "Library".

Conflicts resolved
- Hero fill: 60-70% only for cover, specs, lineup, exploded and other utility slides; 25-45% for editorial slides (hook, statement, quiet, macro-led).
- Master canvas: 1080x1350 replaced by 1080x1440 (3:4) with content kept in the central 1080x1350 so 4:5 and LinkedIn pages work.
- Hashtags: "3-6" replaced by max 5 on Instagram (2-3 on LinkedIn).
- Social body text: >= 32 px (was 30-36). Deck body: 28-36 px (was 32-40; research suggested 22-26), never below 20.
- Dark slides: whole set only, never one slide among light ones.
- Colour: orange from studied brands (Teenage Engineering, Trozk, Margin) is study-only.

Open TODOs (research still running)
- shot-list.md "Render production" (research\render-craft)
- narrative.md "Award boards and portfolio sequences" (research\portfolios)
- inspo-sources.md "Library" (research\library)
