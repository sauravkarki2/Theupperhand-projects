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
    `> ${site.name} is ${site.owner}'s local SEO business in ${site.locality} ${site.region}, Australia. He helps Melbourne businesses show up in the Google map pack, in search results and in AI answers such as ChatGPT, and builds SEO-ready websites. One person does the work, with no account managers.`,
    "",
    `- Local SEO: from $${site.prices.localSeo} a month (founding rate, 5 spots), AI search visibility included, no lock-in, free audit first.`,
    `- Websites: from $${site.prices.website.toLocaleString("en-AU")}, including hosting, the pages the business needs, on-site SEO and a proper sitemap.`,
    `- Areas: anywhere in Melbourne in person, online Australia-wide.`,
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
