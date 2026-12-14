import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-sinus-tachycardia-ecg-axis.html', b='Sinus Tachycardia ECG Axis', date='December 14, 2026', iso='2026-12-14', hub='critical-care.html',
         h1='Sinus Tachycardia on ECG, Heart Rate and ECG Axis Explained', short='Sinus Tachycardia, Rate and Axis',
         blurb='When a fast rate is sinus tachycardia, three ways to work out heart rate on an ECG, and how to read the axis with leads I and aVF.',
         hubd='300 rule, sinus tachycardia, axis.', products=['critical-care/3-channel-ecg-machine.html']),
    dict(file='blog-hypokalemia-ecg-u-wave.html', b='Hypokalemia ECG U Wave', date='December 14, 2026', iso='2026-12-14', hub='critical-care.html',
         h1='Hypokalemia on ECG: T Wave Changes, U Waves and Long QU', short='Hypokalemia ECG and U Wave',
         blurb='How low potassium flattens the T wave and brings out U waves, what a U wave is, and how hypokalemia differs from hyperkalemia.',
         hubd='Flat T, U waves, long QU.', products=['critical-care/12-channel-ecg-machine.html']),
    dict(file='blog-pulmonary-embolism-ecg.html', b='Pulmonary Embolism ECG', date='December 14, 2026', iso='2026-12-14', hub='critical-care.html',
         h1='Pulmonary Embolism on ECG: S1Q3T3, Right Heart Strain and More', short='Pulmonary Embolism ECG',
         blurb='The ECG signs of pulmonary embolism and how often each appears, what S1Q3T3 and right heart strain mean, and why a normal ECG does not rule PE out.',
         hubd='S1Q3T3, right heart strain, tachycardia.', products=['critical-care/7-para-patient-monitor.html']),
]
REL = {
    'blog-ecg-normal-values-pr-qrs-qt.html': ['blog-sinus-tachycardia-ecg-axis.html'],
    'blog-abnormal-ecg-report-meaning.html': ['blog-pulmonary-embolism-ecg.html'],
    'blog-ecg-patterns-vt-svt-lbbb.html': ['blog-hypokalemia-ecg-u-wave.html'],
    'blog-heart-attack-location-ecg-inferior-anterior.html': ['blog-pulmonary-embolism-ecg.html'],
    'blog-lvh-rvh-rbbb-ecg-criteria.html': ['blog-pulmonary-embolism-ecg.html'],
    'blog-patient-monitor-normal-values.html': ['blog-sinus-tachycardia-ecg-axis.html'],
    'blog-dialysis-diet-potassium-phosphorus-fluid.html': ['blog-hypokalemia-ecg-u-wave.html'],
}
LS = 'style="color:#E63946; font-weight:600;"'
def lk(f, t): return f'<a href="/{f}" {LS}>{t}</a>'
BODY = [
    ('blog-ecg-normal-values-pr-qrs-qt.html', '  <h2 id="normal-ecg-report">',
     f'  <p>To work out the heart rate yourself or check the axis, see {lk("blog-sinus-tachycardia-ecg-axis.html", "sinus tachycardia, heart rate and ECG axis")}.</p>\n\n'),
    ('blog-abnormal-ecg-report-meaning.html', '  <h2 id="next-tests">',
     f'  <p>Report mentions S1Q3T3 or right heart strain? See {lk("blog-pulmonary-embolism-ecg.html", "pulmonary embolism on ECG")}. Flat T waves with prominent U waves can point to low potassium; see {lk("blog-hypokalemia-ecg-u-wave.html", "hypokalemia and the U wave")}.</p>\n\n'),
    ('blog-ecg-patterns-vt-svt-lbbb.html', '  <h2 id="lbbb">',
     f'  <p>A regular fast rhythm with a clear P wave before every QRS is usually sinus tachycardia, not SVT; see {lk("blog-sinus-tachycardia-ecg-axis.html", "sinus tachycardia on ECG")}.</p>\n\n'),
    ('blog-ecg-patterns-vt-svt-lbbb.html', '  <h2 id="reading-tips">',
     f'  <p>Low potassium pulls the ECG the other way, with flat T waves and U waves; see {lk("blog-hypokalemia-ecg-u-wave.html", "hypokalemia on ECG")}.</p>\n\n'),
    ('blog-heart-attack-location-ecg-inferior-anterior.html', '  <h2 id="tips">',
     f'  <p>T wave inversion in both lead III and V1 can point to a lung clot rather than a heart attack; see {lk("blog-pulmonary-embolism-ecg.html", "pulmonary embolism on ECG")}.</p>\n\n'),
    ('blog-lvh-rvh-rbbb-ecg-criteria.html', '  <h2 id="rbbb-vs-lbbb">',
     f'  <p>A new RBBB with right axis deviation in a breathless patient can be a sign of sudden right heart strain; see {lk("blog-pulmonary-embolism-ecg.html", "pulmonary embolism on ECG")}.</p>\n\n'),
    ('blog-dialysis-diet-potassium-phosphorus-fluid.html', '  <h2 id="phosphorus">',
     f'  <p>Potassium that falls too low also changes the heart tracing; see {lk("blog-hypokalemia-ecg-u-wave.html", "hypokalemia on ECG")}.</p>\n\n'),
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
            s = s[:m.start()] + m.group(1) + '2026-12-14' + s[m.end():]
        else:
            print('no sitemap entry', loc)
    return s
rw('sitemap.xml', sm)
print(sorted(changed))
