# Shot list

Contents
- Views (the 7 shot types plus X-ray, in-hand, axonometric)
- Composition and camera
- Background and lighting presets
- Set design kit
- Material realism checklist
- Grading
- Motion (Reels, loops)
- Render prompt template and Blender notes
- Render production

Light recipes L1-L8 and the 12-pack picker live in style-directions.md; each pack in styles/ repeats its own setup.

## Views

| # | View | Question it answers | Framing and rules | Slot |
|---|---|---|---|---|
| 1 | Hero 3/4 | What is it, as a desirable object? | 25-35 deg off the front axis, 10-20 deg above; 85+ mm. Utility cover: object 60-70% of frame. Editorial hook: 25-45% (see visual-system.md). One clear shadow | Cover, deck opener, closing echo |
| 2 | Profile / orthographic | True proportions, silhouette | Camera at mid-height, 135 mm+ or true ortho camera; front, side, top at the same scale, aligned on shared axes; never rescale between views | Form slide, specs |
| 3 | Macro | Material, edge, joint, button | One idea per macro, detail fills 70%+ of frame, shallow DOF; 2-4 per project, never a mosaic of 9 | CMF slide |
| 4 | Exploded | How is it built, in what order? | Parts along ONE axis, equal step, assembly order, seen from above and slightly diagonal, lighter or transparent shell on top; start frontal then rotate to 3/4; line-led and thin outlines read editorial, heavy shading reads manual | Tech slide |
| 5 | X-ray / cutaway / ghosted | What is inside, how does it work? | ONE cut plane, exterior recognisable (30-50% transparent or a clean section), highlight the one component that matters, grey the rest; a transparent shell is a cutaway without cutting | Electronics, mechanisms |
| 6 | Axonometric | Layout and assembly logic | True isometric or 30/30 camera, parallel projection, no perspective; for exploded plates, technical covers, flat-lays of parts | Anatomy plate |
| 7 | Lineup / variants | Family or colour range | Same camera, same light, equal spacing on one baseline; one product per colourway; do not mix hero and lineup on one slide | Range slide |
| 8 | In hand / scale | How big, how does it feel? | Neutral hand and background, product sharp and not hidden by fingers, add a size cue (hand, coin, A4, dimension); real photo beats a CG hand | Right after the silhouette |
| 9 | In use / context | Where does it live? | One context image beats five; quiet interior, product the only saturated element; slightly imperfect, natural light | Emotion slide |
| 10 | Process | How did you think and test? | Sketches (key sketch 2-3x the rest), clay or wireframe pass, prototype photos; each tied to a reason; show one discarded idea | Process slide |

Minimum sets: carousel = hero, macro, exploded or profile, in use. Case study = hero, 2 orthographics or 1 silhouette, 1 macro, 1 exploded or cutaway, 1 in use, 1 process. Deck = all views that apply; mark each as *available*, *to render* or *to skip*.

Extra editorial views: back 3/4 (150-210 deg) as the second image; low angle (0-10 deg above the surface) for monumental; top-down for flat lays and lineup grids; partial crop of the object by the frame (5-10%).

## Composition and camera
- Negative space is the luxury. Editorial frames keep one clear quiet zone for type.
- Place the optical centre on a third line, then break it: push the object to an edge for tension. Odd groups (1 or 3 of different heights); avoid 2 equal objects. One tiny object beside a big plinth gives scale.
- Table or horizon line on the lower third or upper quarter, never the exact middle. Camera 5-20 deg above the table for a plinth hero, 0 deg for profile, 90 deg only for flat lays and lineups.
- Use the plinth edge, a shadow or a cable as a leading line. One frame, one idea: if stripes, grid and text compete, remove one.
- Angles: hero 3/4; low angle 0-10 deg above the surface; back 3/4 150-210 deg; roll 3-7 deg only for subtle energy, plus tiny random pitch/tilt for realism.
- Lens (36 mm sensor): hero 85-135 mm (longer cuts distortion); profile 135-200 mm; macro 100 mm at f/2.8-f/5.6 focused on one edge; wide 24-35 mm only for context or dramatic low angles, product off the frame corners. (start values)
- Depth of field: always on, subtle. f/8-f/16 full object; f/4-f/5.6 hero with soft background; f/2.8 macro. Put a focus-distance empty on the sharpest point. Add a light vignette and very slight chromatic aberration.
- Aspect: 3:4 (1080x1440) for carousels, 9:16 stories/Reels, 1:1 lineups, 16:9 or 3:2 decks, 2:3 posters and Pinterest.

