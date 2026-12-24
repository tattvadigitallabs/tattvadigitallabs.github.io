"""
Builds the Tattva Digital Labs website from the app registry (apps.py) and content/.

    python3 scripts/build_site.py .

Every page that lists apps (home, /apps/, privacy, support) is generated from APPS, so adding an app to the
registry is enough for it to appear everywhere.
"""
import html as html_lib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from apps import APPS, GENERAL_FAQ, by_category  # noqa: E402
from site_lib import BASE, EMAIL, FOOT, art, case_picture, faq_block, head, page, phone, product_head, read, thumb  # noqa: E402

root = sys.argv[1]
content_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")


# ---------------- Building blocks ----------------

def on_play(app):
    return app["status"] == "live" and app.get("play_url")


def on_web(app):
    return app.get("web_url") and not on_play(app)


def main_action(app):
    """The one thing a visitor can do with this product today."""
    if on_play(app):
        return f'<a class="btn" href="{app["play_url"]}">Get it on Google Play</a>'
    if on_web(app):
        return f'<a class="btn" href="{app["web_url"]}">Open {app["name"]}</a>'
    subject = app["name"].replace(" ", "%20")
    return f'<a class="btn" href="mailto:{EMAIL}?subject=Early%20access%20-%20{subject}">Ask for early access</a>'


def availability(app):
    if on_play(app):
        return "On Google Play"
    if on_web(app):
        return "Works in any browser. An Android app is on its way." if app.get("android", True) else "Works in any browser"
    return "Coming to Google Play"


def row(app, show_status=True):
    status = f'<span class="status">{availability(app)}</span>' if show_status else ""
    return f'''<li><a class="row" href="/{app["slug"]}/">{thumb(app["slug"])}
<span class="about"><b>{app["name"]}</b><span>{app["tagline"]}</span>{status}</span></a></li>'''


def rows(apps, show_status=True):
    return f'<ul class="rows">{"".join(row(a, show_status) for a in apps)}</ul>'


# ---------------- Home ----------------

def home_page():
    ready = [a for a in APPS if on_web(a) or on_play(a)]
    coming = [a for a in APPS if a not in ready]
    later = f'''<section class="listing" aria-labelledby="coming"><h2 id="coming">Coming to Google Play</h2>
{rows(coming, False)}</section>''' if coming else ""
    return head("Tattva Digital Labs: simple apps that respect your privacy",
                "Tattva Digital Labs makes simple apps for documents, photos, money and small business. They do the work on your own phone or in your browser, so your files stay with you.") + f'''<main id="main">
<div class="wrap intro">
<h1>Simple tools. Serious about privacy.</h1>
<p>We make small, careful apps for the paperwork of everyday life in India: photos and PDFs for forms, loans and savings, daily accounts. They do the work on your own phone or in your browser, so your files stay with you.</p>
</div>
{case_picture([(a["slug"], a["name"]) for a in APPS])}
<div class="wrap">
<section class="listing" id="apps" aria-labelledby="ready"><h2 id="ready">Ready to use</h2>
{rows(ready, False)}</section>
{later}
<p class="next">The empty places in the case are for what we make next. <a href="mailto:{EMAIL}?subject=App%20idea">Tell us what you need</a>.</p>
<section class="plain"><h2>We don't want your data.</h2>
<div><p>Your photos, PDFs, accounts and passbooks are worked on where they already are: on your phone, or inside your browser. They are never uploaded to us. There are no ads and nothing to sign up for.</p>
<p>Our web tools count visits without cookies, and two of them ask for a contact only if you claim a free offer. The <a href="/privacy/">privacy page</a> says exactly what each app does.</p></div></section>
<section class="plain"><h2>Say hello</h2>
<div><p>Questions, problems, or an idea for something we should make: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></section>
</div>
</main>
''' + FOOT


# ---------------- /apps/ catalogue ----------------

def apps_page():
    body = "".join(f'''<section class="listing" id="{cat["id"]}" aria-label="{cat["name"]}"><h2>{cat["name"]}</h2>
{rows(apps)}</section>''' for cat, apps in by_category())
    return page("Apps · Tattva Digital Labs", "Every Tattva Digital Labs app, by category: documents, photos, money and business. Private, no ads.",
                "apps", "All apps", "Simple, private tools for everyday jobs. Your files stay on your own device.",
                body + f'<p class="next">Need something that isn\'t here? <a href="mailto:{EMAIL}?subject=App%20idea">Tell us</a>.</p>')


