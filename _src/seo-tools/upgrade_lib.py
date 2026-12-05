import re, json
L = 'style="color:#E63946; font-weight:600;"'

def a(href, txt):
    return '<a href="%s" %s>%s</a>' % (href, L, txt)

def cta(title, text, wa_text):
    from urllib.parse import quote
    return ('<div class="bx-mid"><p><strong>%s</strong>%s</p><div class="bx-btns"><a class="q" href="/request-a-quote.html">Get a Quote &rarr;</a>'
            '<a class="w" href="https://wa.me/919071101108?text=%s" target="_blank" rel="noopener noreferrer nofollow">WhatsApp</a></div></div>') % (title, text, quote(wa_text))

def upgrade(path, new_html, before_h2_id, toc, faqs, date='2026-11-28', updated='November 28, 2026'):
    """new_html: sections to insert before <h2 id=before_h2_id>; toc: list of (id, title);
    faqs: list of (q, plain_answer, html_answer)."""
    s = open(path).read()
    anchor = '<h2 id="%s">' % before_h2_id
    assert s.count(anchor) == 1, anchor
    s = s.replace(anchor, new_html + '\n\n  ' + anchor)
    ta = '<li><a href="#%s">' % before_h2_id
    assert ta in s, ta
    s = s.replace(ta, ''.join('<li><a href="#%s">%s</a></li>' % t for t in toc) + ta, 1)
    if faqs:
        src = s.find('<p class="h2-like">Sources</p>')
        ls = s.rfind('\n', 0, src) + 1
        s = s[:ls] + ''.join('  <h3>%s</h3>\n  <p>%s</p>\n' % (q, h) for q, _, h in faqs) + '\n' + s[ls:]
        m = re.search(r'("@type": "FAQPage",\s*"mainEntity": \[)(.*?)(\n\s*\]\s*\n?\s*\})', s, re.S)
        assert m, 'faq json'
        items = ''.join(',\n    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": %s\n      }\n    }' % (json.dumps(q), json.dumps(t)) for q, t, _ in faqs)
        s = s[:m.end(2)] + items + s[m.end(2):]
    s = re.sub(r'"dateModified": "[0-9-]+"', '"dateModified": "%s"' % date, s)
    s = re.sub(r'(&middot; Updated )[A-Z][a-z]+ \d+, 2026', lambda m: m.group(1) + updated, s, count=1)
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        json.loads(b)
    open(path, 'w').write(s)
    return [(q, t) for q, t, _ in faqs]
