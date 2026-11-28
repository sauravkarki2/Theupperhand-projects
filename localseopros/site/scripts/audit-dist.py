#!/usr/bin/env python3
"""Audit the BUILT site in dist/ by reading the raw HTML files (no browser, no fetch).

Usage: python3 scripts/audit-dist.py   (run `npm run build` first)
Exit code 1 if any check fails.
"""
import csv, json, re, sys
from pathlib import Path
from urllib.parse import urlparse, urldefrag
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = "https://localseopros.com.au"
NAME = "Local SEO Pros"
PHONE = "0473 119 978"  # business/client.md, exactly
LINKEDIN = "https://www.linkedin.com/in/saurav-karki-98776b109/"
GBP = "https://share.google/OP4Mf6le0K4xhoJza"
LB_TYPES = {"LocalBusiness", "ProfessionalService", "ProfessionalService", "HomeAndConstructionBusiness"}
PLACEHOLDERS = re.compile(r"lorem|ipsum|todo|tbd|placeholder|your (name|business) here|xxx|coming soon|\[insert|\{\{|example\.com", re.I)

problems = []


def fail(page, check, msg):
    problems.append((page, check, msg))


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


# site map keywords
keywords = {}
with open(ROOT.parent / "research" / "site-map.csv", newline="") as f:
    for r in csv.DictReader(f):
        keywords[r["url"]] = r["target_keyword"].strip().lower()

files = sorted(DIST.rglob("*.html"))
pages = {}
for fp in files:
    rel = fp.relative_to(DIST).as_posix()
    if rel == "index.html":
        url = "/"
    elif rel == "404.html":
        url = "/404.html"
    else:
        url = "/" + rel[: -len("index.html")]
    pages[url] = fp

soups = {u: BeautifulSoup(fp.read_text(encoding="utf-8"), "html.parser") for u, fp in pages.items()}
raws = {u: fp.read_text(encoding="utf-8") for u, fp in pages.items()}
titles = {}
inbound = {u: set() for u in pages}


def exists_internal(path):
    path = urldefrag(path)[0].split("?")[0]
    if path in pages:
        return True
    p = DIST / path.lstrip("/")
    return p.is_file() or (p.is_dir() and (p / "index.html").is_file())


