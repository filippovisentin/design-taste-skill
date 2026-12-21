# Design Taste

A Claude skill that turns renders of a physical product into posts, carousels and decks, and judges the result before it ships.

- **24 style packs.** Pick one per project; it sets palette, light, type, layout and copy tone.
- **A taste score.** Six axes, 1 to 5, with written rules and the evidence behind them.
- **One file of weights.** [`weights.json`](skills/design-taste/references/weights.json) holds the numbers: scoring, object fill, colour, type sizes, line weights and all 24 packs. These are design weights, not model weights.
- **Templates and checks.** HTML slides, PNG/PDF export, and an automatic check for contrast, text size, margins and text over the product.

## Install

Copy `skills/design-taste` into `~/.claude/skills/`, then ask Claude for a post, a carousel or a deck about your product.

The scripts need Python 3, Edge or Chrome, and:

```
pip install pillow numpy scipy opencv-python fonttools brotli
```

## Try it

```
cd skills/design-taste/templates
python export.py social/ --pack quiet-rams --name demo --out out/ --sheet
python check.py social/ --pack quiet-rams
```

## Not included

No product renders, no 3D models and no study images; the study images belong to their authors. Some notes still name files from the private working folder (`render-queue/`, `posts/`, `test-*/`, `research/`). They are only a record of where a rule was tested.

## Licences

Fonts: SIL Open Font License, see [`LICENSES.txt`](skills/design-taste/templates/fonts/LICENSES.txt). Everything else: all rights reserved for now.
