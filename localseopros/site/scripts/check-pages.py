# Checks every built page against the content rules. Run after `npm run build`: python3 scripts/check-pages.py
import csv, glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
pages = [json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "src/content/pages/*.json"))]
sitemap = {r["url"]: r for r in csv.DictReader(open(os.path.join(ROOT, "..", "research", "site-map.csv")))}
problems, report = [], []

NEVER = [r"\bwe\b", r"\bour team\b", r"\bour experts?\b", r"\bcheap\b", r"guaranteed? #?1", r"\blithic\b", r"\bexpert\b"]
COMPETITORS = ["studiohawk", "sixgun", "supple", "megantic", "impressive", "dilate", "webtouch", "fast cheap websites", "ab digital", "kraken", "visual web", "localsearch"]

def words(obj):
    if isinstance(obj, str):
        return len(re.sub(r"<[^>]+>", " ", obj).split())
    if isinstance(obj, list):
        return sum(words(x) for x in obj)
    if isinstance(obj, dict):
        return sum(words(v) for k, v in obj.items())
    return 0

built = set()
for f in glob.glob(os.path.join(DIST, "**/index.html"), recursive=True):
    built.add("/" + os.path.relpath(os.path.dirname(f), DIST).replace(".", "").strip("/") + "/" if os.path.dirname(f) != DIST else "/")
built = {u.replace("//", "/") for u in built}

for p in sorted(pages, key=lambda x: x["url"]):
    url = p["url"]
    path = os.path.join(DIST, url.strip("/"), "index.html") if url != "/" else os.path.join(DIST, "index.html")
    doc = open(path).read()
    # Quotes from real reviews are copied word for word, so they are excluded from the never-say scan.
    text = html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>|<blockquote.*?</blockquote>|<[^>]+>", " ", doc, flags=re.S))
    title = re.search(r"<title>(.*?)</title>", doc).group(1)
    title = html.unescape(title)
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', doc).group(1))
    h1s = [html.unescape(re.sub(r"<[^>]+>", "", h)) for h in re.findall(r"<h1[^>]*>(.*?)</h1>", doc, re.S)]
    kw = p.get("target_keyword")
    row = {"url": url, "type": p["type"], "title_len": len(title), "desc_len": len(desc)}

    if url not in sitemap and not p.get("noindex"):
        problems.append(f"{url}: not in site-map.csv")
    if url in sitemap and sitemap[url]["title_tag"] != title:
        problems.append(f"{url}: title differs from site map ({title!r} vs {sitemap[url]['title_tag']!r})")
    if len(title) > 60: problems.append(f"{url}: title {len(title)} chars")
    if not 70 <= len(desc) <= 160: problems.append(f"{url}: meta description {len(desc)} chars")
    if len(h1s) != 1: problems.append(f"{url}: {len(h1s)} H1s")
    if kw:
        kw_words = kw.lower().split()
        if not all(w in desc.lower() for w in kw_words): problems.append(f"{url}: meta description missing keyword words '{kw}'")
        if p["type"] != "home" and not all(w in h1s[0].lower() for w in kw_words): problems.append(f"{url}: H1 missing keyword words '{kw}'")
    if "—" in doc: problems.append(f"{url}: em dash")
    low = text.lower()
    for pat in NEVER:
        for m in re.finditer(pat, low):
            problems.append(f"{url}: never-say match '{m.group(0)}' near '{low[max(0,m.start()-40):m.end()+40].strip()}'")
    for c in COMPETITORS:
        if c in low: problems.append(f"{url}: competitor name '{c}'")
    # JSON-LD
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
    if len(blocks) != 1: problems.append(f"{url}: {len(blocks)} JSON-LD blocks")
    else:
        g = json.loads(blocks[0]); row["schema"] = ",".join(sorted({n["@type"] for n in g["@graph"]}))
    # images
    for img in re.findall(r"<img [^>]*>", doc):
        if not re.search(r"\balt(=|\s|>)", img): problems.append(f"{url}: img has no alt attribute")
        for attr in ("width=", "height="):
            if attr not in img: problems.append(f"{url}: img missing {attr} {img[:80]}")
    # internal links
    for href in re.findall(r'href="(/[^"#]*)', doc):
        if href.startswith(("/fonts/", "/favicon", "/_astro/", "/img/", "/illustrations/")): continue
        if href not in built: problems.append(f"{url}: broken internal link {href}")
    if p["type"] == "service":
        wc = words(p["sections"])
        row["section_words"] = wc
        if not 1000 <= wc <= 1300: problems.append(f"{url}: service body {wc} words (need 1,000 to 1,300)")
        if not 5 <= len(p["sections"]) <= 6: problems.append(f"{url}: {len(p['sections'])} sections")
        if len(p["steps"]) != 4: problems.append(f"{url}: {len(p['steps'])} steps")
        if len(p["faqs"]) != 6: problems.append(f"{url}: {len(p['faqs'])} FAQs")
        if not 2 <= len(p["related"]) <= 3: problems.append(f"{url}: {len(p['related'])} related")
        if 'id="estimate"' not in doc: problems.append(f"{url}: no estimate form")
    if p["type"] == "blog":
        row["words"] = words(p["answer"]) + words(p["sections"])
        if p["serviceUrl"] not in p["answer"]: problems.append(f"{url}: first paragraph does not link to its service page")
    if 'href="#estimate"' in doc and 'id="estimate"' not in doc: problems.append(f"{url}: #estimate link without form")
    report.append(row)

for r in report: print(r)
print("\nPROBLEMS:" if problems else "\nPROBLEMS: none")
for x in problems: print(" -", x)
sys.exit(1 if problems else 0)
