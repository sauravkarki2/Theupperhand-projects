# Painter switch audit, 5 Dec 2026 (branch painters-rebrand, NOT deployed)

Lighthouse 12, mobile, production build served with `npx astro preview --port 4322`, 3 runs per page, median. Same command as audits/audit.md. Baseline (current site before any change) is in `audits/baseline-2026-12-05/`.

| Page | Baseline (before) | After painter switch |
|---|---|---|
| Home `/` | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| Service `/services/painter-marketing/` (was /services/local-seo/) | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| Service `/services/websites-for-painters/` | not run | 100 / 100 / 100 / 100 |
| Blog `/blog/hipages-alternatives-for-painters/` (new; baseline used /blog/how-much-does-seo-cost/) | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| Blog `/blog/how-to-get-painting-leads/` (new) | not run | 100 / 100 / 100 / 100 |
| About | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| Contact | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| Privacy | 100 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |

Order: Performance / Accessibility / Best practices / SEO. Every run of every page scored 100 in all four. Home LCP 1.5 to 1.6 s (simulated mobile).

Prompt 06 checks (`scripts/audit-dist.py`): all passed on 17 pages (one H1, titles 60 or fewer with keyword, meta 70 to 160, canonicals, WebP images, name and phone, valid JSON-LD, links, robots, sitemap, llms.txt, 404, no em dashes).

`scripts/check-pages.py`: one known exception. Service pages list 1 related service, not 2 or 3, because the site now has only two services.

Redirects: `public/_redirects` sends /services/local-seo/ and /services/ai-seo/ to /services/painter-marketing/, and /services/website-design/ to /services/websites-for-painters/ (301). Cloudflare Pages reads this file on deploy.

Limits: lab data from a local server, no CDN, no field data. Live scores can differ slightly.
