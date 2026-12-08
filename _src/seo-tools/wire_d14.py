import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-carbon-peel-laser.html', b='Carbon Peel Laser', date='September 5, 2026', iso='2026-09-05', hub='aesthetics.html',
         h1='Carbon Peel Laser Treatment: Cost, Benefits and Results', short='Carbon Peel Laser',
         blurb='How a carbon laser peel works, cost per session in India, results for acne and open pores in Indian skin, sessions and aftercare.',
         hubd='Cost, acne and pore results, sessions.', products=['aesthetics/pi-code.html']),
    dict(file='blog-birthmark-laser-treatment.html', b='Birthmark Laser Treatment', date='August 22, 2026', iso='2026-08-22', hub='aesthetics.html',
         h1='Laser Treatment for Birthmarks: Which Ones, Results and Sessions', short='Birthmark Laser Treatment',
         blurb='Which birthmarks laser can treat: nevus of Ota, cafe-au-lait spots and port-wine stains, with results, sessions and when laser is not first.',
         hubd='Nevus of Ota, cafe-au-lait, port-wine.', products=['aesthetics/bbl-super-ipl-dpl.html']),
    dict(file='blog-types-of-av-fistula.html', b='Types of AV Fistula', date='August 10, 2026', iso='2026-08-10', hub='renal-care.html',
         h1='Types of AV Fistula: Radiocephalic, Brachiocephalic, Brachiobasilic', short='Types of AV Fistula',
         blurb='Radiocephalic, brachiocephalic and brachiobasilic fistulas compared, plus AV grafts and shunts, with success rates for each type.',
         hubd='Wrist, elbow, upper arm, graft.', products=['renal-care/pd-canova.html']),
]
REL = {
    'blog-what-is-av-fistula.html': ['blog-types-of-av-fistula.html'],
    'blog-av-fistula-surgery.html': ['blog-types-of-av-fistula.html'],
    'blog-pico-laser-treatment.html': ['blog-birthmark-laser-treatment.html', 'blog-carbon-peel-laser.html'],
    'blog-pigmentation-laser-treatment-cost-india.html': ['blog-birthmark-laser-treatment.html'],
    'blog-hydrafacial-cost-india.html': ['blog-carbon-peel-laser.html'],
    'blog-pico-laser-side-effects.html': ['blog-carbon-peel-laser.html'],
}
BODY = [
    ('blog-what-is-av-fistula.html', '  <h2 id="rule-of-6">',
     '  <p>For success rates by type, see <a href="/blog-types-of-av-fistula.html" style="color:#E63946; font-weight:600;">radiocephalic vs brachiocephalic vs brachiobasilic fistulas</a>.</p>\n\n'),
    ('blog-av-fistula-surgery.html', '  <h2 id="recovery">',
     '  <p>For how each type performs over time, see <a href="/blog-types-of-av-fistula.html" style="color:#E63946; font-weight:600;">types of AV fistula</a>.</p>\n\n'),
    ('blog-pico-laser-treatment.html', '  <h2 id="sessions">',
     '  <p>For nevus of Ota, cafe-au-lait spots and port-wine stains, see <a href="/blog-birthmark-laser-treatment.html" style="color:#E63946; font-weight:600;">laser treatment for birthmarks</a>. For oily skin and pores, see <a href="/blog-carbon-peel-laser.html" style="color:#E63946; font-weight:600;">carbon peel laser</a>.</p>\n\n'),
    ('blog-pigmentation-laser-treatment-cost-india.html', '  <h2 id="pico-vs-q-switched-laser">',
     '  <p>Treating a birthmark rather than pigmentation? See <a href="/blog-birthmark-laser-treatment.html" style="color:#E63946; font-weight:600;">birthmark laser treatment</a>.</p>\n\n'),
    ('blog-hydrafacial-cost-india.html', '  <h2 id="hydrafacial-vs-regular-facial">',
     '  <p>For oily, acne-prone skin, compare it with a <a href="/blog-carbon-peel-laser.html" style="color:#E63946; font-weight:600;">carbon peel laser</a>.</p>\n\n'),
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
for hub in ['aesthetics.html','renal-care.html']:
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
            s = s[:m.start()] + m.group(1) + '2026-12-08' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
