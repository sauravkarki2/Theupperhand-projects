# Local SEO Pros: visual system

One system for every page. Tokens live in `site/src/styles/global.css` (`@theme`). Brand facts come from `business/brand-voice.md`.

## 1. Palette (owner's colours first)

| Token | Hex | Role |
|---|---|---|
| `ink` | #14213D | Owner colour. Headings, body text, logo, dark bands |
| `paper` | #FBF8F3 | Owner colour. Page background |
| `coral` | #E4572E | Owner colour. Accents only (rules, map-pin dot, borders). Never text, never behind text |
| `teal` | #1F7A6E | Owner colour. Icons and ticks only (non-text) |
| `slate` | #5B6472 | Owner colour. Secondary text, captions |
| `coral-deep` | #B8401C | Text-safe coral. Primary buttons (white text) |
| `coral-dark` | #9A3517 | Primary button hover |
| `coral-soft` | #F59C7E | Coral text on `ink` only |
| `teal-deep` | #17645A | Text-safe teal. Links |
| `sand` | #F1EADF | Alternate light band |
| `ink-2` | #1C2B4D | Cards inside dark bands |
| `mist` | #C8CEDA | Secondary text on dark bands |

Why the extra shades: the approved coral `#E4572E` scores 3.68:1 with white text and 4.34:1 with ink text, both below 4.5:1, so it cannot carry button text. Teal `#1F7A6E` on sand is 4.32:1, so links use `teal-deep`.

### Contrast, measured with the WCAG 2 formula (`design/contrast.py`), never estimated

| Text | Background | Ratio | Result |
|---|---|---|---|
| ink #14213D | paper #FBF8F3 | 15.08:1 | Pass |
| slate #5B6472 | paper #FBF8F3 | 5.65:1 | Pass |
| teal-deep #17645A | paper #FBF8F3 | 6.59:1 | Pass |
| coral-deep #B8401C | paper #FBF8F3 | 5.23:1 | Pass |
| ink #14213D | sand #F1EADF | 13.37:1 | Pass |
| slate #5B6472 | sand #F1EADF | 5.01:1 | Pass |
| teal-deep #17645A | sand #F1EADF | 5.84:1 | Pass |
| coral-deep #B8401C | sand #F1EADF | 4.64:1 | Pass |
| ink #14213D | white #FFFFFF | 15.97:1 | Pass |
| slate #5B6472 | white #FFFFFF | 5.98:1 | Pass |
| teal-deep #17645A | white #FFFFFF | 6.98:1 | Pass |
| white #FFFFFF | ink #14213D | 15.97:1 | Pass |
| paper #FBF8F3 | ink #14213D | 15.08:1 | Pass |
| mist #C8CEDA | ink #14213D | 10.11:1 | Pass |
| coral-soft #F59C7E | ink #14213D | 7.56:1 | Pass |
| white #FFFFFF | ink-2 #1C2B4D | 13.98:1 | Pass |
| mist #C8CEDA | ink-2 #1C2B4D | 8.85:1 | Pass |
| white #FFFFFF | coral-deep #B8401C | 5.54:1 | Pass (primary button) |
| white #FFFFFF | coral-dark #9A3517 | 7.25:1 | Pass (button hover) |
| white #FFFFFF | teal-deep #17645A | 6.98:1 | Pass |
| Not allowed: white on coral #E4572E | | 3.68:1 | Fail |
| Not allowed: ink on coral #E4572E | | 4.34:1 | Fail |
| Not allowed: coral #E4572E on paper | | 3.48:1 | Fail |
| Not allowed: teal #1F7A6E on sand | | 4.32:1 | Fail |

## 2. Type

- Two fonts, self-hosted Latin WOFF2 from `@fontsource`, `font-display: swap`, in `public/fonts/`:
  - Fraunces 600 (normal and italic) for headings, logo and pull quotes.
  - Source Sans 3 400 and 600 for everything else.
- Preload: Fraunces 600 normal and Source Sans 3 400.

| Style | Size | Line height |
|---|---|---|
| h1 | clamp(2.125rem, 1.6rem + 2.6vw, 3.625rem), 34 to 58px | 1.08 |
| h2 | clamp(1.75rem, 1.45rem + 1.4vw, 2.5rem), 28 to 40px | 1.15 |
| h3 | clamp(1.3125rem, 1.2rem + 0.5vw, 1.5rem), 21 to 24px | 1.3 |
| lead | clamp(1.1875rem, 1.1rem + 0.4vw, 1.3125rem), 19 to 21px | 1.55 |
| body | 1.125rem, 18px | 1.65 |
| small | 0.9375rem, 15px | 1.5 |

