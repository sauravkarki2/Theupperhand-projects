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

### P3 (small things, none of them moves a score)

Fixed in a follow-up (scores re-measured, 3 runs per page, all still 100 in every category; the first-round results are in `audits/before/`):

1. **Home band photo:** added a 768 px size to the srcset. Lighthouse's "properly size images" audit now passes on all six pages. Its newer "image delivery" insight still lists about 24 KB on the home page.
2. **About portrait:** added a 640 px width. The same "image delivery" insight still lists about 26 KB, and LCP is unchanged at 1.65 s, so this one is not fixed.
3. **Cache headers:** added `public/_headers` (1 year, immutable for `/_astro/*` and `/fonts/*`; 1 week for `/img/*` and `/illustrations/*`). It is in `dist/`, but Lighthouse cannot test it on the preview server, so confirm on the live site.
4. **Layout shift (home and service, CLS 0.010):** Lighthouse blames the late-loading bold and italic web fonts. I added metric-matched fallback fonts. CLS did not change, so this is unresolved. The fallback fonts are harmless but unproven. The next thing to try is preloading the bold font files, which costs extra early bytes.

## Verdict

The build is as fast and clean as Lighthouse can measure in the lab. The honest unknowns are the live-site numbers (CDN, real devices) and the town pages that do not exist yet.
