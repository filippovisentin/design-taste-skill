---
name: design-taste
description: Plans and produces artistic, editorial product design communication — social posts, Instagram/LinkedIn carousels, product visualization sets (renders, shot lists, CMF boards, exploded views) and product design presentations or case study decks. Use whenever the user wants to post, present, render, visualize or showcase a physical product, object, furniture, device or industrial design project, even if they only say "make a post about this product" or "prepare the renders".
---

# Design Taste

One workflow for every piece of product communication: a post, a carousel, a render set or a deck.
The goal is gallery-like and editorial, not catalogue: an image shows a decision (one light idea, one set idea, one colour idea, one crop idea), not just the object.
All output text, file names and captions are in English. Never use orange, terracotta or coral as an accent, set or UI colour (a product that is itself that colour carries it; the set stays neutral).

## Workflow (copy this checklist and tick it off)

```
- [ ] 1. Intake: product, goal, channel, assets
- [ ] 2. Pick the format (references/formats.md)
- [ ] 3. Pick ONE style pack (references/style-directions.md → styles/<pack>.md)
- [ ] 4. Build the shot list (references/shot-list.md; spec slide, context ladder and zoom-in triplet in references/product-sheet.md)
- [ ] 5. Write the narrative and copy (references/narrative.md)
- [ ] 6. Lay out with the visual system (references/visual-system.md)
- [ ] 7. Produce: render / compose / export
- [ ] 8. Quality gate (below), fix, re-export
- [ ] 9. Deliver + log learnings (references/inspo-sources.md)
```

### 1. Intake
Ask only what is missing; never invent product facts or specs.
- **Product**: name, category, one-line purpose, key feature, materials/finishes (CMF).
- **Goal**: launch, portfolio, process update, technical explanation, competition entry.
- **Channel**: Instagram, LinkedIn, Pinterest, Behance, deck (client / jury / portfolio), website.
- **Assets available**: renders, photos, sketches, CAD/3D model, prototype photos, specs.
- **Identity**: existing fonts, palette, logo. If none, use the defaults in visual-system.md.

### 2. Format
Choose from references/formats.md. Default: Instagram carousel, master canvas 1080×1440 (3:4) with all important content inside the central 1080×1350, 8–10 slides. Deck default: 16:9, 1920×1080.

### 3. Style pack (style first, rules follow)
Pick ONE of the 24 packs (D1-D12 quiet and editorial; D13-D24 graphic, editorial-fashion, technical and lifestyle) from the table in references/style-directions.md, then read only that file in references/styles/. The pack decides palette, light, set, materials, camera, type, layout, shot-list emphasis, motion, caption tone and its extra quality-gate items for the whole set; product type only suggests packs. Accent slides only as the pack allows; dark packs and dark variants (D5, D9, D17, D19 cyanotype, D22, D23 dark, D24) stay dark throughout; a pack with variants uses one variant per project. If the product is orange, red or coral, choose a neutral pack (D1, D2, D10). Tell the user the choice in one line with the reason. Steps 4-8 follow the pack wherever it differs from the shared files.

### 4. Shot list
Start from the pack's shot-list emphasis and sequence, then map the product to the views in shot-list.md (hero, profile/orthographic, macro, exploded, X-ray, axonometric, lineup, in hand, in use, process). Mark each *available*, *to render* or *to skip*. Select, do not accumulate: one hero, one macro, one use, cut the rest. If a 3D model exists, renders can be made in Blender (Blender MCP) with the pack's light recipe and the Render production section of shot-list.md.

### 5. Narrative and copy
Use the 10-slide template, the presentation sequences, or the award and portfolio sequences in references/narrative.md, in the pack's caption tone. Each slide answers one question; at least 3 of 10 slides carry 0–3 words. Write the caption with the museum-label formulas there; max 5 hashtags.

### 6. Layout
Apply references/visual-system.md: grid, whitespace budget, type pairing and layout rules of the pack, caption system, CMF tag row, annotation rules. Text lives in the empty background, never on the product.

