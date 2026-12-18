import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-bipap-machine-price-india.html', b='BiPAP Machine Price', date='December 18, 2026', iso='2026-12-18', hub='critical-care.html',
         h1='BiPAP Machine Price in India 2026: Types, Uses and Buying Guide', short='BiPAP Machine Price',
         blurb='BiPAP machine price in India by type and mode, BiPAP vs CPAP, who needs it, and what to check before you buy or rent.',
         hubd='S, ST, auto and AVAPS prices.', products=['critical-care/icu-ventilator.html']),
    dict(file='blog-hyperbaric-oxygen-therapy.html', b='Hyperbaric Oxygen Therapy', date='December 18, 2026', iso='2026-12-18', hub='critical-care.html',
         h1='Hyperbaric Oxygen Therapy (HBOT): Uses, Risks and Cost in India', short='Hyperbaric Oxygen Therapy',
         blurb='What HBOT is, the conditions it is approved for, unproven claims, side effects, sessions needed and cost per session in India.',
         hubd='Approved uses, risks, cost.', products=[]),
    dict(file='blog-suction-machine-uses-types-price.html', b='Suction Machine', date='December 18, 2026', iso='2026-12-18', hub='critical-care.html',
         h1='Suction Machine: Uses, Types, Safe Pressure and Price in India', short='Suction Machine: Uses and Price',
         blurb='What a medical suction machine does, manual vs portable vs wall suction, safe pressures for adults and children, and prices in India.',
         hubd='Types, safe pressure, price.', products=['hospital-setup/crash-cart.html']),
]
REL = {
    'blog-non-invasive-ventilation-niv.html': ['blog-bipap-machine-price-india.html'],
    'blog-icu-ventilator-price-india.html': ['blog-bipap-machine-price-india.html', 'blog-suction-machine-uses-types-price.html'],
    'blog-crash-cart-price-india.html': ['blog-suction-machine-uses-types-price.html'],
    'blog-patient-on-ventilator.html': ['blog-suction-machine-uses-types-price.html'],
    'blog-icu-setup-cost-india.html': ['blog-suction-machine-uses-types-price.html'],
    'blog-spo2-normal-range.html': ['blog-hyperbaric-oxygen-therapy.html'],
}
LS = 'style="color:#E63946; font-weight:600;"'
def lk(f, t): return f'<a href="/{f}" {LS}>{t}</a>'
BODY = [
    ('blog-non-invasive-ventilation-niv.html', '  <h2 id="niv-on-icu-ventilator">',
     f'  <p>Buying a machine for home use? See {lk("blog-bipap-machine-price-india.html", "BiPAP machine price in India")} for prices by mode.</p>\n\n'),
    ('blog-icu-ventilator-price-india.html', '  <h2 id="what-to-check-before-you-buy">',
     f'  <p>For a home or ward patient who only needs mask support, compare the {lk("blog-bipap-machine-price-india.html", "BiPAP machine price")}. Every ventilated bed also needs a {lk("blog-suction-machine-uses-types-price.html", "suction machine")}.</p>\n\n'),
    ('blog-crash-cart-price-india.html', '  <h2 id="pulse-models-at-a-glance">',
     f'  <p>A portable suction unit usually sits on or beside the crash cart; see {lk("blog-suction-machine-uses-types-price.html", "suction machine types and price")}.</p>\n\n'),
    ('blog-patient-on-ventilator.html', '  <h2 id="how-families-can-help">',
     f'  <p>Nurses clear secretions from the breathing tube with a suction machine; see {lk("blog-suction-machine-uses-types-price.html", "suction machine uses and safe pressure")}.</p>\n\n'),
    ('blog-icu-setup-cost-india.html', '  <h2 id="pulse-icu-equipment">',
     f'  <p>Each ICU bed also needs wall or portable suction; see {lk("blog-suction-machine-uses-types-price.html", "suction machine types and price")}.</p>\n\n'),
    ('blog-spo2-normal-range.html', '  <h2 id="spo2-vs-sao2">',
     f'  <p>For a treatment that delivers oxygen under pressure, see {lk("blog-hyperbaric-oxygen-therapy.html", "hyperbaric oxygen therapy")}.</p>\n\n'),
]
BY = {g['file']: g for g in G}
changed = set()


def rw(p, fn):
    s = open(R + p, encoding='utf-8').read()
    t = fn(s)
    assert t != s, p
    open(R + p, 'w', encoding='utf-8', newline='').write(t)
    changed.add(p)


def one(s, old, new):
    assert s.count(old) == 1, (old[:80], s.count(old))
    return s.replace(old, new)


