// One JSON file per page in src/content/pages/. This list drives routes, sitemap.xml, robots.txt and llms.txt.
const modules = import.meta.glob("../content/pages/*.json", { eager: true });

export const pages = Object.values(modules)
  .map((m) => m.default ?? m)
  .sort((a, b) => a.url.localeCompare(b.url));

export const byUrl = Object.fromEntries(pages.map((p) => [p.url, p]));

export const indexable = pages.filter((p) => !p.noindex);

export function pathParam(url) {
  const trimmed = url.replace(/^\/|\/$/g, "");
  return trimmed === "" ? undefined : trimmed;
}

export function linkTo(url) {
  const p = byUrl[url];
  if (!p) throw new Error(`Link to a page that is not in the site map: ${url}`);
  return p;
}
