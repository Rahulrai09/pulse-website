import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-laser-angioplasty.html', b='Laser Angioplasty', date='September 19, 2026', iso='2026-09-19', hub='cardiac-care.html',
         h1='Laser Angioplasty: How It Works, When It Is Used and Cost', short='Laser Angioplasty',
         blurb='What laser angioplasty (ELCA) is, when cardiologists use it, how it compares with balloon angioplasty, risks, recovery and cost in India.',
         hubd='ELCA uses, risks and cost in India.', products=['cardiac-care/glider-ptca-balloon.html']),
    dict(file='blog-laser-hair-removal-for-men.html', b='Laser Hair Removal for Men', date='September 8, 2026', iso='2026-09-08', hub='aesthetics.html',
         h1='Laser Hair Removal for Men: Chest, Back, Beard, Cost and Sessions', short='Laser Hair Removal for Men',
         blurb='Chest, back and beard laser for men in India: cost per session, sessions needed, razor bumps, the right laser for Indian skin.',
         hubd='Chest, back, beard; cost and sessions.', products=['aesthetics/wavelength-pro-x.html']),
    dict(file='blog-types-of-dialysis-catheter.html', b='Types of Dialysis Catheter', date='July 8, 2026', iso='2026-07-08', hub='renal-care.html',
         h1='Types of Dialysis Catheter: Temporary, Permanent, Sites and Sizes', short='Types of Dialysis Catheter',
         blurb='Temporary vs permanent (permcath) dialysis catheters: neck, chest and groin sites, sizes, how long each lasts and infection risk.',
         hubd='Temporary vs permcath, sites, sizes.', products=['renal-care/pd-cath.html']),
]
REL = {
    'blog-angioplasty-cost-india.html': ['blog-laser-angioplasty.html'],
    'blog-drug-coated-balloon-vs-stent.html': ['blog-laser-angioplasty.html'],
    'blog-hemodialysis-catheter-price-india.html': ['blog-types-of-dialysis-catheter.html'],
    'blog-av-fistula-vs-catheter-dialysis.html': ['blog-types-of-dialysis-catheter.html'],
    'blog-laser-hair-removal-cost-india.html': ['blog-laser-hair-removal-for-men.html'],
    'blog-laser-hair-removal-machine-indian-skin.html': ['blog-laser-hair-removal-for-men.html'],
}
BODY = [
    ('blog-angioplasty-cost-india.html', '  <h2 id="what-makes-up-the-bill">',
     '  <p>Hard or blocked-stent cases sometimes need a laser first, which adds to the bill; see <a href="/blog-laser-angioplasty.html" style="color:#E63946; font-weight:600;">laser angioplasty cost and uses</a>.</p>\n\n'),
    ('blog-drug-coated-balloon-vs-stent.html', '  <h2 id="paclitaxel-sirolimus">',
     '  <p>For blocked stents that a balloon cannot open, cardiologists may prepare the lesion with a laser first; see <a href="/blog-laser-angioplasty.html" style="color:#E63946; font-weight:600;">laser angioplasty</a>.</p>\n\n'),
    ('blog-hemodialysis-catheter-price-india.html', '  <h2 id="what-changes-the-price-of-a-hemodialysis-catheter">',
     '  <p>For sites, lengths and how long temporary and tunnelled catheters can stay, see <a href="/blog-types-of-dialysis-catheter.html" style="color:#E63946; font-weight:600;">types of dialysis catheter</a>.</p>\n\n'),
    ('blog-av-fistula-vs-catheter-dialysis.html', '  <h2 id="fistula-needles">',
     '  <p>Temporary or permcath? Neck or groin? See <a href="/blog-types-of-dialysis-catheter.html" style="color:#E63946; font-weight:600;">types of dialysis catheter</a>.</p>\n\n'),
    ('blog-laser-hair-removal-cost-india.html', '  <h2 id="is-laser-hair-removal-safe-for-indian-skin">',
     '  <p>Men treating the chest, back or beard line can see prices and session counts in <a href="/blog-laser-hair-removal-for-men.html" style="color:#E63946; font-weight:600;">laser hair removal for men</a>.</p>\n\n'),
    ('blog-laser-hair-removal-machine-indian-skin.html', '  <h2 id="how-many-sessions-will-patients-need">',
     '  <p>Men&rsquo;s coarse beard and back hair has its own considerations, including razor bumps; see <a href="/blog-laser-hair-removal-for-men.html" style="color:#E63946; font-weight:600;">laser hair removal for men</a>.</p>\n\n'),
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
            s = s[:m.start()] + m.group(1) + '2026-12-10' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