### 7. Production
- **Posts / carousels**: start from templates/ (cover, statement, CMF, exploded, lineup, close, quiet; deck cover and specs; see templates/README.md). Set `data-pack` to the chosen pack. Renders go through `python templates/trim.py renders/` first (no shadow box), then replace the placeholders, sized from the measured product box; a full-bleed render (sweep baked in) gets `product-box` divs from `python templates/bbox.py <render>` so check.py sees the product; edit copy. Export with `python templates/export.py <slides> --name <product>-carousel --sheet` (headless Edge/Chrome → exact-size PNGs, `--pdf` for a LinkedIn document on 1080×1350 pages via `canvas--social-45`, `--debug` for the safe-zone overlay). Then run `python templates/check.py <slides> --pack <pack>`.
- **Decks**: HTML slides → PDF, or the pptx skill when an editable .pptx is required. Adobe Express export when the user wants to keep editing in Express.
- **Renders**: Blender MCP (`look` for previews; cloud render only with the user's OK) or user-supplied renders. Image clean-up (background removal, crop, expand) via Adobe tools when available.
- **Motion**: Reels and loops follow the Motion section in shot-list.md.
- Name files `<product>-<format>-<nn>.png`, e.g. `lumen-lamp-carousel-01.png`.

### 8. Quality gate
Run the pack's own gate items first, then these, then score every slide with references/taste.md (six axes, 1-5, thresholds in references/weights.json; no axis at 2 or below, set mean 3.5+, cover 4+ on decision and type).

Craft
- [ ] Hook slide: one product, one line, readable at phone size (check at 30% zoom); also works alone as the 3:4 grid tile
- [ ] One idea per slide; body ≥ 32 px and ≤ 20 words on social slides
- [ ] Same aspect ratio on every carousel slide; content inside the central 1350; margins ≥ 64 px
- [ ] Max 2 typefaces (regular and medium weights), max 3 colours + product colours
- [ ] Every image has a caption or CMF tag where relevant; facts match what the user gave
- [ ] Background family consistent (max 2 accent-colour slides); no orange/terracotta/coral accents
- [ ] Last slide: one call to action only; hashtags ≤ 5
- [ ] Exploded / anatomy: the whole stack inside the safe zone (no part cut by the frame), 3-5 labels on one column
- [ ] `python templates/check.py <slides>` passes (contrast, phone size, margins, no text on the product)
- [ ] `python templates/typeset.py <slides>` is clean: drawn ⌀, × for sizes, unit spacing, minus and range dashes; one detail kit for the set (references/details.md)
- [ ] Contact sheet (what check.py cannot see): no darker box around any render, no part cut by a render frame, object fill as the pack says, colourways clearly distinct

Artistic, not catalog
- [ ] One direction, one light idea, one dominant decision per image; one grade for the whole set
- [ ] Editorial slides leave the object 25–45% of the frame (utility slides 60–70%); 50%+ empty on the hook
- [ ] At least one partial crop, one quiet or empty slide, one scale contrast; rhythm wide / tight / quiet
- [ ] Real contact shadow, believable surface, material imperfection (shot-list checklist), no sterile CGI
- [ ] Annotate one thing that matters; no feature-bullet rows, no logo bursts, no price, no emoji, no bold shouting
- [ ] Props quieter than the product; no two equal objects; no hex-code grids as CMF
- [ ] Cover test: hide the logo and caption; it must still look like a gallery wall or magazine plate, not a banner
- [ ] Slides that could be deleted without loss are deleted

### 9. Deliver and learn
Deliver the files plus the caption text and alt text. When the user gives feedback or new inspiration links, add a row to references/inspo-sources.md and, if it changes a rule, update the relevant reference file.

## Reference files
- references/formats.md — 2026 specs per channel with sources, master canvas, safe zones
- references/style-directions.md — style-pack picker, light recipes L1–L8, palette safety
- references/styles/*.md — 24 self-contained style packs (read only the chosen one)
- references/taste.md — critique rubric and cross-pack eye rules with image evidence (quality gate)
- references/weights.json — every numeric weight in one file: scoring, object fill, colour, type, line weights, 24 packs
- references/evidence/*.md — the image analyses behind the eye rules (text only)
- references/shot-list.md — views, composition and lens, set kit, realism checklist, grading, motion, render production (Blender 5.x settings, exploded rigs, AI-model QA), line drawings from the 3D model (Freestyle + templates/line_texture.py), AI video from renders (Google Flow / Veo)
- references/narrative.md — 10-slide carousel template, presentation sequences, award boards and portfolio sequences, grid/feed, captions and hashtags
- references/visual-system.md — colour, type pairings and scales, grid and whitespace, annotation, CMF board, artistic-vs-catalog rules
- references/product-sheet.md — product sheet anatomy, dimension image on a cut-out render, zoom-in triplet, context ladder, product in space
- references/details.md — micro-typography and symbols (drawn ⌀, units, ×), ISO 129 dimension marks, six detail kits mapped to the 24 packs
- templates/ — HTML slide templates driven by the pack tokens (css/packs.css) + export.py, trim.py, check.py, bbox.py, place.py, line_texture.py
- references/inspo-sources.md — best references with URLs
