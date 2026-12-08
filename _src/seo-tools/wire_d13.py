import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-av-fistula-surgery.html', b='AV Fistula Surgery', date='August 3, 2026', iso='2026-08-03', hub='renal-care.html',
         h1='AV Fistula Surgery: Procedure, Steps and Recovery', short='AV Fistula Surgery',
         blurb='How AV fistula surgery is done: vein mapping, the anaesthetic choice, the steps, recovery week by week and the risks.',
         hubd='Tests, anaesthetic, steps, recovery.', products=['renal-care/pd-canova.html']),
    dict(file='blog-laser-skin-whitening.html', b='Laser Skin Whitening', date='July 28, 2026', iso='2026-07-28', hub='aesthetics.html',
         h1='Skin Whitening Laser Treatment: What It Can and Cannot Do', short='Laser Skin Whitening',
         blurb='What pigment lasers and laser toning can treat, why they cannot change natural skin colour, the risks on Indian skin and steroid creams.',
         hubd='What lasers treat, toning, risks.', products=['aesthetics/pi-code.html']),
    dict(file='blog-laser-hair-removal-face.html', b='Laser Hair Removal Face', date='July 15, 2026', iso='2026-07-15', hub='aesthetics.html',
         h1='Laser Hair Removal on the Face: Cost, Sessions and PCOS', short='Laser Hair Removal on the Face',
         blurb='Face laser hair removal cost per session in India, how many sessions, why PCOS changes the plan and the risk of more hair.',
         hubd='Cost, sessions, PCOS, best laser.', products=['aesthetics/wavelength-pro-x.html']),
]
REL = {
    'blog-what-is-av-fistula.html': ['blog-av-fistula-surgery.html'],
    'blog-av-fistula-complications.html': ['blog-av-fistula-surgery.html'],
    'blog-pico-laser-treatment.html': ['blog-laser-skin-whitening.html'],
    'blog-pigmentation-laser-treatment-cost-india.html': ['blog-laser-skin-whitening.html'],
    'blog-laser-hair-removal-cost-india.html': ['blog-laser-hair-removal-face.html'],
    'blog-laser-hair-removal-side-effects.html': ['blog-laser-hair-removal-face.html'],
}
BODY = [
    ('blog-what-is-av-fistula.html', '  <h2 id="precautions-after-surgery">',
     '  <p>For the tests, anaesthetic choice and steps of the operation, see <a href="/blog-av-fistula-surgery.html" style="color:#E63946; font-weight:600;">AV fistula surgery</a>.</p>\n\n'),
    ('blog-pico-laser-treatment.html', '  <h2 id="india">',
     '  <p>Hoping for fairer skin? Read <a href="/blog-laser-skin-whitening.html" style="color:#E63946; font-weight:600;">what skin whitening lasers can and cannot do</a>.</p>\n\n'),
    ('blog-laser-hair-removal-cost-india.html', '  <h2 id="is-laser-hair-removal-safe-for-indian-skin">',
     '  <p>Treating only the upper lip or chin? See <a href="/blog-laser-hair-removal-face.html" style="color:#E63946; font-weight:600;">laser hair removal on the face</a>, including PCOS.</p>\n\n'),
    ('blog-laser-hair-removal-side-effects.html', '  <h2 id="indian-skin">',
     '  <p>For facial hair linked to PCOS, see <a href="/blog-laser-hair-removal-face.html" style="color:#E63946; font-weight:600;">face laser hair removal and PCOS</a>.</p>\n\n'),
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