for url, soup in soups.items():
    raw = raws[url]
    is404 = url == "/404.html"

    # 1 headings
    hs = soup.find_all(re.compile(r"^h[1-6]$"))
    h1s = [h for h in hs if h.name == "h1"]
    if len(h1s) != 1:
        fail(url, "1 h1", f"{len(h1s)} H1 elements")
    prev = 0
    for h in hs:
        lvl = int(h.name[1])
        if prev and lvl > prev + 1:
            fail(url, "1 heading skip", f"h{prev} then h{lvl}: {h.get_text(' ', strip=True)[:50]}")
        if not prev and lvl != 1:
            fail(url, "1 heading skip", f"first heading is h{lvl}")
        prev = lvl

    # 2 title
    t = soup.title.get_text() if soup.title else ""
    titles.setdefault(t, []).append(url)
    if not t or len(t) > 60:
        fail(url, "2 title", f"{len(t)} chars: {t}")
    kw = keywords.get(url, "")
    if kw:
        pos = t.lower().find(kw)
        if pos < 0 or pos >= len(t) / 2:
            fail(url, "2 title keyword", f"'{kw}' does not start in first half of: {t}")

    # 3 meta
    m = soup.find("meta", attrs={"name": "description"})
    d = m.get("content", "") if m else ""
    if not (70 <= len(d) <= 160):
        fail(url, "3 meta", f"{len(d)} chars")

    # 4 canonical
    c = soup.find("link", rel="canonical")
    expected = SITE + url
    if not is404:
        if not c or c.get("href") != expected:
            fail(url, "4 canonical", f"{c.get('href') if c else None} != {expected}")

    # 5 images
    for img in soup.find_all("img"):
        src = img.get("src", "")
        if not src.lower().split("?")[0].endswith(".webp"):
            fail(url, "5 image not WebP", src)
        for a in ("width", "height"):
            if not img.get(a):
                fail(url, "5 image attrs", f"{src} missing {a}")
        if not (img.get("alt") or "").strip():
            fail(url, "5 image alt", f"{src} has no alt text")
        for ss in [img.get("srcset", "")] + [s.get("srcset", "") for s in (img.parent.find_all("source") if img.parent.name == "picture" else [])]:
            for part in [p for p in ss.split(",") if p.strip()]:
                u = part.strip().split()[0]
                if not u.lower().endswith(".webp"):
                    fail(url, "5 image not WebP", f"srcset {u}")

    # 6 name and phone, visible text
    visible = BeautifulSoup(raw, "html.parser")
    for s in visible(["script", "style"]):
        s.decompose()
    text = visible.get_text(" ", strip=True)
    if NAME not in text:
        fail(url, "6 name", "business name missing")
    if PHONE not in text:
        fail(url, "6 phone", f"{PHONE} missing")

    # 7 schema
    blocks = soup.find_all("script", type="application/ld+json")
    if len(blocks) != 1:
        fail(url, "7 schema", f"{len(blocks)} JSON-LD blocks")
    graph = []
    for b in blocks:
        try:
            data = json.loads(b.string or "")
        except Exception as e:  # noqa
            fail(url, "7 schema JSON", f"invalid JSON: {e}")
            continue
        graph = data.get("@graph") if isinstance(data, dict) else None
        if not graph:
            fail(url, "7 schema", "no @graph")
            graph = []
    byid = {n.get("@id"): n for n in graph if isinstance(n, dict)}
    types = {}
    for n in graph:
        for ty in ([n.get("@type")] if isinstance(n.get("@type"), str) else n.get("@type", [])):
            types.setdefault(ty, []).append(n)
    lb = [n for ty in LB_TYPES for n in types.get(ty, [])]
    if not lb:
        fail(url, "7 LocalBusiness", "no LocalBusiness subtype")
    else:
        n = lb[0]
        if n.get("name") != NAME:
            fail(url, "7 LocalBusiness name", str(n.get("name")))
        if n.get("telephone") != PHONE:
            fail(url, "7 phone in schema", f"{n.get('telephone')!r} != {PHONE!r}")
        if n.get("url") != SITE + "/":
            fail(url, "7 LocalBusiness url", str(n.get("url")))
        if not n.get("areaServed"):
            fail(url, "7 areaServed", "missing")
        sa = n.get("sameAs") or []
        for want in (LINKEDIN, GBP):
            if want not in sa:
                fail(url, "7 sameAs", f"missing {want}")
    if re.search(r'"(Review|AggregateRating|aggregateRating|reviewRating|itemReviewed)"', json.dumps(graph)):
        fail(url, "7 review schema", "Review/aggregateRating present")
    if url != "/" and not is404 and "BreadcrumbList" not in types:
        fail(url, "7 breadcrumb", "BreadcrumbList missing")
    if url == "/" and "BreadcrumbList" in types:
        pass  # allowed, not required
    if re.fullmatch(r"/services/[^/]+/", url) and "Service" not in types:
        fail(url, "7 Service", "Service missing on service page")
    if url.startswith("/blog/") and url != "/blog/":
        arts = types.get("BlogPosting", []) + types.get("Article", []) + types.get("NewsArticle", [])
        if not arts:
            fail(url, "7 Article", "no Article/BlogPosting")
        for a in arts:
            au = a.get("author")
            au = byid.get(au.get("@id"), au) if isinstance(au, dict) and "@id" in au and len(au) == 1 else au
            if not (isinstance(au, dict) and au.get("name")):
                fail(url, "7 Article author", "author has no name")
            if not a.get("headline") or not a.get("datePublished"):
                fail(url, "7 Article fields", "headline/datePublished missing")
    faq_nodes = types.get("FAQPage", [])
    vis_norm = norm(text)
    for fq in faq_nodes:
        for q in fq.get("mainEntity", []):
            if norm(q.get("name", "")) not in vis_norm:
                fail(url, "7 FAQ not visible", q.get("name", "")[:70])
            ans = norm(re.sub(r"<[^>]+>", "", q.get("acceptedAnswer", {}).get("text", "")))
            if ans[:60] not in vis_norm:
                fail(url, "7 FAQ answer not visible", q.get("name", "")[:70])
    # visible FAQ block without schema
    if soup.find(id="faq") and not faq_nodes:
        fail(url, "7 FAQ schema", "visible FAQ but no FAQPage (informational)")

    # 8 links
    for a in soup.find_all("a", href=True):
        h = a["href"].strip()
        if h.startswith(("mailto:", "tel:", "javascript:")):
            continue
        pu = urlparse(h)
        if pu.scheme in ("http", "https"):
            if pu.netloc != "localseopros.com.au":
                continue
            path = pu.path or "/"
        else:
            path = pu.path or url
        if h.startswith("#"):
            if h != "#" and not soup.find(id=h[1:]):
                fail(url, "8 anchor", f"{h} has no target")
            continue
        if not path.startswith("/"):
            path = url.rsplit("/", 1)[0] + "/" + path
        if not exists_internal(path):
            fail(url, "8 broken link", h)
        else:
            tgt = urldefrag(path)[0]
            if tgt in inbound and tgt != url:
                inbound[tgt].add(url)
        if pu.fragment and exists_internal(path):
            tp = pages.get(path)
            if tp and not soups[path].find(id=pu.fragment):
                fail(url, "8 anchor", f"{h} target id missing")

    # 10 em dash / placeholders (raw HTML, everything)
    if "—" in raw or "&mdash;" in raw or "&#8212;" in raw or "&#x2014;" in raw:
        fail(url, "10 em dash", "present in raw HTML")
    attrs = " ".join(str(v) for tag in soup.find_all(True) for k, v in tag.attrs.items() if k in ("alt", "title", "content", "aria-label", "placeholder", "value") and isinstance(v, str))
    scan = text + " " + attrs
    pm = PLACEHOLDERS.search(scan)
    if pm:
        i = pm.start()
        fail(url, "10 placeholder", scan[max(0, i - 30): i + 40])

