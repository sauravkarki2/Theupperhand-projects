# Writes design/image-slots.md and design/image-slots.json from one list of scenes.
import json

STYLE = ("Natural late-afternoon light in early autumn in suburban Melbourne, low warm sun from the side with soft long "
         "shadows and a clear pale sky. Shot on a 35mm lens at eye level, shallow depth of field, slightly muted "
         "true-to-life colour with warm highlights and deep navy shadows, fine film grain. Calm, grounded, quietly "
         "optimistic mood. Real places, unstaged and uncluttered. No people, no text, no logos, no signage, no screens "
         "showing words.")
NEG = " No hands, no lettering, no numbers, no labels, no packaging."

# slot, page, use, aspect, scene
S = [
 ("home-hero", "/", "Home hero", "real", "REAL PHOTO: business/assets/saurav-portrait (owner supplied). Not generated."),
 ("tile-local-seo", "/", "Home service tile: Local SEO (money-maker)", "4:3",
  "An elevated view over a quiet suburban Melbourne neighbourhood: terracotta and grey tiled rooftops, gum trees, a small strip of low shops with plain awnings, streets curving away."),
 ("tile-ai-seo", "/", "Home service tile: AI SEO (money-maker)", "4:3",
  "A tidy home office desk by a tall window, a closed silver laptop, a ceramic mug and a small trailing plant, the window glass catching the last warm light."),
 ("band-home", "/", "Home full-width photo band", "16:9",
  "A wide view across Melbourne's northern suburbs from a low hill: rooftops, trees and power lines in the foreground, the distant city skyline small and hazy on the horizon."),
 ("hero-local-seo", "/services/local-seo/", "Service hero: Local SEO", "4:3",
  "A quiet suburban shopping street corner: a small cafe with a plain dark green awning, two empty outdoor chairs, a street tree casting long shadows on the footpath. All shopfronts plain, without any signs."),
 ("hero-ai-seo", "/services/ai-seo/", "Service hero: AI SEO", "4:3",
  "A window at dusk, the last warm glow in the sky, looking out over suburban rooftops and a few lit windows, a desk in soft focus in the foreground with a small brass lamp switched on."),
 ("hero-website-design", "/services/website-design/", "Service hero: Website design", "4:3",
  "A bright timber desk with loose sheets of plain paper showing simple pencil-drawn boxes and lines, a sharpened pencil, and a laptop half open with its screen turned away."),
 ("process-local-seo-1-audit", "/services/local-seo/", "Process 1: Audit", "4:3",
  "An open notebook with blank cream pages and a pencil on a worn timber table, a flat white coffee beside it, window light falling across the paper."),
 ("process-local-seo-2-profile", "/services/local-seo/", "Process 2: Business Profile and map", "4:3",
  "A low aerial view of a suburban street grid: rows of houses, a roundabout, a small park with gum trees, long late-afternoon shadows."),
 ("process-local-seo-3-pages", "/services/local-seo/", "Process 3: Pages and listings", "4:3",
  "A kitchen bench with a laptop seen from behind so the screen faces away, a glass of water and a small succulent in a terracotta pot."),
 ("process-local-seo-4-report", "/services/local-seo/", "Process 4: Monthly report", "4:3",
  "Two cups of coffee on a small round cafe table by a window, two chairs pulled in, sunlight across the tabletop."),
 ("process-ai-seo-1-check", "/services/ai-seo/", "Process 1: Check what AI says now", "4:3",
  "A smartphone lying face down on a dark timber desk beside a reading lamp and a pair of glasses, warm evening light."),
 ("process-ai-seo-2-facts", "/services/ai-seo/", "Process 2: Clear business facts", "4:3",
  "A neat stack of plain blank index cards held with a black binder clip on a light desk, a fountain pen lying beside them."),
 ("process-ai-seo-3-mentions", "/services/ai-seo/", "Process 3: Consistent mentions across the web", "4:3",
  "A row of plain blank white envelopes fanned out on a linen tablecloth, soft side light."),
 ("process-ai-seo-4-monitor", "/services/ai-seo/", "Process 4: Monthly AI visibility check", "4:3",
  "A desk at dusk with a closed laptop, a single glowing desk lamp and a window showing a fading orange sky over rooftops."),
 ("process-web-1-plan", "/services/website-design/", "Process 1: Plan the pages", "4:3",
  "Overhead view of several sheets of plain paper with simple pencil wireframe boxes and arrows, a pencil and an eraser, on a pale oak table."),
 ("process-web-2-design", "/services/website-design/", "Process 2: Design", "4:3",
  "Blank fabric and card colour swatches in navy, warm off-white and burnt orange fanned out on a desk beside a small potted fern."),
 ("process-web-3-build", "/services/website-design/", "Process 3: Build", "4:3",
  "A laptop on a standing desk at an angle, its screen glowing with soft out-of-focus abstract colour blocks only, a mechanical keyboard and a cup of tea."),
 ("process-web-4-launch", "/services/website-design/", "Process 4: Launch", "4:3",
  "A tidy desk at the end of the day: closed laptop, a phone lying face down, a single lamp on, chair pushed in."),
 ("blog-seo-cost", "/blog/how-much-does-seo-cost/", "Blog: How much does SEO cost", "4:3",
  "A closed leather-bound ledger notebook and a fountain pen on a timber desk next to a small potted plant, side light."),
 ("blog-website-cost", "/blog/how-much-does-a-website-cost/", "Blog: How much does a website cost", "4:3",
  "Plain natural wooden building blocks stacked into a simple house shape on a light table, soft window light."),
 ("blog-geo", "/blog/what-is-generative-engine-optimisation/", "Blog: What is GEO", "4:3",
  "A suburban street at dusk, the last warm glow in the sky, with a single warmly lit window in a weatherboard house, a lone street lamp just switched on."),
 ("blog-gbp-optimisation", "/blog/how-to-optimise-google-business-profile/", "Blog: Optimise your Google Business Profile", "4:3",
  "A small shop's glass front door standing slightly open, warm interior light spilling onto a clean tiled step, a potted olive tree beside it, no signage."),
 ("blog-google-reviews", "/blog/how-to-get-more-google-reviews/", "Blog: Get more Google reviews", "4:3",
  "A small brass service bell on a timber shop counter beside a vase of native flowers, soft afternoon light."),
]

slots = []
md = ["# Image slots", "",
      "Model: FLUX.2 [pro] (Higgsfield `flux_2`, variant `pro`, resolution 2k). 4:3 by default; full-width band at 16:9.",
      "Every prompt = scene + the style block from design/style.md section 6 + extra negatives. Real photos in business/photos/ are used first (none supplied yet; the owner portrait covers the home hero).",
      "", "| # | Slot | Page | Use | Aspect | Scene |", "|---|---|---|---|---|---|"]
S = [x for x in S if not x[0].startswith("process-")]  # owner dropped process photos 28 Nov 2026: steps shown as HTML instead
for i, (slot, page, use, ar, scene) in enumerate(S, 1):
    md.append(f"| {i} | `{slot}` | {page} | {use} | {ar} | {scene} |")
    if ar != "real":
        slots.append({"slot": slot, "page": page, "aspect_ratio": ar, "prompt": scene + " " + STYLE + NEG})
md += ["", "## Style block appended to every prompt", "", "> " + STYLE + NEG, "",
       f"Generated slots: {len(slots)}. Real photo slots: {len(S) - len(slots)}."]
open("/home/claude/design/image-slots.md", "w").write("\n".join(md) + "\n")
json.dump(slots, open("/home/claude/design/image-slots.json", "w"), indent=2)
print(len(slots), "slots to generate")
