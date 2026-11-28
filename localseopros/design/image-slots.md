# Image slots

Model: FLUX.2 [pro] (Higgsfield `flux_2`, variant `pro`, resolution 2k). 4:3 by default; full-width band at 16:9.
Every prompt = scene + the style block from design/style.md section 6 + extra negatives. Real photos in business/photos/ are used first (none supplied yet; the owner portrait covers the home hero).

| # | Slot | Page | Use | Aspect | Scene |
|---|---|---|---|---|---|
| 1 | `home-hero` | / | Home hero | real | REAL PHOTO: business/assets/saurav-portrait (owner supplied). Not generated. |
| 2 | `tile-local-seo` | / | Home service tile: Local SEO (money-maker) | 4:3 | An elevated view over a quiet suburban Melbourne neighbourhood: terracotta and grey tiled rooftops, gum trees, a small strip of low shops with plain awnings, streets curving away. |
| 3 | `tile-ai-seo` | / | Home service tile: AI SEO (money-maker) | 4:3 | A tidy home office desk by a tall window, a closed silver laptop, a ceramic mug and a small trailing plant, the window glass catching the last warm light. |
| 4 | `band-home` | / | Home full-width photo band | 16:9 | A wide view across Melbourne's northern suburbs from a low hill: rooftops, trees and power lines in the foreground, the distant city skyline small and hazy on the horizon. |
| 5 | `hero-local-seo` | /services/local-seo/ | Service hero: Local SEO | 4:3 | A quiet suburban shopping street corner: a small cafe with a plain dark green awning, two empty outdoor chairs, a street tree casting long shadows on the footpath. All shopfronts plain, without any signs. |
| 6 | `hero-ai-seo` | /services/ai-seo/ | Service hero: AI SEO | 4:3 | A window at dusk, the last warm glow in the sky, looking out over suburban rooftops and a few lit windows, a desk in soft focus in the foreground with a small brass lamp switched on. |
| 7 | `hero-website-design` | /services/website-design/ | Service hero: Website design | 4:3 | A bright timber desk with loose sheets of plain paper showing simple pencil-drawn boxes and lines, a sharpened pencil, and a laptop half open with its screen turned away. |
| 8 | `blog-seo-cost` | /blog/how-much-does-seo-cost/ | Blog: How much does SEO cost | 4:3 | A closed leather-bound ledger notebook and a fountain pen on a timber desk next to a small potted plant, side light. |
| 9 | `blog-website-cost` | /blog/how-much-does-a-website-cost/ | Blog: How much does a website cost | 4:3 | Plain natural wooden building blocks stacked into a simple house shape on a light table, soft window light. |
| 10 | `blog-geo` | /blog/what-is-generative-engine-optimisation/ | Blog: What is GEO | 4:3 | A suburban street at dusk, the last warm glow in the sky, with a single warmly lit window in a weatherboard house, a lone street lamp just switched on. |
| 11 | `blog-gbp-optimisation` | /blog/how-to-optimise-google-business-profile/ | Blog: Optimise your Google Business Profile | 4:3 | A small shop's glass front door standing slightly open, warm interior light spilling onto a clean tiled step, a potted olive tree beside it, no signage. |
| 12 | `blog-google-reviews` | /blog/how-to-get-more-google-reviews/ | Blog: Get more Google reviews | 4:3 | A small brass service bell on a timber shop counter beside a vase of native flowers, soft afternoon light. |

## Style block appended to every prompt

> Natural late-afternoon light in early autumn in suburban Melbourne, low warm sun from the side with soft long shadows and a clear pale sky. Shot on a 35mm lens at eye level, shallow depth of field, slightly muted true-to-life colour with warm highlights and deep navy shadows, fine film grain. Calm, grounded, quietly optimistic mood. Real places, unstaged and uncluttered. No people, no text, no logos, no signage, no screens showing words. No hands, no lettering, no numbers, no labels, no packaging.

Generated slots: 11. Real photo slots: 1.

## Decision, 28 Nov 2026 (owner)

The generated photos were too loosely related to their pages (rooftops for local SEO, a house at dusk for GEO). Owner chose:

- `band-home` stays a photo (16:9, WebP in `site/public/img/`).
- `home-hero` stays the real portrait.
- All other slots are flat SVG illustrations in the brand palette, built by `design/build_illustrations.py` into `site/public/illustrations/` (0.8 to 5 KB each, no text, no numbers, no people, no logos).
- Website design page uses an illustration until the owner has client permission for real screenshots; the 8 web design reviews are its proof.
- Process photos dropped; process shown as an HTML numbered list.
- Generated photos for the replaced slots remain in `design/results/` (records) only; 22.5 Higgsfield credits were spent on the run.
