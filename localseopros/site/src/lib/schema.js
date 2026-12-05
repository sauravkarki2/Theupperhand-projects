// One JSON-LD @graph per page. Only facts from src/data/site.js and the page's own content.
import { site } from "../data/site.js";
import { byUrl } from "./pages.js";

const ORG = `${site.url}/#business`;
const PERSON = `${site.url}/#saurav`;
const WEBSITE = `${site.url}/#website`;

function abs(path) {
  return new URL(path, site.url).href;
}

function crumbs(page) {
  const parts = page.url.split("/").filter(Boolean);
  const items = [{ name: "Home", url: "/" }];
  let acc = "/";
  for (const part of parts) {
    acc += part + "/";
    const p = byUrl[acc];
    if (p) items.push({ name: p.breadcrumb ?? p.page_name, url: acc });
  }
  return items;
}

export { crumbs };

export function buildGraph(page) {
  const url = abs(page.url);
  const graph = [
    {
      "@type": "ProfessionalService",
      "@id": ORG,
      name: site.name,
      url: site.url + "/",
      telephone: site.phone,
      email: site.email,
      image: abs("/favicon.svg"),
      logo: abs("/favicon.svg"),
      address: {
        "@type": "PostalAddress",
        addressLocality: site.locality,
        addressRegion: site.region,
        postalCode: site.postcode,
        addressCountry: site.country,
      },
      areaServed: [
        { "@type": "City", name: "Melbourne" },
        { "@type": "Country", name: "Australia" },
      ],
      openingHoursSpecification: [
        {
          "@type": "OpeningHoursSpecification",
          dayOfWeek: site.hoursSchema.days,
          opens: site.hoursSchema.opens,
          closes: site.hoursSchema.closes,
        },
      ],
      founder: { "@id": PERSON },
      sameAs: [site.linkedin, site.gbp],
    },
    {
      "@type": "Person",
      "@id": PERSON,
      name: site.owner,
      jobTitle: "SEO consultant for painters",
      worksFor: { "@id": ORG },
      sameAs: [site.linkedin],
    },
    { "@type": "WebSite", "@id": WEBSITE, url: site.url + "/", name: site.name, inLanguage: "en-AU", publisher: { "@id": ORG } },
    {
      "@type": page.type === "blog" ? "WebPage" : page.type === "about" ? "AboutPage" : page.type === "contact" ? "ContactPage" : "WebPage",
      "@id": url + "#webpage",
      url,
      name: page.title,
      description: page.description,
      inLanguage: "en-AU",
      isPartOf: { "@id": WEBSITE },
      about: { "@id": ORG },
      breadcrumb: { "@id": url + "#breadcrumb" },
    },
    {
      "@type": "BreadcrumbList",
      "@id": url + "#breadcrumb",
      itemListElement: crumbs(page).map((c, i) => ({ "@type": "ListItem", position: i + 1, name: c.name, item: abs(c.url) })),
    },
  ];

  if (page.type === "service" && page.service) {
    graph.push({
      "@type": "Service",
      "@id": url + "#service",
      name: page.service.name,
      serviceType: page.service.name,
      description: page.description,
      provider: { "@id": ORG },
      areaServed: [{ "@type": "City", name: "Melbourne" }, { "@type": "Country", name: "Australia" }],
      url,
      ...(page.service.price
        ? {
            offers: {
              "@type": "Offer",
              priceCurrency: "AUD",
              price: String(page.service.price),
              ...(page.service.monthly
                ? { priceSpecification: { "@type": "UnitPriceSpecification", price: String(page.service.price), priceCurrency: "AUD", unitText: "MONTH" } }
                : {}),
              description: page.service.priceNote,
            },
          }
        : {}),
    });
  }

  if (page.type === "blog") {
    graph.push({
      "@type": "BlogPosting",
      "@id": url + "#article",
      headline: page.h1,
      description: page.description,
      datePublished: page.date,
      dateModified: page.date,
      author: { "@type": "Person", "@id": PERSON, name: site.owner, url: abs("/about/") },
      publisher: { "@id": ORG },
      mainEntityOfPage: { "@id": url + "#webpage" },
      image: page.image ? abs(page.image.src) : undefined,
      inLanguage: "en-AU",
    });
  }

  if (page.faqs?.length) {
    graph.push({
      "@type": "FAQPage",
      "@id": url + "#faq",
      mainEntity: page.faqs.map((f) => ({
        "@type": "Question",
        name: f.q,
        acceptedAnswer: { "@type": "Answer", text: f.a.replace(/<[^>]+>/g, "") },
      })),
    });
  }

  return { "@context": "https://schema.org", "@graph": graph };
}
