import re, urllib.parse
R = '/home/claude/site/'
L = 'style="color:#E63946; font-weight:600;"'
BB = 'image/Blogs%20Banners/'
G = [
    dict(file='blog-long-qt-torsades-de-pointes-ecg.html', b='Long QT Torsades ECG', date='December 11, 2026', iso='2026-12-11', hub='critical-care.html',
         h1='Long QT and Torsades de Pointes on ECG', short='Long QT and Torsades',
         blurb='When the QTc is too long, what causes it, how torsades de pointes twists around the baseline, and how to measure and correct the QT.',
         hubd='QTc limits, causes, torsades.', products=['critical-care/12-channel-ecg-machine.html']),
    dict(file='blog-hyperkalemia-ecg-changes.html', b='Hyperkalemia ECG', date='December 11, 2026', iso='2026-12-11', hub='critical-care.html',
         h1='Hyperkalemia ECG Changes: From Peaked T Waves to Sine Wave', short='Hyperkalemia ECG Changes',
         blurb='How high potassium changes the ECG step by step, from peaked T waves to a wide QRS and sine wave, and who is most at risk.',
         hubd='Peaked T, wide QRS, sine wave.', products=['critical-care/5-para-patient-monitor.html']),
    dict(file='blog-dextrocardia-ecg.html', b='Dextrocardia ECG', date='December 11, 2026', iso='2026-12-11', hub='critical-care.html',
         h1='Dextrocardia on ECG: Signs and How to Tell It from Lead Reversal', short='Dextrocardia on ECG',
         blurb='Right axis, a negative lead I, upright aVR and no R wave progression, and how to tell dextrocardia from swapped arm electrodes.',
         hubd='Negative lead I, vs lead reversal.', products=['critical-care/12-channel-ecg-machine.html']),
    dict(file='blog-junctional-rhythm-ecg.html', b='Junctional Rhythm ECG', date='December 12, 2026', iso='2026-12-12', hub='critical-care.html',
         h1='Junctional Rhythm on ECG: Escape and Accelerated Junctional Rhythms', short='Junctional Rhythm on ECG',
         blurb='Narrow QRS with hidden or inverted P waves, the rate bands from junctional bradycardia to tachycardia, and what causes them.',
         hubd='Escape, accelerated, causes.', products=['critical-care/3-channel-ecg-machine.html']),
    dict(file='blog-hypercalcemia-hypothermia-osborn-wave-ecg.html', b='Osborn Wave ECG', date='December 12, 2026', iso='2026-12-12', hub='critical-care.html',
         h1='Osborn Wave on ECG: Hypothermia and Hypercalcemia Changes', short='Osborn Wave: Hypothermia and Calcium',
         blurb='The Osborn (J) wave, slow rhythms and shivering artefact of hypothermia, and the short QT of high calcium.',
         hubd='J wave, hypothermia, short QT.', products=['critical-care/7-para-patient-monitor.html']),
    dict(file='blog-epsilon-wave-arvc-ecg.html', b='Epsilon Wave ARVC ECG', date='December 12, 2026', iso='2026-12-12', hub='critical-care.html',
         h1='Epsilon Wave on ECG: Signs of ARVC Explained', short='Epsilon Wave and ARVC',
         blurb='The small epsilon wave at the end of the QRS, the other ECG signs of ARVC, and why it matters for sudden death in young people.',
         hubd='Epsilon wave, T inversion V1-V3.', products=['critical-care/12-channel-ecg-machine.html']),
]
REL = {
    'blog-hypokalemia-ecg-u-wave.html': ['blog-hyperkalemia-ecg-changes.html', 'blog-long-qt-torsades-de-pointes-ecg.html'],
    'blog-ecg-patterns-vt-svt-lbbb.html': ['blog-hyperkalemia-ecg-changes.html', 'blog-epsilon-wave-arvc-ecg.html'],
    'blog-12-lead-ecg-electrode-placement.html': ['blog-dextrocardia-ecg.html'],
    'blog-ecg-normal-values-pr-qrs-qt.html': ['blog-long-qt-torsades-de-pointes-ecg.html'],
    'blog-sinus-bradycardia-sinus-arrhythmia-ecg.html': ['blog-junctional-rhythm-ecg.html', 'blog-hypercalcemia-hypothermia-osborn-wave-ecg.html'],
    'blog-t-wave-ecg-inverted-tall-abnormal.html': ['blog-hyperkalemia-ecg-changes.html', 'blog-epsilon-wave-arvc-ecg.html'],
}
LS = 'style="color:#E63946; font-weight:600;"'
def lk(f, t): return f'<a href="/{f}" {LS}>{t}</a>'
BODY = [
    ('blog-hypokalemia-ecg-u-wave.html', '  <h2 id="tips">',
     f'  <p>For the full step-by-step changes of high potassium, see {lk("blog-hyperkalemia-ecg-changes.html", "hyperkalemia ECG changes")}. For QT limits and torsades risk, see {lk("blog-long-qt-torsades-de-pointes-ecg.html", "long QT and torsades de pointes")}.</p>\n\n'),
    ('blog-ecg-patterns-vt-svt-lbbb.html', '  <h2 id="reading-tips">',
     f'  <p>For more on how potassium level relates to each change, see {lk("blog-hyperkalemia-ecg-changes.html", "hyperkalemia ECG changes")}. VT with an LBBB shape in a young person can point to {lk("blog-epsilon-wave-arvc-ecg.html", "ARVC and the epsilon wave")}.</p>\n\n'),
    ('blog-12-lead-ecg-electrode-placement.html', '  <h2 id="choosing-a-machine">',
     f'  <p>A fully negative lead I with an upright aVR usually means swapped arm electrodes; if the chest leads also lose their R waves, think of {lk("blog-dextrocardia-ecg.html", "dextrocardia")}.</p>\n\n'),
    ('blog-ecg-normal-values-pr-qrs-qt.html', '  <h2 id="normal-ecg-report">',
     f'  <p>For what a long QTc means and how it links to torsades de pointes, see {lk("blog-long-qt-torsades-de-pointes-ecg.html", "long QT and torsades")}.</p>\n\n'),
    ('blog-sinus-bradycardia-sinus-arrhythmia-ecg.html', '  <h2 id="tips">',
     f'  <p>When the sinus node slows too much, the AV junction can take over; see {lk("blog-junctional-rhythm-ecg.html", "junctional rhythm")}. Slow rhythms in a cold patient are covered in {lk("blog-hypercalcemia-hypothermia-osborn-wave-ecg.html", "hypothermia and the Osborn wave")}.</p>\n\n'),
    ('blog-t-wave-ecg-inverted-tall-abnormal.html', '  <h2 id="tips">',
     f'  <p>For how peaked T waves progress as potassium rises, see {lk("blog-hyperkalemia-ecg-changes.html", "hyperkalemia ECG changes")}. T wave inversion in V1 to V3 in an adult can be a sign of {lk("blog-epsilon-wave-arvc-ecg.html", "ARVC")}.</p>\n\n'),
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