- Body measure: `max-width: 65ch` (45 to 75 characters per line).
- Headings: more space above than below (h2 2.5em above, 0.5em below; h3 2em above, 0.4em below). `text-wrap: balance`.

## 3. Spacing and layout

- Page container 72rem (1152px), side padding 20px phone, 32px from 640px.
- Section padding: 48px top/bottom on phones, 80px from 768px. Hero 32px top on phones so the call to action stays above the fold.
- Card radius 12px, button radius 8px. Hairline borders `ink` at 10 to 15% opacity.
- Nothing moves on scroll. No scroll animations, no sticky header, no parallax. CSS hover and focus only, 150ms colour transitions, removed for `prefers-reduced-motion`.
- Focus ring: 3px `coral-deep` outline, 3px offset, on every interactive element.
- Mobile menu uses `<details>`, no JavaScript.

## 4. Buttons

| Button | Style | Use |
|---|---|---|
| Primary | `coral-deep` fill, white text, hover `coral-dark` | Only "Get your free SEO audit". One per screen |
| Secondary | 2px `ink` border, ink text, hover fills ink with paper text | "Or call 0473 119 978", header phone |
| Text link | `teal-deep`, underlined, thicker underline on hover | Inline links |

All buttons are at least 48px tall (44px in the header) and full width on phones.

## 5. Section order

### Home page
1. Header: logo, Services, About, Blog, Contact, phone button.
2. Hero (paper): H1, one-sentence offer with price, trust line with portrait, two buttons. Four text elements.
3. Trust line (sand): one real Google review, word for word.
4. Services (paper): three services as an uneven layout (local SEO large, AI SEO and website design smaller). Not three identical icon cards.
5. Photo band (full-bleed image, no text on the photo; caption below).
6. How it works (ink dark band): audit, plan, monthly work, report. Plain numbered list, no "01 / 06" counters.
7. Pricing summary (paper): founding rate $495/month, 5 founding spots, what is included, no lock-in.
8. Reviews (sand): 3 to 4 more real reviews.
9. About Saurav short (paper): portrait, solo-expert story, link to /about/.
10. Suburbs I serve (paper, one short line list).
11. FAQ (paper).
12. Final call to action (ink band) and footer.

### Service page
1. Header.
2. Hero (paper): H1 with the target keyword, offer sentence, trust line, two buttons.
3. Problem and outcome (paper, prose at 65ch).
4. What is included (sand): checklist with teal ticks.
5. Photo band.
6. Process (ink dark band).
7. Price and terms (paper).
8. Proof (sand): relevant reviews or case study.
9. FAQ (paper), answering the People Also Ask questions for that keyword.
10. Related service links and blog post link.
11. Final call to action (ink band) and footer.

## 6. Image style block (copy into every image prompt)

> Natural late-afternoon light in early autumn in suburban Melbourne, low warm sun from the side with soft long shadows and a clear pale sky. Shot on a 35mm lens at eye level, shallow depth of field, slightly muted true-to-life colour with warm highlights and deep navy shadows, fine film grain. Calm, grounded, quietly optimistic mood. Real places, unstaged and uncluttered. No people, no text, no logos, no signage, no screens showing words.

Rules: every image is generated with Higgsfield only after the owner approves the model, settings, count and credit cost. The portrait of Saurav is the only photo with a person.

Approved image set (28 Nov 2026): the real portrait (home hero), one generated photo (`band-home`, the full-width skyline band), and flat SVG illustrations for everything else (service tiles, service heroes, blog posts), built by `design/build_illustrations.py` in the brand palette with no text, numbers, people or logos. Generated photos only where mood is the point; illustrations wherever the image must explain the page. See `design/image-slots.md`.

## 7. Approved home hero copy (owner, 28 Nov 2026)

- H1: "I help Melbourne businesses show up on Google and ChatGPT."
- Offer line: "Local SEO for the Google map pack, search results and AI answers. Free audit first, then from $495 a month. No lock-in."
- Trust line: "No account managers. You talk to me, the person doing the work. Building websites for Melbourne businesses since 2025."
- Buttons: "Get your free SEO audit" (primary), "Or call 0473 119 978" (secondary).
- Portrait alt: "Saurav Karki, founder of Local SEO Pros".
- Copy notes from the owner: avoid "deal with me" (reads as confrontational), avoid "one expert" and "expert" claims, lead with the customer outcome.
- Lighthouse on this version (local preview): 100 / 100 / 100 / 100 on mobile and desktop, LCP 0.6 s mobile.