# ---------------- Product page ----------------

def product_page(app):
    p = app["page"]
    feats = ""
    for i, f in enumerate(p["features"]):
        ticks = "".join(f"<li>{t}</li>" for t in f["ticks"])
        shots = "".join(phone(s) for s in f["shots"])
        anchor = ' id="features"' if i == 0 else ""
        feats += f'''<section class="feature"{anchor}><div class="copy"><h2>{f["title"]}</h2><p>{f["body"]}</p><ul>{ticks}</ul></div>
<div class="phones">{shots}</div></section>
'''
    extra = ""
    if p.get("extra"):
        items = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in p["extra"])
        extra = f'<section class="plain"><h2>{p["extra_title"]}</h2><dl>{items}</dl></section>'
    steps = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in p["steps"])
    others = "".join(f'<li><a href="/{a["slug"]}/">{thumb(a["slug"], 56)}<span>{a["name"]}</span></a></li>' for a in APPS if a is not app)
    return head(p["title"], p["desc"], "apps", og=p.get("og", "/assets/img/og.jpg")) + f'''<main id="main">
<div class="hero">
<div class="hero-copy"><p class="name">{app["name"]}</p>
<h1>{p["h1"]} {p["h1_em"]}</h1>
<p class="lead">{p["lead"]}</p>
<div class="act">{main_action(app)}<span>{availability(app)}</span></div>
<ul class="facts">{"".join(f"<li>{a}</li>" for a in p["assure"])}</ul></div>
<div class="hero-art" aria-hidden="true">{art(app["slug"])}</div>
</div>
<div class="wrap">
{feats}<p class="sample">The screens show sample data.</p>
{extra}
<section class="plain"><h2>How it works</h2><ol class="steps">{steps}</ol></section>
<section class="plain"><h2>Common questions</h2>{faq_block(app["faq"])}</section>
<section class="plain"><h2>{p["trust_title"]}</h2><div><p>{p["trust_body"]}</p>
<p><a href="/privacy/#{app["slug"]}">Privacy details</a></p></div></section>
<section class="plain"><h2>Also from us</h2><ul class="others">{others}</ul></section>
</div>
</main>
''' + FOOT


# ---------------- Privacy ----------------

def kind(app):
    return "Android app" if app.get("android", True) and not on_web(app) else "Web tool"


def privacy_page():
    toc = '<a href="#principles">Our principles</a><a href="#website">This website</a>'
    toc += "".join(f'<a href="#{a["slug"]}">{a["name"]}</a>' for _, apps in by_category() for a in apps)
    toc += '<a href="#children">Children</a><a href="#changes">Changes</a><a href="#contact">Contact</a>'
    sections = "".join(product_head(a["slug"], a["name"], f'{kind(a)}. Updated {a["privacy_updated"]}') + "\n" +
                       read(os.path.join(content_dir, "privacy", f'{a["slug"]}.html')) + "\n"
                       for _, apps in by_category() for a in apps)
    body = f'''<div class="with-toc">
<nav class="toc" aria-label="On this page"><b>On this page</b>{toc}</nav>
<article class="prose">
{read(os.path.join(content_dir, "privacy", "_intro.html"))}
{sections}
{read(os.path.join(content_dir, "privacy", "_outro.html"))}
</article></div>'''
    return page("Privacy · Tattva Digital Labs", "How Tattva Digital Labs and each of its apps handle your information, in plain language.", "privacy",
                "Your data is yours. Full stop.",
                "How Tattva Digital Labs and each of our apps handle your information, in plain language.", body)


# ---------------- Support ----------------

def support_page():
    listed = [a for _, apps in by_category() for a in apps]
    chooser = "".join(f'<li><a href="#{a["slug"]}">{thumb(a["slug"], 56)}<span>{a["name"]}</span></a></li>' for a in listed)
    blocks = "".join(product_head(a["slug"], a["name"], a["support_tip"]) + faq_block(a["faq"]) for a in listed)
    body = f'''<ul class="others chooser">{chooser}</ul>
<div class="prose">{blocks}
<div class="product-head" id="general"><div><h2>General</h2><p>About Tattva Digital Labs</p></div></div>{faq_block(GENERAL_FAQ)}
<h2 id="contact">Still need help?</h2><p>Write to <a href="mailto:{EMAIL}?subject=Support%20request">{EMAIL}</a> and tell us which app you're using, your phone model and its Android version.</p></div>'''
    return page("Support · Tattva Digital Labs", "Help and answers for Tattva Digital Labs apps.", "support",
                "How can we help?", "Choose an app for quick answers, or write to us directly.", body)


