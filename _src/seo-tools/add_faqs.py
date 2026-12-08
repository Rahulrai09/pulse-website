import re, json
def add_faqs(path, faqs, date='2026-12-08', updated='December 8, 2026'):
    """faqs: list of (q, plain, html). Adds visible FAQs before Sources and to FAQPage JSON."""
    s = open(path, encoding='utf-8').read()
    src = s.find('<p class="h2-like">Sources</p>'); assert src > 0
    ls = s.rfind('\n', 0, src) + 1
    s = s[:ls] + ''.join('  <h3>%s</h3>\n  <p>%s</p>\n' % (q, h) for q, _, h in faqs) + '\n' + s[ls:]
    m = re.search(r'("@type": "FAQPage",\s*"mainEntity": \[)(.*?)(\n\s*\]\s*\n?\s*\})', s, re.S)
    assert m, 'faq json'
    items = ''.join(',\n    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": %s\n      }\n    }' % (json.dumps(q), json.dumps(t)) for q, t, _ in faqs)
    s = s[:m.end(2)] + items + s[m.end(2):]
    s = re.sub(r'"dateModified": "[0-9-]+"', '"dateModified": "%s"' % date, s)
    s = re.sub(r'(&middot; Updated )[A-Z][a-z]+ \d+, 2026', lambda mm: mm.group(1) + updated, s, count=1)
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        json.loads(b)
    open(path, 'w', encoding='utf-8').write(s)
