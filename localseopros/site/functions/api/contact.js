// Cloudflare Pages Function: POST /api/contact
// Receives the free audit form, drops bots caught by the honeypot, emails the request, then redirects to /thanks/.
//
// Email delivery uses the Resend API when these environment variables are set in Cloudflare Pages:
//   RESEND_API_KEY  (secret)        API key from resend.com
//   CONTACT_TO      e.g. saurav@localseopros.com.au
//   CONTACT_FROM    e.g. "Local SEO Pros <forms@localseopros.com.au>" (domain verified in Resend)
// Without them the request is only written to the function log, so nothing is lost while you set it up.

const MAX = { name: 100, business: 120, email: 160, phone: 40, website: 200, suburb: 80, message: 2000, page: 200 };

function clean(value, max) {
  return String(value ?? "").replace(/[\u0000-\u001f\u007f]/g, " ").trim().slice(0, max);
}

function redirect(request, path) {
  return Response.redirect(new URL(path, request.url).toString(), 303);
}

export async function onRequestPost({ request, env }) {
  let form;
  try {
    form = await request.formData();
  } catch {
    return new Response("Bad request", { status: 400 });
  }

  // Honeypot: real people never see or fill this field. Pretend success so bots learn nothing.
  if (clean(form.get("company_site"), 200)) return redirect(request, "/thanks/");

  const data = Object.fromEntries(Object.entries(MAX).map(([k, max]) => [k, clean(form.get(k), max)]));
  if (!data.name || !data.business || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
    return new Response("Please go back and fill in your name, business name and a valid email.", { status: 422 });
  }

  const text = [
    `New free SEO audit request from ${data.page || "the website"}`,
    "",
    `Name: ${data.name}`,
    `Business: ${data.business}`,
    `Email: ${data.email}`,
    `Phone: ${data.phone || "-"}`,
    `Website: ${data.website || "-"}`,
    `Suburb: ${data.suburb || "-"}`,
    "",
    data.message || "(no message)",
  ].join("\n");

  if (env.RESEND_API_KEY && env.CONTACT_TO && env.CONTACT_FROM) {
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: env.CONTACT_FROM,
        to: [env.CONTACT_TO],
        reply_to: data.email,
        subject: `Free SEO audit request: ${data.business}`,
        text,
      }),
    });
    if (!res.ok) {
      console.error("Email send failed", res.status, await res.text());
      return new Response(`Sorry, that did not send. Please call 0473 119 978 or email saurav@localseopros.com.au.`, { status: 502 });
    }
  } else {
    console.log("Audit request (email not configured):\n" + text);
  }

  return redirect(request, "/thanks/");
}

export function onRequestGet({ request }) {
  return redirect(request, "/contact/");
}