def img(g):
    return BB + urllib.parse.quote(g['b'] + ' banner.webp')


for g in G:
    s = open(R + g['file'], encoding='utf-8').read()
    g['mins'] = re.search(r'(\d+) Min Read', s).group(1)

# 1 blogs list (date order inside Blogs section)
from datetime import datetime
def card(g): return f'''        <a href="{g['file']}" class="article-card" style="text-decoration:none;">
          <div class="article-img">
            <img src="{img(g)}" alt="{g['h1']}" loading="lazy" style="width:100%;height:100%;object-fit:cover;object-position:left center;" width="640" height="475">
            <span class="article-badge" style="background:#1B2F6E;">BLOG</span>
          </div>
          <div class="article-content">
            <div class="article-meta">{g['date']} <span class="dot"></span> {g['mins']} MIN READ</div>
            <h3>{g['h1']}</h3>
            <p>{g['blurb']}</p>
            <span class="read-more">Read Full Blog &rarr;</span>
          </div>
        </a>
'''
def ins(s):
    for g in G:
        start=s.index('id="blogs-section"'); nd=datetime.strptime(g['date'],'%B %d, %Y')
        for m in re.finditer(r'        <a href="([^"]+)" class="article-card".*?<div class="article-meta">([A-Z][a-z]+ \d+, \d{4})',s[start:],re.S):
            if datetime.strptime(m.group(2),'%B %d, %Y')<nd:
                p=start+m.start(); s=s[:p]+card(g)+s[p:]; break
        else: raise SystemExit('no slot')
    return s
rw('articles-blogs.html', ins)


# 2 hub cards (after the last bg-card in each hub)
SVG = '<span class="bg-ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h5"/></svg></span>'
for hub in sorted({g['hub'] for g in G}):
    def add(s, hub=hub):
        i = s.rfind('<li><a class="bg-card"')
        j = s.index('</li>', i) + 5
        li = ''.join(f'\n      <li><a class="bg-card" href="/{g["file"]}">{SVG}<span class="bg-tag">Guide</span><span class="bg-t">{g["short"]}</span><span class="bg-d">{g["hubd"]}</span><span class="bg-more">Read guide <span aria-hidden="true">&rarr;</span></span></a></li>'
                     for g in reversed(G) if g['hub'] == hub)
        return s[:j] + li + s[j:]
    rw(hub, add)

# 3 llms.txt
sy = '- [Top 30 Medical Device Companies in the World (2026 List)](https://www.pulseio.in/blog-top-medical-device-companies-world.html)\n'
rw('llms.txt', lambda s: one(s, sy, sy + ''.join(f'- [{g["h1"]}](https://www.pulseio.in/{g["file"]})\n' for g in reversed(G))))

# 4 product page guide cards
for g in G:
    for p in g['products']:
        def add_card(s, g=g):
            assert g['file'] not in s
            i = s.index('<div class="prx-guides">')
            j = s.index('</div>', i)
            card = f'<a class="prx-g" href="/{g["file"]}"><span class="prx-thumb"><img src="/{img(g)}" alt="{g["h1"]}" loading="lazy" width="640" height="475"></span><span class="prx-gt"><b>{g["h1"]}</b><small>Read guide &rarr;</small></span></a>\n      '
            return s[:j] + card + s[j:]
        rw(p, add_card)

# 5 related reading + body links
for p, news in REL.items():
    def add_rel(s, news=news):
        li = ''
        for f in news:
            assert f not in s.split('<ul class="bx-rel">')[1], (p, f)
            g = BY[f]
            li += f'<li><a href="/{f}"><img src="/{img(g)}" alt="{g["short"]}" loading="lazy" width="640" height="475"><span>{g["short"]}</span></a></li>'
        return one(s, '<ul class="bx-rel">', '<ul class="bx-rel">' + li)
    rw(p, add_rel)
for p, old, add in BODY:
    def addb(s, old=old, add=add):
        return one(s, old, add + old)
    rw(p, addb)

# 6 sitemap
def sm(s):
    new = ''.join(f'''  <url>
    <loc>https://www.pulseio.in/{g['file']}</loc>
    <lastmod>{g['iso']}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
''' for g in reversed(G))
    s = one(s, '</urlset>', new + '</urlset>')
    for p in changed:
        loc = 'https://www.pulseio.in/' + (p[:-5] + '/' if '/' in p else p)
        m = re.search(r'(<loc>' + re.escape(loc) + r'</loc>\s*<lastmod>)[^<]*', s)
        if m:
            s = s[:m.start()] + m.group(1) + '2026-12-18' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
