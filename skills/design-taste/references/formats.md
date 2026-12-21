# Formats (checked 2026-12-18)

Contents
- Master canvas strategy
- Specs per channel
- Safe zones
- Sources

## Master canvas strategy
Design Instagram and LinkedIn carousels at **1080 x 1440 (3:4)** and keep every important element inside the **central 1080 x 1350** (y 45 to 1395). One artwork then survives as the 3:4 profile-grid tile (no crop), a 4:5 feed post and a LinkedIn 1080x1350 page (crop 45 px top and bottom). Pinterest is recomposed to 2:3, not stretched; Reels are composed in 9:16. This replaces the former 1080x1350 master; 1350 stays the safe height.

Grid crop of other shapes (3:4 tile): 4:5 loses ~34 px per side; 1:1 shows 810x1080 (25% lost); 9:16 shows the central 1080x1440 (240 px lost top and bottom); 1.91:1 landscape shows ~39% of its width. Test once with a real post that a 3:4 carousel shows uncropped in the home feed; if it shows as 4:5 the 1350 safe area protects you.

## Specs per channel

| Output | Canvas | Count | Notes and source |
|---|---|---|---|
| Instagram carousel / single (master) | 1080x1440 (3:4), content in central 1350 | 8-10 slides (2-20 allowed) | Profile grid is 3:4 since Jan 2025; first slide fixes the ratio, later slides are cropped to match and cannot be re-cropped after upload. https://buffer.com/resources/instagram-image-size/ , https://petapixel.com/2025/01/23/instagram-swaps-square-profile-grids-for-rectangles/ , https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/ |
| Instagram feed fallback | 1080x1350 (4:5) | as above | Accepted range 1.91:1 to 3:4. https://nealschaffer.com/instagram-post-size/ |
| Instagram 20-item carousel | - | up to 20 | https://www.macrumors.com/2024/08/08/instagram-20-photos-carousel-posts/ |
| Reel / Story | 1080x1920 (9:16), MP4/MOV, 30 fps | product loops 6-12 s (up to 15 s for an exploded view; see shot-list.md Motion) | Reels over 3 min are not recommended to non-followers; upload ceiling reported as 20 min. https://buffer.com/resources/instagram-reels-length |
| Reel safe box | 1080x1920 | - | Keep text, logos and key product edges inside **x 65-960, y 270-1250** (out of top 14%, bottom 35%, 6% sides, ~120 px right rail). Meta publishes this for Reels ads; organic is the same estimate. https://www.facebook.com/business/ads-guide/update/image/instagram-reels |
| Reel cover | design at 1080x1920 | 1 | Grid shows only the central 1080x1440 (y 240-1680): keep hook, name and subject there; cover can be changed after publishing ("Adjust preview"). https://www.hopperhq.com/blog/instagram-reel-size/ |
| Stories | 1080x1920 | - | ~250 px free at top and bottom. https://buffer.com/resources/instagram-image-size/ |
| LinkedIn document carousel | PDF, **1080x1350 (4:5)** pages (1080x1080 alternative; no landscape on mobile) | 6-10 pages | Max 100 MB, max 300 pages, all pages the same size, layers flattened, animation becomes static. LinkedIn publishes no pixel rule, so 4:5 is the practical choice. https://www.linkedin.com/help/linkedin/answer/97459 |
| LinkedIn single image | 1080x1350 or 1080x1080 (landscape 1200x627 also used) | 1 | No official spec read. |
| Pinterest image pin | **1000x1500 (2:3)**, PNG/JPEG, max 20 MB desktop / 32 MB in-app | 1 | Taller than 2:3 may be cut. Title up to 100 characters, key words in the first 25; description up to 800 characters. https://help.pinterest.com/business/article/pinterest-product-specs , https://business.pinterest.com/creative-best-practices |
| Pinterest video pin | 1:2 to 1.91:1 (square, 2:3, 4:5 or 9:16 recommended), 6-15 s | 1 | MP4/MOV/M4V, up to 2 GB. Same Pinterest specs page. |
| Pinterest carousel pin | 1:1 or 2:3 | 2-5 images | 20 MB each. Same page. |
| Behance cover | upload **>= 808x632** (design at 1616x1264); displays 202x158 | 1 | Must read as a 202 px tile: one object, no paragraph, at most a 2-word title; no GIF covers. https://help.behance.net/hc/en-us/articles/360033998134-Guide-Cover-Images |
| Behance project images | 1400 px wide (displayed), up to 2800 px, < 10 MB, JPEG preferred, free height | modules | Full-bleed needs width >= 1400. https://help.behance.net/hc/en-us/articles/204484614 , https://help.behance.net/hc/en-us/articles/204483704-Guide-Full-Bleed-Images |
| Deck | 1920x1080 (16:9), PDF export; pptx only if editing is needed | case study 12-20, launch/jury 8-12 | |
| Process / jury board | A3 landscape 420x297 mm, 300 dpi | 1-3 | Hero image large, supporting views small |

## Safe zones
- Social: margins >= 64 px on 1080 width; outer 5% may be cropped by the UI; hook inside the central 1080x1350.
- Reels and stories: the safe box above; Stories 250 px top and bottom.
- Deck: 96 px outer margin at 1920 wide.

## Sources
Behance help pages returned 403 to direct fetch; their figures come from search-result excerpts, so re-check them if a cover looks wrong. No official Instagram page was opened; Instagram figures come from consistent third-party reports and from measuring live grid tiles (about 210x280 px). Re-verify Reel length and the safe box when a spec changes.
