# Site audit: localseopros.com.au (production build)

Date: 28 Nov 2026. Build: `npm run build` (16 pages), served with `npx astro preview --port 4322`. Lighthouse 12, mobile (default), 3 runs per page, median reported. Raw JSON for every run is in this folder (`lh-<page>-<run>.json`).

Command used: `npx -y lighthouse@12 http://localhost:4322/<path> --quiet --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,accessibility,best-practices,seo --output=json --output-path=audits/lh-<page>-<run>.json`. I added `--no-sandbox` because Chrome will not start as root in this workspace, and set `CHROME_PATH=/usr/bin/google-chrome`.

## Scores (median of 3, runs in brackets)

| Page | Performance | Accessibility | Best practices | SEO |
|---|---|---|---|---|
| Home `/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |
| Service `/services/local-seo/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |
| Town page | not built | not built | not built | not built |
| Blog post `/blog/how-much-does-seo-cost/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |
| About `/about/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |
| Contact `/contact/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |
| Privacy `/privacy-policy/` | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] | 100 [100, 100, 100] |

Median lab metrics (simulated mobile): LCP 1.20 to 1.65 s, FCP 1.05 to 1.21 s, TBT 0 ms, CLS 0 to 0.01. Page weight 84 to 173 KB.

## Notes on what was and was not measured

- **No town page exists.** The site map has no suburb or town pages by design (they would be thin doorway pages), so that page type was skipped, not faked. The nearest equivalent, the planned /areas-served/ hub, is phase 2.
- **Indexing:** the site is not set to noindex. Only `/thanks/` and the 404 page are noindex, and neither was tested. The SEO score is therefore not held down, and no "without that audit" figure is needed. `is-crawlable` passed on all six pages.
- **Prompt 06 SEO checks:** re-run on this build with `python3 scripts/audit-dist.py`: all checks passed (headings, titles, meta, canonicals, WebP images, name and phone, JSON-LD validity and types, links, robots, sitemap, llms.txt, 404, no em dashes).
- **Not tested:** `/services/`, `/services/ai-seo/`, `/services/website-design/`, `/blog/`, the other four blog posts and `/thanks/`. They use the same templates as the tested pages.
- **Limits of these numbers:** lab data only, from a local preview server with simulated throttling. It has no CDN, no real network latency and no real-user data. Scores on the live Cloudflare site and in Search Console field data can differ. Lighthouse does not check schema correctness or content rules; the dist audit does.

## Fix list

### P1 (under 90, or a failed SEO check from prompt 06)

None. No page scored under 90 in any category, and every prompt 06 SEO check passes.

### P2 (90 to 98)

None. Every category scored 100 on every run.

### P3 (small things, none of them moves a score today)

1. **Home band photo is slightly oversized for a phone** (1 page, `PhotoBand.astro` and home): Lighthouse picks the 960 px file for a ~720 px slot and flags about 25 KB of waste. Fix: add a 720 px size to the srcset.
2. **About portrait is oversized** (1 page, `AboutTemplate.astro`): about 26 KB of waste, and Lighthouse estimates about 300 ms off LCP (1.65 s, the slowest LCP measured). Fix: add a middle width (for example 540 px) to the `widths` list.
3. **No cache headers file** (all pages, site-wide): the preview server sends `Cache-Control: no-cache`, and the site has no `public/_headers`. Repeat visits would re-check fonts and images. Fix: add `public/_headers` with a long immutable cache for `/_astro/*` and `/fonts/*`, and a shorter cache for `/img/*` and `/illustrations/*` (their file names are not hashed). Confirm on the live site once deployed. This does not change the Lighthouse score, which tests a first visit.
4. **Small layout shift on 2 pages** (home and service, CLS 0.01): well inside the "good" range, but the hero image or form may be shifting by a few pixels. Check only if it grows.

## Verdict

The build is as fast and clean as Lighthouse can measure in the lab. The honest unknowns are the live-site numbers (CDN, real devices) and the town pages that do not exist yet.
