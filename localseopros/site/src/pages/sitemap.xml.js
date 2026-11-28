import { indexable } from "../lib/pages.js";
import { site } from "../data/site.js";

export function GET() {
  const urls = indexable
    .map((p) => `  <url><loc>${new URL(p.url, site.url).href}</loc>${p.date ? `<lastmod>${p.date}</lastmod>` : ""}</url>`)
    .join("\n");
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`;
  return new Response(body, { headers: { "Content-Type": "application/xml; charset=utf-8" } });
}
