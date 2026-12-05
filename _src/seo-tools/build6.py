"""Build new Pulse guides from the syringe-pump guide template (Dec 2026)."""
import re, json, html, urllib.parse, sys, os
from PIL import Image

ROOT = '/home/claude/site/'
TSLUG = 'blog-what-is-syringe-pump.html'
TPL = open(ROOT + TSLUG, encoding='utf-8').read()
SITE = 'https://www.pulseio.in/'
L = 'style="color:#E63946; font-weight:600;"'
S = 'target="_blank" rel="noopener noreferrer nofollow" style="color:#1B2F6E;"'
BB = 'image/Blogs%20Banners/'


def strip(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', strip(s).lower()).strip('-')


def table(head, rows):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div style="overflow-x:auto;"><table class="spec-table">\n    <thead><tr>{h}</tr></thead>\n    <tbody>{b}</tbody>\n  </table></div>'


def A(h, t):
    return f'<a href="{h}" {L}>{t}</a>'


def rel(file, banner_name, title):
    p = ROOT + 'image/Blogs Banners/' + banner_name + ' banner.webp'
    w, h = Image.open(p).size
    return (file, BB + urllib.parse.quote(banner_name + ' banner.webp'), w, h, title)


def build(g):
    url = SITE + g['file']
    share = SITE + BB + urllib.parse.quote(g['banner'] + ' share.webp')
    t = TPL
    head, rest = t.split('<article class="blog-article">', 1)
    _, tail = rest.split('</article>', 1)

    head = head.replace(SITE + TSLUG, url)
    for prop in ['og:title', 'twitter:title']:
        head = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m: m.group(1) + html.escape(g['title'], quote=True), head)
    for prop in ['og:description', 'twitter:description', 'description']:
        head = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m: m.group(1) + html.escape(g['desc'], quote=True), head)
    for prop in ['og:image', 'twitter:image']:
        head = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', lambda m: m.group(1) + share, head)
    head = re.sub(r'<title>[^<]*</title>', '<title>' + html.escape(g['title'], quote=False) + '</title>', head)

    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in g['faqs']]}
    body_text = strip(g['body'] + ' ' + ' '.join(q + ' ' + a for q, a in g['faqs']) + ' ' + g['snippet'])
    words = len(body_text.split())
    mins = max(4, round(words / 220))
    post = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": g['h1'], "image": share, "description": g['desc'],
            "author": {"@type": "Organization", "name": "Pulse", "url": SITE},
            "publisher": {"@type": "Organization", "name": "Pulse", "logo": {"@type": "ImageObject", "url": SITE + "favicon-192x192.png"}},
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
            "datePublished": g['date_iso'], "dateModified": g['date_iso'], "timeRequired": f"PT{mins}M", "wordCount": words}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Articles & Blogs", "item": SITE + "articles-blogs.html"},
        {"@type": "ListItem", "position": 3, "name": g['h1'], "item": url}]}
    blocks = re.findall(r'  <script type="application/ld\+json">.*?</script>', head, re.S)
    assert len(blocks) == 3, len(blocks)
    for old, new in zip(blocks, [post, faq_schema, crumbs]):
        head = head.replace(old, '  <script type="application/ld+json">\n' + json.dumps(new, indent=2, ensure_ascii=False) + '\n  </script>', 1)

    enc = urllib.parse.quote(g['h1'] + ' ' + url, safe='')
    eu = urllib.parse.quote(url, safe='')
    by = re.search(r'<div class="bx-byline">.*?</div></div>\n', rest, re.S).group(0)
    by = re.sub(r'Updated [A-Z][a-z]+ \d+, 2026 &middot; \d+ min read', f'Updated {g["date_txt"]} &middot; {mins} min read', by)
    by = re.sub(r'https://wa\.me/\?text=[^"]*', 'https://wa.me/?text=' + enc, by)
    by = by.replace(urllib.parse.quote(SITE + TSLUG, safe=''), eu).replace(SITE + TSLUG, url)
    assert 'syringe' not in by.lower(), 'byline leftover'

    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', g['body'])
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in h2s)
    kf_id = slugify(g['topic'] + ' key facts')
    fq_id = slugify(g['topic'] + ' faqs')
    toc += f'<li><a href="#{kf_id}">{g["topic"]}: Key Facts</a></li><li><a href="#{fq_id}">{g["topic"]}: FAQs</a></li>'
    mid = (f'<div class="bx-mid"><p><strong>{g["mid"]}</strong>Get a written quote, brochure or demo from the Pulse team.</p><div class="bx-btns">'
           f'<a class="q" href="/request-a-quote.html">Get a Quote &rarr;</a><a class="w" href="https://wa.me/919071101108?text='
           + urllib.parse.quote('Hi Pulse, I read your guide: ' + g['h1'], safe='') +
           '" target="_blank" rel="noopener noreferrer nofollow">WhatsApp</a></div></div>')
    assert g['body'].count('<!--MID-->') == 1
    body = g['body'].replace('<!--MID-->', mid)
    faqs_html = ''.join(f'\n  <h3>{q}</h3>\n  <p>{a}</p>' for q, a in g['faqs'])
    relh = ''.join(f'<li><a href="/{f}"><img src="/{img}" alt="{html.escape(t)}" loading="lazy" width="{w}" height="{h}"><span>{t}</span></a></li>' for f, img, w, h, t in g['related'])
    art = f'''<article class="blog-article">
      <div class="bx-crumbs" role="navigation" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/articles-blogs.html">Articles &amp; Blogs</a><span aria-hidden="true">›</span><a href="{g['cat_url']}">{g['cat']}</a></div>
      <div class="blog-meta">{g['date_txt']} <span class="dot">&bull;</span> Blog <span class="dot">&bull;</span> {g['cat']} <span class="dot">&bull;</span> {mins} Min Read</div>
      <h1 class="blog-title">{g['h1']}</h1>
      <p class="blog-deck">{g['deck']}</p>
      {by}
  <p class="snippet-answer">{g['snippet']}</p>
  <div class="bx-toc" role="navigation" aria-label="In this guide"><p class="bx-toc-t">In this guide</p><ol>{toc}</ol></div>

{body}

  <h2 id="{kf_id}">{g['topic']}: Key Facts</h2>
  <div class="key-facts">
    <ul>
{''.join(f"      <li>{k}</li>" + chr(10) for k in g['facts'])}    </ul>
  </div>

  <h2 id="{fq_id}">{g['topic']}: FAQs</h2>{faqs_html}

  <p class="h2-like">Sources</p>
  <ul>
{''.join(f"    <li>{s}</li>" + chr(10) for s in g['sources'])}  </ul>

  <div class="disclaimer-box">
    {g['disclaimer']} Last reviewed December 2026.
  </div>

  <p class="h2-like">Related Reading</p>
  <ul class="bx-rel">{relh}</ul>
</article>'''
    tail = re.sub(r'<p class="cta-title">.*?</p>\s*<p>.*?</p>', f'<p class="cta-title">{g["cta_t"]}</p>\n  <p>{g["cta_p"]}</p>', tail, count=1, flags=re.S)
    out = head + art + tail
    low = out.lower()
    assert 'syringe' not in low or g.get('allow_syringe'), 'template leftover'
    assert 'nicu' not in low, 'nicu'
    for fz in ['types-of-ventilators', 'top-medical-equipment-companies', 'dialysis-machine-price', 'ecg-machine-price', 'patient-monitor-price', '5para-vs-7para']:
        assert fz not in out, fz
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', out, re.S):
        json.loads(b)
    for href in re.findall(r'href="(/[^"#]*)"', art):
        p = href.lstrip('/')
        if p.endswith('/'):
            p = p.rstrip('/') + '.html'
        assert p == '' or os.path.exists(ROOT + p), 'missing link ' + href
    open(ROOT + g['file'], 'w', encoding='utf-8', newline='').write(out)
    return words


def flesch(g):
    t = re.sub(r'<table.*?</table>', ' ', g['body'], flags=re.S)
    t = strip(t + ' ' + g['snippet'] + ' ' + ' '.join(a for q, a in g['faqs']))
    w = re.findall(r"[A-Za-z]+", t)
    sen = max(1, len(re.findall(r'[.!?:](\s|$)', t)))
    syl = sum(max(1, len(re.findall(r'[aeiouy]+', x.lower())) - (1 if x.lower().endswith('e') and len(x) > 3 else 0)) for x in w)
    return round(206.835 - 1.015 * len(w) / sen - 84.6 * syl / len(w), 1)


if __name__ == '__main__':
    GUIDES = []
    for f in sys.argv[1:]:
        exec(open(f, encoding='utf-8').read())
    for g in GUIDES:
        words = build(g)
        print(g['file'], 'words', words, 'flesch', flesch(g), 'title', len(g['title']), 'desc', len(g['desc']), 'faqs', len(g['faqs']), 'links', len(re.findall('href="http', ' '.join(g['sources']))))
        assert len(g['title']) <= 60 and len(g['desc']) <= 155 and len(g['h1']) <= 70, g['file']