# ---------------- For search engines and AI assistants ----------------

ORG_ID = f"{BASE}/#organization"


def plain(text):
    return html_lib.unescape(re.sub(r"<[^>]+>", "", text)).strip()


def faq_data(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in items]}


def app_data(app):
    """Only what the page itself says. No price or rating is claimed for an app nobody can get yet."""
    d = {"@type": "WebApplication" if on_web(app) else "MobileApplication", "name": app["name"],
         "description": plain(app["summary"]), "url": app["web_url"] if on_web(app) else f'{BASE}/{app["slug"]}/',
         "applicationCategory": CATEGORY[app["category"]],
         "operatingSystem": "Any (web browser)" if on_web(app) else "Android",
         "image": f'{BASE}{app["page"].get("og", "/assets/img/og.jpg")}', "publisher": {"@id": ORG_ID}}
    if on_web(app) and "Free on the web" in app["tags"]:
        d["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "INR"}
    return d


CATEGORY = {"business": "BusinessApplication", "photos": "MultimediaApplication", "documents": "UtilitiesApplication", "money": "FinanceApplication"}


def structured_data(path):
    org = {"@type": "Organization", "@id": ORG_ID, "name": "Tattva Digital Labs", "url": f"{BASE}/", "email": EMAIL,
           "logo": f"{BASE}/assets/brand/tattva-mark.svg", "areaServed": "IN",
           "address": {"@type": "PostalAddress", "addressLocality": "Hisar", "addressRegion": "Haryana", "addressCountry": "IN"}}
    graph = [org]
    slug = path.removesuffix("index.html").strip("/")
    app = next((a for a in APPS if a["slug"] == slug), None)
    if not slug:
        graph += [{"@type": "WebSite", "name": "Tattva Digital Labs", "url": f"{BASE}/", "publisher": {"@id": ORG_ID}},
                  {"@type": "ItemList", "itemListElement": [
                      {"@type": "ListItem", "position": i, "name": a["name"], "url": f'{BASE}/{a["slug"]}/'} for i, a in enumerate(APPS, 1)]}]
    if app:
        graph += [app_data(app), faq_data(app["faq"]), {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Apps", "item": f"{BASE}/apps/"},
            {"@type": "ListItem", "position": 2, "name": app["name"], "item": f"{BASE}/{slug}/"}]}]
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{data}</script>'


def llms_txt():
    def line(a):
        where = f'Use it at {a["web_url"]}' if on_web(a) else availability(a)
        return f'- [{a["name"]}]({BASE}/{a["slug"]}/): {plain(a["summary"])} {where}.'
    listed = "\n".join(line(a) for a in APPS)
    return f"""# Tattva Digital Labs

> A small software studio in Hisar, India. It makes simple, private tools for documents, photos, money and small business. The apps work on the user's own phone or in the browser, so files stay with the user. No ads.

## Products
{listed}

## More
- [Privacy]({BASE}/privacy/): what each app does with information
- [Support]({BASE}/support/): answers to common questions
- Contact: {EMAIL}
"""


# ---------------- Build ----------------

files = {
    "index.html": home_page(),
    "apps/index.html": apps_page(),
    "privacy/index.html": privacy_page(),
    "support/index.html": support_page(),
}
for a in APPS:
    files[f'{a["slug"]}/index.html'] = product_page(a)


def page_url(path):
    return f'{BASE}/{path.removesuffix("index.html")}'


for path, html in files.items():
    full = os.path.join(root, path)
    os.makedirs(os.path.dirname(full) or root, exist_ok=True)
    url = page_url(path)
    html = html.replace('<meta property="og:type"', f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">\n<meta property="og:type"', 1)
    html = html.replace("</head>", structured_data(path) + "\n</head>", 1)
    with open(full, "w") as f:
        f.write(html)

# For search engines: every page, at its one official address.
locs = "".join(f"<url><loc>{page_url(p)}</loc></url>\n" for p in files)
with open(os.path.join(root, "sitemap.xml"), "w") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{locs}</urlset>\n')
with open(os.path.join(root, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
with open(os.path.join(root, "llms.txt"), "w") as f:
    f.write(llms_txt())
print("built", list(files))
