// llms.txt: a plain summary of the business and its pages for AI assistants (https://llmstxt.org).
import { indexable } from "../lib/pages.js";
import { site } from "../data/site.js";

const groups = [
  ["Services", (p) => p.type === "service" || p.url === "/services/"],
  ["About and contact", (p) => p.type === "about" || p.type === "contact" || p.type === "home"],
  ["Guides", (p) => p.type === "blog" || p.url === "/blog/"],
];

export function GET() {
  const lines = [
    `# ${site.name}`,
    "",
    `> ${site.name} is ${site.owner}'s local SEO business in ${site.locality} ${site.region}, Australia. He works with one trade, painters in Melbourne: getting painting businesses into the Google map pack, onto page one for the suburbs they work in and into AI answers such as ChatGPT, and building SEO-ready websites for them. One person does the work, with no account managers.`,
    "",
    `- Marketing for painters: three plans at $${site.prices.foundation}, $${site.prices.growth.toLocaleString("en-AU")} and $${site.prices.authority.toLocaleString("en-AU")} a month, founding rate $${site.prices.founding} a month for the first 5 painters, AI search visibility included, month to month, free painter audit first.`,
    `- Websites: from $${site.prices.website.toLocaleString("en-AU")}, including hosting, the pages the business needs, on-site SEO and a proper sitemap.`,
    `- Areas: painters anywhere in Melbourne.`,
    `- Contact: ${site.phone}, ${site.email}, ${site.hoursText}.`,
    "",
  ];
  for (const [title, test] of groups) {
    const items = indexable.filter(test);
    if (!items.length) continue;
    lines.push(`## ${title}`, "");
    for (const p of items) lines.push(`- [${p.page_name}](${new URL(p.url, site.url).href}): ${p.summary ?? p.description}`);
    lines.push("");
  }
  return new Response(lines.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