## Background and lighting presets

| Preset | Background | Light | Use |
|---|---|---|---|
| `studio-warm` (default) | Seamless warm grey #E7E4DF to #F4F2EE | L1: large soft key top-left, soft contact shadow | Hero, profile, lineup, specs |
| `flat-accent` | Flat colour sampled from the product CMF (never orange) | L1 hard-ish, crisp tinted shadow | 1-2 accent slides |
| `plinth` | Stone or plaster plinth and wall | L3: hard raking light, long shadow | Premium hero |
| `dark-tech` | Near-black #111 gradient | L4: rim lights + one soft key + bounce card | Electronics, premium |
| `context` | Real interior or outdoor | L6: natural window light | In-use shots |
| `clay` | Neutral grey on all parts, studio-warm | L1 | Process, form study |

## Set design kit
The object is the character, the set is the stage: 2-3 elements (surface + support + one accent), not 6.
- Plinths, steps, blocks: travertine, limestone, basalt, plaster, concrete, matte-painted MDF; stack 2-3 heights; arches and stairs add architecture.
- Acrylic: clear block plinth (reflection, caustics), frosted sheet behind (backlit glow), tinted never orange.
- Stone and mineral: rough rock beside a machined object for material contrast; marble or travertine slabs as backdrops.
- Fabric: draped linen, silk, felt, neoprene as a soft counterpoint; wrinkles catch raking light.
- Water, ice, liquids: shallow tray ripples, droplets on gloss, caustics; ice and gel for translucent objects.
- Sand, powder, pebbles: raked neutral sand #D9D2C3 as a quiet horizon; pebbles for scale.
- Mirrors and chrome: reflect the back of the object or double it with a mirror disc.
- Shadows as subject: a cut-out between light and wall; make the shadow a second object.
- Paper and card sculpture: hand-built matte geometric supports.
- Floating: one elegant float with a soft ground shadow far below; do not float everything.
- Cables, cords, packaging: treat as part of the design (coiled cable, folded manual, box edge).
- Mono-colour set: backdrop, plinth and object in one hue family, 3 values; shadows do the contrast.
- Rules: props outside the focal plane and with less contrast and saturation than the product; one hard edge and one soft edge in frame; check the stack's silhouette from the lens.

## Material realism checklist
Finish the clean render first; imperfection is the last pass.
- [ ] Bevels on every edge: 0.2-1 mm on small objects, 1-3 mm on furniture (Bevel modifier 2-3 segments, limit angle 30 deg, or the Bevel shader node).
- [ ] Roughness variation: broad low-contrast noise (1-3 cm scale) plus fine fingerprints and scratches visible only at macro scale.
- [ ] Micro-surface: anisotropic brushed metal (stretch noise along the grain), orange-peel on plastic, soft-touch fine bump + sheen, cast-glass thickness variation.
- [ ] Mould and parting lines, sink marks, screw heads, seams, gaps.
- [ ] Fingerprints, smudges, dust, fibres: sparingly, on gloss and dark surfaces only; one dust zone is enough.
- [ ] Edge wear only where handled and only on lived-in context images, not new-product heroes.
- [ ] Colour: subtle hue and value variation, never one flat base colour; AgX/Filmic to desaturate hot highlights; metallic flakes or swirls in paint.
- [ ] Subsurface kept low (raise samples); glass, ice and clear acrylic use transmission, roughness 0.02-0.1 and a little volume absorption.
- [ ] Tolerance: vary angles and spacing by tiny amounts; nothing perfectly aligned.
- [ ] Grounding: contact occlusion, dust beneath, slight reflection on gloss plinths.
- [ ] Scale cues: grain, pore and thread pitch match the real object.
- [ ] Not sterile: controlled, specific flaws, never noise everywhere.

