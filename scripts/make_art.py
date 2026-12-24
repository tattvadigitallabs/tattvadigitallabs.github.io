"""
Makes the web-sized pictures in assets/art from the full-size renders in tdlabs/brand (kept outside this repo).

    ~/.local/share/tattva-art/pv/bin/python scripts/make_art.py ~/Desktop/tdlabs/brand
"""
import json, os, sys
from PIL import Image, ImageOps

brand = os.path.expanduser(sys.argv[1])
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'assets', 'art')
os.makedirs(out, exist_ok=True)
site = 'website/theme-art/art/'
# slug: (render, centre of the wide crop, square crop as left, top, size in fractions of the width)
ART = {
    'dpdp-kit': (site + 'desk_strip.png', (.5, .5), (.13, .0, .533)),
    'fitkb': (site + 'fit.png', (.5, .5), (.10, .0, .533)),
    'biodata-maker': ('biodata/theme-art/marigold.png', (.35, .5), (.13, .0, .41)),
    'epf-tracker': ('epf/theme-art/banyan.png', (.5, .5), (.225, .0, .55)),
    'kharcha-book': ('kharcha-book/theme-art/bahi_tied.png', (.5, .5), (.20, .03, .66)),
    'pdf-tools': ('pdf-tools/theme-art/desk.png', (.5, .5), (.24, .0, .5)),
    'image-compressor': ('image-compressor/theme-art/loupe.png', (.5, .5), (.30, .0, .5)),
    'finance-calculator': ('finance-calculator/theme-art/scale.png', (.5, .5), (.15, .0, .7)),
}


def save(im, name, q=62, webp=True):
    im.save(os.path.join(out, name + '.avif'), quality=q, speed=3)
    if webp:
        im.save(os.path.join(out, name + '.webp'), quality=80, method=6)


for slug, (src, centre, (l, t, s)) in ART.items():
    p = os.path.join(brand, src)
    if not os.path.exists(p):
        print('missing', p); continue
    im = Image.open(p)
    im = im.convert('RGB')
    wide = ImageOps.fit(im, (1200, 960) if im.height >= 800 else (1200, im.height), Image.LANCZOS, centering=centre)
    save(wide, slug + '-1200')
    save(wide.resize((700, round(700 * wide.height / wide.width)), Image.LANCZOS), slug + '-700', webp=False)
    w = im.width
    n = min(s * w, im.height - t * w)
    save(im.crop((round(l * w), round(t * w), round(l * w + n), round(t * w + n))).resize((224, 224), Image.LANCZOS), slug + '-sq', 66)

wide, tall = (Image.open(os.path.join(brand, site, f'case_{k}.png')).convert('RGB') for k in ('wide', 'tall'))
save(wide, 'case-wide-2400', 58, webp=False)
save(wide.resize((1400, round(1400 * wide.height / wide.width)), Image.LANCZOS), 'case-wide-1400')
save(tall, 'case-tall-1080', 58)
save(tall.resize((720, round(720 * tall.height / tall.width)), Image.LANCZOS), 'case-tall-720', webp=False)

# where each thing sits in the case, printed by case.py
NAMES = {'dpdp': 'dpdp-kit', 'fitkb': 'fitkb', 'biodata': 'biodata-maker', 'epf': 'epf-tracker', 'kharcha': 'kharcha-book', 'pdf': 'pdf-tools', 'image': 'image-compressor', 'finance': 'finance-calculator'}
spots = {}
for k in ('wide', 'tall'):
    spots[k] = {}
    for line in open(os.path.join(brand, site, k + '.txt')):
        if line.startswith('PT'):
            _, n, *v = line.split()
            spots[k][NAMES[n]] = [float(x) for x in v]
json.dump(spots, open(os.path.join(here, '..', 'content', 'case.json'), 'w'), indent=1)
