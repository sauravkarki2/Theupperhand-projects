# Flat SVG illustrations in the brand palette. No text, no numbers, no people, no logos.
# Output: design/illustrations-src/<slot>.svg (viewBox 800x600, 4:3). Run site/scripts/render-illustrations.py afterwards to make the shipped WebP files.
import math, os

INK, INK2, PAPER, SAND, CORAL, CDEEP, TEAL, TDEEP, SLATE, MIST, WHITE = (
    "#14213D", "#1C2B4D", "#FBF8F3", "#F1EADF", "#E4572E", "#B8401C", "#1F7A6E", "#17645A", "#5B6472", "#C8CEDA", "#FFFFFF")
TEAL_L, MIST_L, CORAL_L = "#D5E7E2", "#E4E8EF", "#F7D9CE"
OUT = os.path.join(os.path.dirname(__file__), "illustrations-src")
os.makedirs(OUT, exist_ok=True)


def svg(body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" role="img" aria-label="{label}">'
            f'<rect width="800" height="600" fill="{SAND}"/>{body}</svg>')


def r(x, y, w, h, fill, rx=8, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def line(x, y, w, fill=MIST, h=12):
    return r(x, y, w, h, fill, h / 2)


def star(cx, cy, s, fill=CORAL):
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rad = s if i % 2 == 0 else s * 0.45
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy - rad * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def stars(x, y, s=9, n=5, fill=CORAL):
    return "".join(star(x + i * s * 2.4, y, s, fill) for i in range(n))


def pin(cx, cy, s, fill=CORAL, dot=WHITE):
    # map pin: circle head with point
    return (f'<path d="M{cx} {cy + s * 1.6} C{cx - s * 0.3} {cy + s * 0.9} {cx - s} {cy + s * 0.5} {cx - s} {cy - s * 0.1} '
            f'A{s} {s} 0 1 1 {cx + s} {cy - s * 0.1} C{cx + s} {cy + s * 0.5} {cx + s * 0.3} {cy + s * 0.9} {cx} {cy + s * 1.6}Z" fill="{fill}"/>'
            f'<circle cx="{cx}" cy="{cy - s * 0.1}" r="{s * 0.38}" fill="{dot}"/>')


def map_bg(x, y, w, h):
    # stylised street map clipped to a rounded panel
    cid = f"m{x}{y}"
    roads = (f'<path d="M{x - 20} {y + h * 0.62} C{x + w * 0.3} {y + h * 0.5} {x + w * 0.55} {y + h * 0.78} {x + w + 20} {y + h * 0.6}" stroke="{WHITE}" stroke-width="22" fill="none"/>'
             f'<path d="M{x + w * 0.38} {y - 20} C{x + w * 0.45} {y + h * 0.4} {x + w * 0.3} {y + h * 0.7} {x + w * 0.42} {y + h + 20}" stroke="{WHITE}" stroke-width="16" fill="none"/>'
             f'<path d="M{x + w * 0.75} {y - 20} L{x + w * 0.68} {y + h + 20}" stroke="{WHITE}" stroke-width="12" fill="none"/>'
             f'<path d="M{x - 20} {y + h * 0.22} L{x + w + 20} {y + h * 0.3}" stroke="{WHITE}" stroke-width="10" fill="none"/>')
    blocks = (r(x + w * 0.05, y + h * 0.32, w * 0.25, h * 0.2, MIST_L, 6) + r(x + w * 0.48, y + h * 0.36, w * 0.17, h * 0.16, MIST_L, 6)
              + r(x + w * 0.8, y + h * 0.36, w * 0.17, h * 0.18, MIST_L, 6) + r(x + w * 0.05, y + h * 0.72, w * 0.25, h * 0.2, MIST_L, 6)
              + r(x + w * 0.5, y + h * 0.05, w * 0.15, h * 0.13, MIST_L, 6))
    park = f'<ellipse cx="{x + w * 0.6}" cy="{y + h * 0.86}" rx="{w * 0.16}" ry="{h * 0.1}" fill="{TEAL_L}"/>' \
           f'<ellipse cx="{x + w * 0.15}" cy="{y + h * 0.12}" rx="{w * 0.12}" ry="{h * 0.08}" fill="{TEAL_L}"/>'
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#EAE3D6"/>{park}{blocks}{roads}</g>')


def card(x, y, w, h, highlight=False):
    out = r(x, y, w, h, WHITE, 12, f'stroke="{CORAL if highlight else MIST}" stroke-width="{3 if highlight else 1.5}"')
    out += r(x + 16, y + 16, 44, 44, TEAL_L if not highlight else CORAL_L, 10)
    out += line(x + 76, y + 20, w * 0.45, INK if highlight else SLATE, 12)
    out += stars(x + 84, y + 50, 7, 5, CORAL if highlight else MIST)
    out += line(x + 76, y + 64, w * 0.3, MIST, 10) if h > 80 else ""
    return out


def browser(x, y, w, h, scale=1.0):
    bar = 34 * scale
    out = r(x, y, w, h, WHITE, 14, f'stroke="{MIST}" stroke-width="1.5"')
    out += f'<path d="M{x} {y + 14} a14 14 0 0 1 14 -14 h{w - 28} a14 14 0 0 1 14 14 v{bar - 14} h-{w}z" fill="{INK}"/>'
    for i, c in enumerate((CORAL, MIST, MIST)):
        out += f'<circle cx="{x + 22 + i * 18}" cy="{y + bar / 2}" r="5" fill="{c}"/>'
    out += line(x + 90, y + bar / 2 - 5, w * 0.4, INK2, 10)
    return out, y + bar


def chat_bubble(x, y, w, h, fill, tail="left"):
    tx = x + 30 if tail == "left" else x + w - 30
    t = f'<path d="M{tx - 12} {y + h - 2} L{tx - (20 if tail == "left" else -20)} {y + h + 22} L{tx + 12} {y + h - 2}Z" fill="{fill}"/>'
    return r(x, y, w, h, fill, 18) + t


def sparkle(cx, cy, s, fill=CORAL):
    return f'<path d="M{cx} {cy - s} Q{cx + s * 0.18} {cy - s * 0.18} {cx + s} {cy} Q{cx + s * 0.18} {cy + s * 0.18} {cx} {cy + s} Q{cx - s * 0.18} {cy + s * 0.18} {cx - s} {cy} Q{cx - s * 0.18} {cy - s * 0.18} {cx} {cy - s}Z" fill="{fill}"/>'


def tick_box(x, y, done=True):
    out = r(x, y, 30, 30, WHITE, 7, f'stroke="{TEAL if done else MIST}" stroke-width="2"')
    if done:
        out += f'<path d="M{x + 7} {y + 15} l6 6 l11 -12" stroke="{TEAL}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


ILL = {}

# Local SEO tile: neighbourhood map, one business pinned above the rest
ILL["tile-local-seo"] = ("Map of a neighbourhood with one business pin standing out",
    map_bg(60, 60, 680, 480) + pin(250, 300, 18, SLATE) + pin(560, 250, 18, SLATE) + pin(470, 430, 16, SLATE)
    + f'<ellipse cx="400" cy="372" rx="38" ry="10" fill="{INK}" opacity="0.18"/>' + pin(400, 270, 46, CORAL))

# Local SEO hero: map pack (map + three listings, first highlighted)
ILL["hero-local-seo"] = ("Google map pack style results with one listing highlighted at the top",
    map_bg(50, 50, 330, 500) + pin(215, 230, 30, CORAL) + pin(130, 400, 18, SLATE) + pin(300, 140, 18, SLATE)
    + card(410, 90, 340, 120, True) + card(410, 240, 340, 110) + card(410, 380, 340, 110))

# AI SEO tile: a question and an AI answer that recommends a local business
ILL["tile-ai-seo"] = ("A chat where an AI answer recommends a local business",
    chat_bubble(330, 70, 400, 90, INK, "right") + line(360, 100, 280, MIST) + line(360, 124, 180, MIST)
    + chat_bubble(70, 210, 560, 320, WHITE, "left") + sparkle(112, 252, 18) + line(145, 245, 300, SLATE) + line(110, 280, 460, MIST) + line(110, 304, 380, MIST)
    + r(110, 340, 480, 150, PAPER, 14, f'stroke="{CORAL}" stroke-width="3"') + pin(160, 395, 22, CORAL) + line(205, 372, 250, INK, 14)
    + stars(213, 412, 9) + line(205, 440, 320, MIST, 10))

# AI SEO hero: AI answer panel with sources, one is the business
ILL["hero-ai-seo"] = ("An AI search answer citing sources, with a local business as the recommended source",
    r(70, 60, 660, 70, WHITE, 35, f'stroke="{MIST}" stroke-width="1.5"') + sparkle(112, 95, 16) + line(145, 89, 360, MIST)
    + r(70, 160, 660, 380, WHITE, 18) + sparkle(110, 200, 14) + line(140, 193, 240, SLATE)
    + line(100, 235, 560, MIST) + line(100, 259, 600, MIST) + line(100, 283, 470, MIST)
    + r(100, 320, 290, 180, PAPER, 14, f'stroke="{CORAL}" stroke-width="3"') + pin(145, 370, 22, CORAL) + line(185, 350, 170, INK, 14) + stars(193, 390, 8) + line(125, 430, 230, MIST, 10) + line(125, 452, 170, MIST, 10)
    + r(410, 320, 290, 80, PAPER, 14, f'stroke="{MIST}" stroke-width="1.5"') + r(430, 342, 36, 36, MIST_L, 8) + line(480, 352, 170, MIST, 12)
    + r(410, 420, 290, 80, PAPER, 14, f'stroke="{MIST}" stroke-width="1.5"') + r(430, 442, 36, 36, MIST_L, 8) + line(480, 452, 140, MIST, 12))

# Website design hero: desktop browser and phone showing the same clean layout
b, top = browser(50, 70, 560, 400)
ILL["hero-website-design"] = ("A website layout shown in a desktop browser and on a phone",
    b + line(90, top + 50, 260, INK, 22) + line(90, top + 86, 220, INK, 22) + line(90, top + 128, 300, MIST) + line(90, top + 150, 250, MIST)
    + r(90, top + 182, 140, 40, CDEEP, 10) + r(400, top + 40, 170, 190, TEAL_L, 12)
    + f'<path d="M400 {top + 230} l55 -70 l40 45 l30 -30 l45 55z" fill="{TEAL}" opacity="0.55"/>'
    + r(90, top + 260, 150, 70, PAPER, 10) + r(255, top + 260, 150, 70, PAPER, 10) + r(420, top + 260, 150, 70, PAPER, 10)
    + r(560, 170, 190, 360, INK, 28) + r(572, 190, 166, 324, WHITE, 18) + line(588, 214, 110, INK, 14) + line(588, 236, 90, INK, 14)
    + line(588, 264, 130, MIST, 9) + line(588, 280, 110, MIST, 9) + r(588, 302, 90, 28, CDEEP, 8) + r(588, 344, 134, 100, TEAL_L, 10)
    + r(588, 456, 134, 42, PAPER, 8))

# Blog: SEO cost (price tag beside a rising set of columns)
ILL["blog-seo-cost"] = ("A price tag next to columns rising over time",
    r(80, 470, 640, 6, MIST, 3) + r(130, 360, 70, 110, MIST, 8) + r(230, 310, 70, 160, TEAL_L, 8) + r(330, 250, 70, 220, TEAL, 8) + r(430, 180, 70, 290, TDEEP, 8)
    + f'<g transform="rotate(-14 610 230)"><path d="M540 150 h120 a14 14 0 0 1 14 14 v170 l-74 60 l-74 -60 v-170 a14 14 0 0 1 14 -14z" fill="{CORAL}"/>'
    f'<circle cx="600" cy="190" r="13" fill="{SAND}"/>' + line(560, 245, 80, CORAL_L, 12) + line(560, 272, 60, CORAL_L, 12) + "</g>"
)

# Blog: website cost (browser window with a price tag hanging from it)
b2, top2 = browser(90, 110, 460, 340)
ILL["blog-website-cost"] = ("A website window with a price tag hanging from its corner",
    b2 + line(130, top2 + 40, 170, INK, 20) + line(130, top2 + 76, 160, MIST) + r(130, top2 + 110, 120, 36, CDEEP, 9)
    + r(320, top2 + 34, 190, 150, TEAL_L, 12) + r(130, top2 + 200, 120, 80, PAPER, 10) + r(265, top2 + 200, 120, 80, PAPER, 10) + r(400, top2 + 200, 110, 80, PAPER, 10)
    + f'<path d="M548 130 C610 140 640 200 640 250" stroke="{INK}" stroke-width="3" fill="none"/>'
    + f'<g transform="rotate(10 640 330)"><path d="M590 250 h100 a12 12 0 0 1 12 12 v140 l-62 50 l-62 -50 v-140 a12 12 0 0 1 12 -12z" fill="{CORAL}"/>'
    f'<circle cx="640" cy="282" r="11" fill="{SAND}"/>' + line(608, 330, 64, CORAL_L, 11) + line(608, 354, 48, CORAL_L, 11) + "</g>")

# Blog: GEO (AI answer drawing on many sources, one business highlighted)
nodes = [(150, 140), (140, 330), (210, 480), (650, 130), (670, 320), (590, 480)]
geo = "".join(f'<line x1="{x}" y1="{y}" x2="400" y2="300" stroke="{MIST}" stroke-width="3"/>' for x, y in nodes)
geo += f'<line x1="400" y1="300" x2="590" y2="480" stroke="{CORAL}" stroke-width="5"/>'
geo += "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{WHITE}" stroke="{MIST}" stroke-width="2"/>' + line(x - 14, y - 4, 28, MIST, 8) for x, y in nodes[:-1])
geo += f'<circle cx="590" cy="480" r="42" fill="{WHITE}" stroke="{CORAL}" stroke-width="4"/>' + pin(590, 478, 20, CORAL)
geo += r(300, 230, 200, 140, INK, 24) + sparkle(400, 290, 34, CORAL) + sparkle(452, 252, 12, CORAL_L) + line(350, 338, 100, INK2, 10)
ILL["blog-geo"] = ("An AI answer drawing on several sources, with one local business highlighted", geo)

# Blog: Google Business Profile optimisation (profile card beside a checklist)
gbp = r(90, 60, 380, 480, WHITE, 18) + f'<clipPath id="cov"><rect x="90" y="60" width="380" height="150" rx="18"/></clipPath>'
gbp += f'<g clip-path="url(#cov)"><rect x="90" y="60" width="380" height="160" fill="{TEAL_L}"/><path d="M90 210 l90 -80 l60 50 l50 -40 l180 70z" fill="{TEAL}" opacity="0.6"/></g>'
gbp += line(120, 240, 230, INK, 18) + stars(128, 284, 9) + line(250, 278, 90, MIST, 10)
for i in range(3):
    gbp += f'<circle cx="{150 + i * 90}" cy="340" r="24" fill="{TEAL_L}"/><circle cx="{150 + i * 90}" cy="340" r="9" fill="{TEAL}"/>'
for i in range(3):
    gbp += f'<circle cx="132" cy="{405 + i * 40}" r="8" fill="{MIST}"/>' + line(152, 399 + i * 40, 220 - i * 40, MIST, 11)
for i, done in enumerate((True, True, True, False)):
    gbp += tick_box(530, 130 + i * 90, done) + line(580, 139 + i * 90, 140 - (i % 2) * 40, INK if done else MIST, 12)
ILL["blog-gbp-optimisation"] = ("A business profile card next to a checklist with most items ticked", gbp)

# Blog: get more Google reviews (stacked review cards)
rev = ""
for i, (x, y, rot) in enumerate(((140, 330, -6), (200, 220, 3), (260, 100, -2))):
    rev += f'<g transform="rotate({rot} {x + 200} {y + 80})">' + r(x, y, 400, 170, WHITE, 16, f'stroke="{MIST}" stroke-width="1.5"')
    rev += f'<circle cx="{x + 46}" cy="{y + 46}" r="24" fill="{[TEAL_L, CORAL_L, MIST_L][i]}"/>' + line(x + 84, y + 34, 140, INK, 12)
    rev += stars(x + 92, y + 66, 8) + line(x + 30, y + 98, 330, MIST, 11) + line(x + 30, y + 122, 260, MIST, 11) + "</g>"
rev += chat_bubble(545, 420, 175, 90, CORAL, "left") + stars(576, 465, 9, 5, WHITE)
ILL["blog-google-reviews"] = ("A stack of five-star review cards", rev)

for slot, (label, body) in ILL.items():
    path = os.path.join(OUT, f"{slot}.svg")
    open(path, "w").write(svg(body, label))
    print(f"{slot:24} {os.path.getsize(path) / 1024:5.1f} KB")
