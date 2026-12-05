import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-laser-hair-removal-side-effects.html', b='Laser Hair Removal Side Effects', date='August 7, 2026', iso='2026-08-07', hub='aesthetics.html',
         h1='Laser Hair Removal Side Effects: What Is Normal and What Is Not', short='Laser Hair Removal Side Effects',
         blurb='Common and rare side effects of laser hair removal, face, underarm and bikini areas, Indian skin, and the truth about cancer and pregnancy.',
         hubd='Common vs rare, Indian skin, face and bikini.', products=['aesthetics/wavelength-pro-x.html']),
    dict(file='blog-hydrafacial-benefits.html', b='Hydrafacial Benefits', date='August 21, 2026', iso='2026-08-21', hub='aesthetics.html',
         h1='Hydrafacial Benefits: What It Does for Your Skin', short='Hydrafacial Benefits',
         blurb='What a hydrafacial does for pores, glow, acne and dry skin, what the studies show, side effects, results and cost in India.',
         hubd='Benefits, studies, side effects and results.', products=['aesthetics/hydrafrac.html']),
    dict(file='blog-wheelchair-parts-names.html', b='Wheelchair Parts', date='September 14, 2026', iso='2026-09-14', hub='hospital-setup.html',
         h1='Wheelchair Parts: Names and What Each Part Does', short='Wheelchair Parts and Names',
         blurb='Every part of a manual and electric wheelchair and what it does, the spare parts that wear out first, and folding vs rigid frames.',
         hubd='Manual and electric parts, spare parts.', products=['hospital-setup/wheelchair.html']),
]
REL = {
    'blog-laser-hair-removal-machine-indian-skin.html': ['blog-laser-hair-removal-side-effects.html'],
    'blog-laser-hair-removal-cost-india.html': ['blog-laser-hair-removal-side-effects.html'],
    'blog-laser-hair-removal-machine-price-india.html': ['blog-laser-hair-removal-side-effects.html'],
    'blog-hydrafacial-cost-india.html': ['blog-hydrafacial-benefits.html'],
    'blog-hydrafacial-machine-price-india.html': ['blog-hydrafacial-benefits.html'],
    'blog-wheelchair-size-guide-measure.html': ['blog-wheelchair-parts-names.html'],
    'blog-electric-wheelchair-price-india.html': ['blog-wheelchair-parts-names.html'],
    'blog-bed-to-wheelchair-transfer.html': ['blog-wheelchair-parts-names.html'],
}
BODY = []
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
for hub in ['aesthetics.html','hospital-setup.html']:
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
        return one(s, old, old + add)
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
            s = s[:m.start()] + m.group(1) + '2026-12-04' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
