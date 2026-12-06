import { site } from "../data/site.js";

export function GET() {
  // Noindex pages (like /thanks/) stay crawlable so Google can read their noindex tag.
  // AI search and answer crawlers are named explicitly and allowed, so ChatGPT, Claude, Perplexity,
  // Gemini and Copilot can read and cite the site. Everything else falls under "*".
  const aiBots = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",
    "ClaudeBot", "Claude-SearchBot", "Claude-User",
    "PerplexityBot", "Perplexity-User",
    "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot",
  ];
  const lines = [];
  for (const bot of aiBots) lines.push(`User-agent: ${bot}`, "Allow: /", "Disallow: /api/", "");
  lines.push("User-agent: *", "Allow: /", "Disallow: /api/", "", `Sitemap: ${site.url}/sitemap.xml`, "");
  const body = lines.join("\n");
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
