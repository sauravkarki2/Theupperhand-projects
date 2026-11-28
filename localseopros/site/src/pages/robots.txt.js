import { site } from "../data/site.js";

export function GET() {
  // Noindex pages (like /thanks/) stay crawlable so Google can read their noindex tag.
  const body = ["User-agent: *", "Allow: /", "Disallow: /api/", "", `Sitemap: ${site.url}/sitemap.xml`, ""].join("\n");
  return new Response(body, { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
