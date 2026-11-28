import csv

B = " | Local SEO Pros"
rows = [
# url, page_name, title_tag, page_type, target_keyword, volume, kd, intent, phase, notes
("/", "Home", "Local SEO Melbourne: Map Pack & AI Search" + B, "home", "local seo melbourne", 390, 0, "commercial", 1,
 "Secondary: seo melbourne (1000), seo agency melbourne (1600), seo company melbourne (720). Free audit CTA, phone, solo-expert story, testimonials. Add a short 'suburbs I serve' section (Craigieburn, Epping, Preston, Coburg, anywhere in Melbourne) instead of suburb pages; suburb searches measured at 0 to 50/mo."),
("/services/", "Services", "SEO Services: Local, AI Search & Websites" + B, "hub", "", "", "", "", 1,
 "Hub linking the service pages. No own target to avoid cannibalising home."),
("/services/local-seo/", "Local SEO", "Local SEO Services: One Expert, No Lock-In" + B, "service", "local seo services", 590, 7, "commercial", 1,
 "Money-maker. Merged: local seo agency/company/expert/specialist, small business seo (480), seo for small business (390), seo packages for small business (140), google maps seo (50). FAQ: what is local SEO, is it worth it, how long it takes. Monthly inclusions and $495 founding rate."),
("/services/ai-seo/", "AI SEO (AEO and GEO)", "AI SEO Services: Get Recommended by ChatGPT" + B, "service", "ai seo services", 260, 11, "commercial", 1,
 "Money-maker, included in the local SEO plan. Merged: ai seo agency (390), ai search optimisation (110), chatgpt seo (70), llm seo (70). FAQ: how to get ChatGPT to recommend my business."),
("/services/website-design/", "Website Design", "Web Design Melbourne: SEO-Ready From $1,500" + B, "service", "web design melbourne", 1900, 39, "commercial", 1,
 "Secondary service. Merged: melbourne web design, website designer melbourne (590), small business web design melbourne (170), website redesign melbourne. 8 web design testimonials live here."),
("/about/", "About Saurav", "SEO Consultant Melbourne: Meet Saurav" + B, "about", "seo consultant melbourne", 880, 17, "commercial", 1,
 "Solo expert story, portrait, since 2025, LinkedIn link. SERP shows one-person consultant pages rank."),
("/contact/", "Contact", "Contact: Free SEO Audit or Call Me" + B, "contact", "", "", "", "", 1,
 "Free audit form, phone 0473 119 978, Calendly as optional third option, Craigieburn VIC, 9am to 7pm 7 days. 'free seo audit' not targeted: SERP is tools."),
("/privacy-policy/", "Privacy Policy", "Privacy Policy" + B, "legal", "", "", "", "", 1, "Required for the audit form."),
("/blog/", "Blog", "SEO Tips for Australian Local Businesses" + B, "hub", "", "", "", "", 1,
 "Blog index. Parent of every post so no post is orphaned (AI Ranking structure rule)."),
("/blog/how-much-does-seo-cost/", "How much does SEO cost in Australia?", "SEO Cost in Australia: What You Really Pay" + B, "blog", "seo cost", 320, 0, "commercial", 1,
 "SERP = all price guides. Merged: cost of seo, seo cost australia (140), how much does seo cost in australia (50). Links to /services/local-seo/."),
("/blog/how-much-does-a-website-cost/", "How much does a website cost in Australia?", "Website Design Cost: Australian Prices" + B, "blog", "website design cost", 260, 17, "commercial", 1,
 "SERP = all cost guides. Merged: website design cost australia (90), web design melbourne prices (40). Links to /services/website-design/."),
("/blog/what-is-generative-engine-optimisation/", "What is generative engine optimisation (GEO)?", "Generative Engine Optimisation, Explained" + B, "blog", "generative engine optimisation", 140, 44, "informational", 1,
 "SERP = explainers. Covers answer engine optimisation (70) and how to get recommended by ChatGPT (PAA). Links to /services/ai-seo/."),
("/blog/how-to-optimise-google-business-profile/", "How to optimise your Google Business Profile", "Google Business Profile Optimisation Guide" + B, "blog", "google business profile optimisation", 90, 31, "commercial", 1,
 "SERP = checklists. US spelling variant 'optimization' has 390 in the same cluster. Links to /services/local-seo/."),
("/blog/how-to-get-more-google-reviews/", "How to get more Google reviews", "How to Get More Google Reviews (No Tricks)" + B, "blog", "how to get more google reviews", 70, 0, "informational", 1,
 "SERP = how-to articles. Includes Google's no-incentives rule. Links to /services/local-seo/."),
("/services/seo-for-tradies/", "SEO for Tradies", "SEO for Tradies: More Local Jobs" + B, "service", "seo for tradies", 260, 0, "commercial", 2,
 "Phase 2, once there is a tradie result to show. Merged: seo for plumbers (140), seo for electricians (140), seo for builders (40), seo agency for tradies (50)."),
("/areas-served/", "Areas Served", "Areas I Serve: Melbourne, Geelong & Beyond" + B, "hub", "", "", "", "", 2,
 "Phase 2 hub, built together with the Geelong page. Lists areas and links each to the service pages."),
("/areas-served/geelong-vic/", "SEO Geelong", "SEO Geelong: Local SEO & AI Search" + B, "area", "seo geelong", 210, 0, "informational", 2,
 "Phase 2. SERP shows dedicated Geelong pages. Needs Geelong-specific content to be 50% different from home."),
]

problems = []
targets = [r[4] for r in rows if r[4]]
if len(targets) != len(set(targets)):
    problems.append("duplicate target keyword")
for r in rows:
    url, name, title, kw = r[0], r[1], r[2], r[4]
    if len(title) > 60:
        problems.append(f"{url}: title {len(title)} chars")
    if kw:
        pos = title.lower().find(kw)
        if pos < 0:
            problems.append(f"{url}: title missing '{kw}'")
        elif pos > len(title) / 2:
            problems.append(f"{url}: keyword not in first half")
    if "—" in title or "—" in r[9]:
        problems.append(f"{url}: em dash")
    if url != url.lower() or not url.endswith("/"):
        problems.append(f"{url}: bad url")

for r in rows:
    print(f"{len(r[2]):>2}  {r[2]}")
print("PROBLEMS:", problems or "none")

with open("/home/claude/research/site-map.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["url", "page_name", "title_tag", "page_type", "target_keyword", "volume", "kd", "intent", "phase", "notes"])
    w.writerows(rows)