for t, us in titles.items():
    if len(us) > 1:
        fail(", ".join(us), "2 title unique", t)

# 8 inbound
for u, srcs in inbound.items():
    if u != "/" and u != "/404.html" and not srcs:
        fail(u, "8 no inbound link", "no other page links here")

# 8 blog posts link to their service page
sm = {}
with open(ROOT.parent / "research" / "site-map.csv", newline="") as f:
    pass
for u, soup in soups.items():
    if u.startswith("/blog/") and u != "/blog/":
        body = soup.find("main")
        hrefs = [a["href"] for a in body.find_all("a", href=True)]
        if not any(re.match(r"^(https://localseopros\.com\.au)?/services/[^/]+/$", h) for h in hrefs):
            fail(u, "8 blog to service", "no link to a /services/<page>/ in main")

# 9 files
for fn in ("robots.txt", "sitemap.xml", "llms.txt", "404.html"):
    if not (DIST / fn).is_file():
        fail("(site)", "9 files", f"{fn} missing")
if (DIST / "robots.txt").is_file():
    rb = (DIST / "robots.txt").read_text()
    if f"Sitemap: {SITE}/sitemap.xml" not in rb:
        fail("(site)", "9 robots", "no absolute Sitemap line")
if (DIST / "sitemap.xml").is_file():
    locs = re.findall(r"<loc>(.*?)</loc>", (DIST / "sitemap.xml").read_text())
    for l in locs:
        p = l.replace(SITE, "")
        if p not in pages:
            fail("(site)", "9 sitemap", f"{l} is not a built page")
        else:
            rob = soups[p].find("meta", attrs={"name": "robots"})
            if rob and "noindex" in rob.get("content", ""):
                fail("(site)", "9 sitemap", f"{l} is noindex")
    if len(set(locs)) != len(locs):
        fail("(site)", "9 sitemap", "duplicate URLs")
    for u, s in soups.items():
        rob = s.find("meta", attrs={"name": "robots"})
        if not (rob and "noindex" in rob.get("content", "")) and u != "/404.html" and SITE + u not in locs:
            fail(u, "9 sitemap", "indexable page missing from sitemap")
if (DIST / "llms.txt").is_file():
    if NAME not in (DIST / "llms.txt").read_text():
        fail("(site)", "9 llms", "business name missing")

# 5 shipped images
for fp in DIST.rglob("*"):
    if fp.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".avif", ".svg") and fp.name != "favicon.svg":
        problems.append((fp.relative_to(DIST).as_posix(), "5 shipped file", f"{fp.suffix} in dist"))

# 10 non-HTML text files
for fn in ("robots.txt", "sitemap.xml", "llms.txt"):
    p = DIST / fn
    if p.is_file():
        tx = p.read_text()
        if "—" in tx:
            problems.append((fn, "10 em dash", "present"))

print(f"Pages checked: {len(pages)}")
for u in sorted(pages):
    print("  ", u)
if problems:
    print(f"\n{len(problems)} problem(s):")
    for p in problems:
        print(" -", *p, sep=" | ")
    sys.exit(1)
print("\nAll checks passed.")
