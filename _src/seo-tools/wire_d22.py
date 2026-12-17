import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-pacemaker-ecg-paced-rhythm.html', b='Pacemaker ECG', date='December 17, 2026', iso='2026-12-17', hub='critical-care.html',
         h1='Pacemaker ECG: Paced Rhythm, Pacing Spikes and Common Modes', short='Pacemaker ECG',
         blurb='How pacing spikes and paced rhythms look on an ECG, what AAI, VVI and DDD mean, magnet mode, and signs of pacemaker malfunction.',
         hubd='Pacing spikes, AAI, VVI, DDD.', products=['critical-care/6-channel-ecg-machine.html']),
    dict(file='blog-digoxin-effect-toxicity-ecg.html', b='Digoxin ECG', date='December 17, 2026', iso='2026-12-17', hub='critical-care.html',
         h1='Digoxin on ECG: Digoxin Effect vs Digoxin Toxicity', short='Digoxin Effect vs Toxicity',
         blurb='The reverse tick ST depression of digoxin effect, and the arrhythmias that point to digoxin toxicity, from bigeminy to bidirectional VT.',
         hubd='Reverse tick, bigeminy, bidirectional VT.', products=['critical-care/5-para-patient-monitor.html']),
    dict(file='blog-pericarditis-ecg-stages.html', b='Pericarditis ECG', date='December 17, 2026', iso='2026-12-17', hub='critical-care.html',
         h1='Pericarditis on ECG: Stages, PR Depression and STEMI Differences', short='Pericarditis on ECG',
         blurb='Widespread ST elevation, PR depression and the four stages of pericarditis, and how to tell it from a heart attack or early repolarisation.',
         hubd='Stages, PR depression, vs STEMI.', products=['critical-care/12-channel-ecg-machine.html']),
]
REL = {
    'blog-heart-block-ecg-first-second-third-degree.html': ['blog-pacemaker-ecg-paced-rhythm.html'],
    'blog-pvc-vpc-ecg-ectopic-beats.html': ['blog-digoxin-effect-toxicity-ecg.html'],
    'blog-st-depression-ecg-nstemi.html': ['blog-pericarditis-ecg-stages.html', 'blog-digoxin-effect-toxicity-ecg.html'],
    'blog-heart-attack-location-ecg-inferior-anterior.html': ['blog-pericarditis-ecg-stages.html'],
    'blog-ecg-patterns-vt-svt-lbbb.html': ['blog-pacemaker-ecg-paced-rhythm.html'],
}
LS = 'style="color:#E63946; font-weight:600;"'
def lk(f, t): return f'<a href="/{f}" {LS}>{t}</a>'
BODY = [
    ('blog-heart-block-ecg-first-second-third-degree.html', '  <h2 id="tell-apart">',
     f'  <p>For how a paced rhythm looks once a pacemaker is fitted, see {lk("blog-pacemaker-ecg-paced-rhythm.html", "pacemaker ECG")}.</p>\n\n'),
    ('blog-pvc-vpc-ecg-ectopic-beats.html', '  <h2 id="when-serious">',
     f'  <p>Frequent PVCs or bigeminy in someone taking digoxin can be a sign of toxicity; see {lk("blog-digoxin-effect-toxicity-ecg.html", "digoxin on ECG")}.</p>\n\n'),
    ('blog-st-depression-ecg-nstemi.html', '  <h2 id="danger">',
     f'  <p>Sagging ST depression in a patient on digoxin is usually digoxin effect; see {lk("blog-digoxin-effect-toxicity-ecg.html", "digoxin effect vs toxicity")}. Widespread ST elevation with PR depression suggests {lk("blog-pericarditis-ecg-stages.html", "pericarditis")}.</p>\n\n'),
    ('blog-heart-attack-location-ecg-inferior-anterior.html', '  <h2 id="lad-warnings">',
     f'  <p>ST elevation in many territories at once, with PR depression, can be pericarditis instead; see {lk("blog-pericarditis-ecg-stages.html", "pericarditis on ECG")}.</p>\n\n'),
    ('blog-ecg-patterns-vt-svt-lbbb.html', '  <h2 id="st-elevation">',
     f'  <p>A broad, LBBB-like QRS after a small spike is a paced beat; see {lk("blog-pacemaker-ecg-paced-rhythm.html", "pacemaker ECG")}.</p>\n\n'),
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
            s = s[:m.start()] + m.group(1) + '2026-12-17' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
