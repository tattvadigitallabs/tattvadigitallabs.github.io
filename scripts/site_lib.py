"""Shared layout: head, footer, pictures and small helpers. Content lives in apps.py and content/."""
import json
import os

# The site's own address, also set in CNAME.
BASE = 'https://tattvalabs.in'
EMAIL = 'support.tattvadigitallabs@gmail.com'
# Bump when the CSS or pictures change so browsers don't keep stale copies.
ASSET_VERSION = '2026-12-24'
MARK = '<img src="/assets/brand/tattva-mark.svg" alt="" width="32" height="32">'
HERE = os.path.dirname(os.path.abspath(__file__))


def head(title, desc, current='', og='/assets/img/og.jpg', preload=''):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#EEEDE8"><meta name="color-scheme" content="light">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/halant-semibold-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="/assets/site.css?v={ASSET_VERSION}">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top wrap">
<a class="brand" href="/">{MARK}<span>Tattva Digital Labs</span></a>
<nav aria-label="Main">{nav("/apps/", "Apps", "apps")}{nav("/privacy/", "Privacy", "privacy")}{nav("/support/", "Support", "support")}</nav>
</header>
'''


FOOT = f'''<footer class="foot"><div class="wrap">
<nav aria-label="Footer"><a href="/apps/">Apps</a><a href="/privacy/">Privacy</a><a href="/support/">Support</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
<p>© 2027 Tattva Digital Labs</p>
</div></footer>
</body></html>
'''


def phone(src, alt=''):
    return f'<img class="phone" src="/assets/img/{src}.jpg" alt="{alt}" loading="lazy" width="450" height="1000">'


def art(slug):
    """The product's own picture, wide. Made by scripts/make_art.py."""
    p = f'/assets/art/{slug}'
    sizes = '(max-width:899px) 100vw, 56vw'
    v = f'?v={ASSET_VERSION}'
    return (f'<picture><source type="image/avif" srcset="{p}-700.avif{v} 700w, {p}-1200.avif{v} 1200w" sizes="{sizes}">'
            f'<img src="{p}-1200.webp{v}" alt="" width="1200" height="640" fetchpriority="high"></picture>')


def thumb(slug, size=112):
    v = f'?v={ASSET_VERSION}'
    return (f'<picture><source type="image/avif" srcset="/assets/art/{slug}-sq.avif{v}">'
            f'<img class="thumb" src="/assets/art/{slug}-sq.webp{v}" alt="" width="{size}" height="{size}" loading="lazy"></picture>')


def case_picture(names):
    """The workshop case. Each filled place is also a link; the list below it carries the same links for keyboard and screen readers."""
    with open(os.path.join(HERE, '..', 'content', 'case.json')) as f:
        spots = json.load(f)
    v = f'?v={ASSET_VERSION}'
    links = ''
    for slug, name in names:
        w, t = spots['wide'][slug], spots['tall'][slug]
        css = ';'.join(f'--{k}:{a}%;--t{k}:{b}%' for k, a, b in zip('xywh', w, t))
        links += f'<a href="/{slug}/" tabindex="-1" style="{css}"><span>{name}</span></a>'
    return f'''<div class="case" aria-hidden="true"><picture>
<source media="(max-width:699px)" type="image/avif" srcset="/assets/art/case-tall-720.avif{v} 720w, /assets/art/case-tall-1080.avif{v} 1080w" sizes="100vw" width="1080" height="1120">
<source media="(max-width:699px)" type="image/webp" srcset="/assets/art/case-tall-1080.webp{v}" width="1080" height="1120">
<source type="image/avif" srcset="/assets/art/case-wide-1400.avif{v} 1400w, /assets/art/case-wide-2400.avif{v} 2400w" sizes="100vw">
<img src="/assets/art/case-wide-1400.webp{v}" alt="" width="2400" height="1060" fetchpriority="high"></picture>
{links}</div>'''


def page(title, desc, current, h1, lede, body, og='/assets/img/og.jpg'):
    return head(title, desc, current=current, og=og) + f'''<main id="main" class="wrap">
<div class="page-head"><h1>{h1}</h1><p>{lede}</p></div>
{body}
</main>
''' + FOOT


def product_head(anchor, name, sub):
    return f'<div class="product-head" id="{anchor}">{thumb(anchor, 64)}<div><h2>{name}</h2><p>{sub}</p></div></div>'


def faq_block(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


def read(path):
    with open(path) as f:
        return f.read()