## Grading
- Render with an AgX or Filmic view transform ("Base Contrast" standard — Blender 5.1 has no "Medium Contrast" — "High Contrast" for dark directions); grade in the compositor.
- Black point 3-6% for light directions, 0-2% only for dark editorial. White balance 5000-5600 K; quiet cool-neutral 200-400 K cooler; domestic daylight 200-300 K warmer but stop short of orange. (start values)
- Split tone subtle: cool-grey shadows (hue 210-230, 3-6% saturation), neutral highlights; never push warm orange into highlights.
- Gallery look = medium-low contrast with deep shadows only at contact points; dark look = high contrast with rim highlights.
- Global saturation -5 to -15%; keep the accent hue at its original saturation so it pops against a quieter set.
- 2-4% fine grain, sharpen edges only, keep texture visible in the darks.
- ONE LUT or grade preset for the whole carousel. Sample the background: hue 10-40 deg at saturation > 25% gets desaturated to warm grey.

## Motion (Reels, stories, optional carousel video slide)
Export 1080x1920 (Reel) or 1080x1440 (carousel video), 30 fps, H.264 MP4, flat sRGB; sound design (a click, a scrape) or silence. One motion idea per clip, 6-12 s (up to 15 s exploded). The first frame is already a finished still (it is the cover candidate); no fade-in, no logo intro. Loop: last frame equals first; for a turntable drop the duplicate end frame. Ease-in-out for pushes and sweeps, linear only for turntables; never bounce. No text, or one 2-4 word label held >= 1.5 s inside the Reels safe box (x 65-960, y 270-1250).

| Idea | Duration | How |
|---|---|---|
| Turntable | 8-10 s per 360 deg | Camera fixed, constant speed, light fixed to the world |
| Macro push-in | 4-6 s | Dolly in 8-12% on one edge, focus rack onto the detail |
| Light sweep | 5-8 s | Key travels across the object; long soft strip for metals and glass; return to start |
| Explode / assemble | 6-10 s | Parts separate along one axis with 60-120 ms stagger, hold 1.5 s with 3-5 thin labels, reassemble |
| Material morph | 6-9 s | Same form, three finishes, hold each 1.5 s, finish name as a small mono tag |
| Breath / drift | 6-8 s | 2-3% scale, a few px of parallax between object and shadow, sine easing |
| Hand in use | 3-5 s | One gesture, real scale, top-down or 45 deg |

## Render prompt template (Blender or image model)
```
[View] of [product], [material/finish per part], on [preset background / pack render prompt],
[light recipe], camera [angle, lens mm, f-stop], [aspect ratio], clean product photography,
no text, no logo changes, accurate proportions.
Avoid: clutter, extra objects, warped geometry, orange/coral cast.
```
Start from the "Render prompt" line of the chosen style pack (styles/<pack>.md).

## Blender notes
- Camera 85-135 mm hero, 135+ mm profile; seamless backdrop as a curved matte plane; real contact occlusion.
- Gobos need Cycles; EEVEE ignores them.
- Preview with `look`; final cloud render only after the user approves (it costs credits).

## Render production (Blender 5.x, stills and motion)
Full notes, snippets and sources: vault `50 Render Craft`. Tested headless on Blender 5.1 (2026-12-18, project `test-carousel/blender/render_test.py`: desk lamp, L1, 7 transparent stills, GPU OptiX about 3-7 s each at 128 samples).

