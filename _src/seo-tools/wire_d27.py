import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-tracheostomy-procedure-indications-recovery.html', b='Tracheostomy', date='September 27, 2026', iso='2026-09-27', hub='critical-care.html',
         h1='Tracheostomy: Why It Is Done, the Procedure and Recovery', short='Tracheostomy: Procedure and Recovery',
         blurb='Why a tracheostomy is done, when it replaces a breathing tube, open vs bedside procedure, recovery, speaking, risks and removal.',
         hubd='Why, how, recovery, removal.', products=['critical-care/icu-ventilator.html']),
    dict(file='blog-lip-pigmentation-treatment.html', b='Lip Pigmentation Treatment', date='September 26, 2026', iso='2026-09-26', hub='aesthetics.html',
         h1='Lip Pigmentation Treatment: Causes, Laser Results and Aftercare', short='Lip Pigmentation Treatment',
         blurb='Why lips turn dark, which cause needs which treatment, what laser studies found on Indian skin, sessions, side effects and aftercare.',
         hubd='Causes, laser results, aftercare.', products=['aesthetics/pi-code.html']),
    dict(file='blog-what-is-dialysis-meaning-types-process.html', b='What Is Dialysis', date='September 25, 2026', iso='2026-09-25', hub='renal-care.html',
         h1='What Is Dialysis? Meaning, Types and Process Explained', short='What Is Dialysis?',
         blurb='Dialysis meaning in plain words, haemodialysis vs peritoneal dialysis, what happens in a session, life expectancy and free dialysis in India.',
         hubd='Meaning, types, process.', products=['renal-care/pdm-6000.html']),
]
REL = {
    'blog-when-is-dialysis-needed.html': ['blog-what-is-dialysis-meaning-types-process.html'],
    'blog-dialysis-cost-per-session-india.html': ['blog-what-is-dialysis-meaning-types-process.html'],
    'blog-pigmentation-laser-treatment-cost-india.html': ['blog-lip-pigmentation-treatment.html'],
    'blog-pico-laser-treatment.html': ['blog-lip-pigmentation-treatment.html'],
    'blog-tracheostomy-tube-parts-types-care.html': ['blog-tracheostomy-procedure-indications-recovery.html'],
    'blog-patient-on-ventilator.html': ['blog-tracheostomy-procedure-indications-recovery.html'],
}
LS = 'style="color:#E63946; font-weight:600;"'
def lk(f, t): return f'<a href="/{f}" {LS}>{t}</a>'
BODY = [
    ('blog-when-is-dialysis-needed.html', '  <h2 id="options">',
     f'  <p>New to dialysis? Start with {lk("blog-what-is-dialysis-meaning-types-process.html", "what is dialysis: meaning, types and process")}.</p>\n\n'),
    ('blog-dialysis-cost-per-session-india.html', '  <h2 id="by-type">',
     f'  <p>For how haemodialysis and peritoneal dialysis differ day to day, see {lk("blog-what-is-dialysis-meaning-types-process.html", "what is dialysis")}.</p>\n\n'),
    ('blog-pigmentation-laser-treatment-cost-india.html', '  <h2 id="pico-vs-q-switched-laser">',
     f'  <p>Dark lips need a cause check before any laser; see {lk("blog-lip-pigmentation-treatment.html", "lip pigmentation treatment")}.</p>\n\n'),
    ('blog-pico-laser-treatment.html', '  <h2 id="sessions">',
     f'  <p>For what laser studies found on dark lips, see {lk("blog-lip-pigmentation-treatment.html", "lip pigmentation treatment")}.</p>\n\n'),
    ('blog-tracheostomy-tube-parts-types-care.html', '  <h2 id="for-hospitals">',
     f'  <p>For why a tracheostomy is done, how it is placed and how removal works, see {lk("blog-tracheostomy-procedure-indications-recovery.html", "tracheostomy: procedure and recovery")}.</p>\n\n'),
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
            s = s[:m.start()] + m.group(1) + '2026-12-19' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