Tested on 5.1 (do these, they failed or bit once):
- Dynamic enums (`view_transform`, `look`, `compute_device_type`) return nothing from `bl_rna.enum_items`: assign an invalid value inside try/except TypeError and parse the list from the message (helper `enum_options` in the test script). Look names are "AgX - Medium High Contrast" etc.
- Run headless: `blender -b -P script.py -- <out_dir> <samples>`; set the device from the parsed enum (OPTIX → CUDA → HIP → ONEAPI → CPU).
- Layered delivery with a shadow-catcher floor + `film_transparent`: big soft lights leave a faint shadow over the whole floor that reaches the frame. Placed on a slide it shows as a darker rectangle ("sticker box"). Always pass renders through `templates/trim.py` (crop to product + margin, shadow fades to zero at the crop edge) and look at the result on the pack ground.
- Frame with margin: an ortho profile at the object's exact height cut the lamp head; keep 10%+ air in every render, the slide crops later.
- Exploded gaps must leave visible air between every part in the final camera (head and stem touched at 0.10 m; 0.14 m read as separate). Check by measuring rows on the trimmed render.
- Metallic 0.8 on a grey set hid the finish colour (sand and chalk looked the same); 0.6 with a warmer sand (#B8AC96) separated the lineup. Judge colourways side by side before the slide.
- Size the object on the slide from the trimmed render (measure the product box, scale the image so the object meets the pack's fill), never by eye.
- Look names in 5.1: AgX looks are None, Punchy, Greyscale, Very High … Base … Very Low Contrast; there is no "Medium Contrast" (TypeError). Base Contrast is the middle.
- Check every material's albedo under neutral 5400 K light before choosing the set light: LUMEN's ash read as grey plastic once the 4600 K key was neutralised. Fix the material colour; a warm key only hides it and turns the glow orange.
- Lit (lamp on) shots: set white balance near the lamp temperature and dim the world/ambient (about 12%); otherwise the glow reads orange and the shadow side turns blue.
- Saturated colour sets: AgX desaturates bright flats (canary → cream). Use Khronos PBR Neutral, look None, and stop set colours bouncing onto the product with a camera-ray mix (true colour to camera, 30% chroma to bounces).
- White balance direction (tested on LUMEN, 2026-12-21): in Blender a HIGHER white-balance temperature makes the image WARMER. 3100 K pushed a 2200 K shade further to salmon, 2500 K turned the wall blue; 2650 K was right. Move it in 100-200 K steps and check the hue at full res.
- Lit products need a real surface behind them: a lamp cut out and placed on a painted dark ground looks pasted. Render it in front of a dark matte wall (about 0.75 m behind, grey 0.05) so the light pattern lands on it.
- Exploded and other "off" states can keep emitters on (AIRFORM's LED blade turned a canary set amber): switch every emission off for that render only, without saving the .blend.
- Last-resort hue fix on a finished render (`post_fix`-style, originals kept as `*_orig.png`): shift only the warm hues (+9° on LUMEN) and drop their saturation (×0.85) when a lit shade reads salmon against the no-orange rule. Measure the median hue lit vs unlit before and after.
- Dimension images: render a true orthographic elevation (camera axis level, `ORTHO`, ortho scale fitted to the product box), then `dimbox.py --thin 0`. Pixels per mm must agree on both axes within 0.5% (AIRFORM: 1.803 / 1.805). A perspective or tilted camera gives wrong lines.

Order of work: model with real fillets → check reflections under a zebra-stripe HDRI → materials on a lookdev stage under several HDRIs → camera approved → light the chosen pack's recipe last → clay render for approval → final → layered delivery (product / shadow / background). "You cannot light your way out of bad materials."

Cycles start values (stills)
| Setting | Matte, soft-touch, metal | Glass, clear plastic |
|---|---|---|
| Samples / noise threshold | 256 / 0.01 (0.005 hero) | 512-1024 / 0.01 |
| Denoise | OIDN High, Color + Albedo + Normal | same |
| Bounces total / glossy / transmission | 12 / 4-8 / 8 | 16-24 / 8-12 / 16-32 |
| Clamp direct / indirect | 0 / 0 (5-10 only if fireflies persist) | same |
| Caustics | off | MNEE shadow caustics only when the pack needs them (D4) |
| Resolution | render at 2× delivery, downsample | same |

- Colour: AgX view transform; compare brand/CMF colours against Khronos PBR Neutral (AgX shifts some hues); contrast in one place only (Look or curves, not both).
- Studio: cyclorama radius 0.5-1.0 m for products under 30 cm, floor 4-6 m wide; area lights sized per the pack's recipe; HDRI faint, for bounce only.
- Materials: bevels on every edge (0.2-1 mm real size), roughness variation, restrained fingerprints and dust; edge wear sparingly.
- Compositor (5.x: scene `compositing_node_group`): exposure/WB → subtle glare → vignette ≤ 10-15% → one colour curve → grain 2-4% LAST (the pack's value). Render Cryptomatte for selective fixes. Export 16-bit PNG, dither to 8-bit.
- Formats: render 4:5 on an extended 3:4 canvas (2160×2880) and crop, so one render serves feed and grid; 9:16 gets its own camera.
- Exploded: parts as separate named objects (`01_lens`), one axis, gap 0.25-0.6× the part above, 3-6 hero parts, one story; annotate in 2D afterwards, never baked in.
- Motion export: 1080×1920 or 1080×1440, 30 fps, H.264 MP4; turntable keys linear; see Motion above.
- AI image models: use the Blender render as the reference image, never invent geometry; QA side by side at 100% (difference blend), check logos, ports, seams, no fake text; disclose AI assistance where the platform requires it.

## Line drawings from the 3D model (tested 2026-12-21, AIRFORM black carousel)
Hand-feel product drawings (one colour, over photos or on a flat ground) come from the model, never from tracing render outlines: traced outlines give specks, broken contours and random marks.
- Blender Freestyle on the real product, surfaces as Holdout (only strokes render), 200 % resolution for smooth edges; round caps, Bezier smoothing, a slight taper at both stroke ends; no geometric noise (wobble reads as shaky, not drawn).
- Separate line sets: rigid hardware gets silhouette, border, crease and material boundary with a minimum stroke length (drops letters, screw heads, knurl teeth); soft membranes or cloth get silhouette only with a long minimum length (seam micro-wrinkles otherwise draw dozens of tiny closed outlines that read as stains).
- Smooth fillets have no crease: mark the edge where a flat face ends (face normal test) as a Freestyle edge mark, in its own line set for that part only (imported meshes can carry stray marks).
- Grazing-angle silhouettes break into dashes: render a silhouette mask pass too and draw the outer contour from the smoothed mask (signed distance band of the stroke width); fill only speck-sized holes so real openings (inside an arch, gaps between folds) keep their contour.
- Texture with `templates/line_texture.py` (paper-tooth grain plus a slight drag, at 2x the final size, then halve; drop marks shorter than about 4 stroke widths). Check every drawing at full size for specks, double lines and loose marks before use.
- A dimension slide needs an orthographic elevation (camera ORTHO, ortho scale = product height / fill); measure the drawing in px x mm-per-px against the model bounding box before writing numbers.
- Technical slides (exploded, elevations, kit) get a TECHNICAL line, not the crayon one (user, 2026-12-21: "beautiful and technical, otherwise it makes no sense"). Render separate passes and compose them in 2D: heavy outer contour (~3 px final) from the silhouette mask, visible edges (~1.6 px) at constant width with no taper and no grain, hidden internals (~1 px) dashed through a HIDDEN-visibility line set limited to chosen inner parts, and an ISO 128 long dash - dot centre line on the axis. Membranes drop their visible line set on inflated views (their seam band breaks into short arcs; the mask contour draws them) but keep long folds on a crumpled state. Front and side elevations share one ortho scale and one camera height so they align as projections. Dimensions in the drafting kit, in a second colour (type colour) over the drawing colour. Reference build: `render-queue/airform_tech_drawing.py` + `posts/airform-black/make_tech_drawings.py`.

## AI video from renders (Google Flow / Veo, tested 2026-12-21)
Tested on the AIRFORM and LUMEN RIBS reels (Veo 3.1 Lite, Frames mode, 9:16, 8 s, 720p, 20 credits for 2 variants; Flow's 1080p upscale is free).
- Works: replacing a stiff CG hand. Give the start and end frames of one shot from the render and describe only the gesture; the real hands were much better than the Blender rig in all three hand shots (plug, unplug, ring turn).
- Fails: shape changes (inflation became one balloon that snapped into shape) and mechanisms (slats opening: light rays before the slats opened, the lamp scaling up). Keep those in Blender.
- Describe the geometry the model must keep, in plain words: "plain cylinder, no knobs; the only control is the bottom knurled ring", "straight cylindrical nozzle". Without it Veo invented a side knob and morphed a T-shaped nozzle.
- Fine detail goes soft (engravings, grub screws). Use Flow for gesture shots, not for macro or detail shots.
- Keep a clip only if it beats the render side by side at full resolution. Then check the colour match against the render at the join frames (YUV means within 1 level), look for snaps (trim them, e.g. the last 0.3 s), and confirm cuts only where the edit has them (scene-cut detection).
- Never crossfade an AI clip into a render shot whose camera moves: parallax ghosts parts even after per-frame alignment.
- "Audio generation failed" errors are refunded; a shorter prompt with "quiet room tone" fixed them. Strip or replace the audio in the final edit.
- Disclose AI assistance in the caption where the platform requires it.

Render gate: zebra test passed; every reflection intentional; thumbnail and mirrored test passed; highlights not clipped; CMF colour sampled against the swatch; contact shadow matches the key; no orange, terracotta or coral in set, props or grade.
