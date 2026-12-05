import re, json, html

ONCLICK = "var i=this.closest('.faq-item');i.classList.toggle('open');this.setAttribute('aria-expanded',i.classList.contains('open'))"


def plain(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


def add_acc_faqs(path, faqs, before_last=True):
    """faqs: list of (question, answer_html). Inserts accordion items and FAQPage JSON-LD entries
    before the last existing FAQ (the pricing question), keeping both lists in the same order."""
    s = open(path, encoding='utf-8').read()
    items = list(re.finditer(r'<div class="faq-item">.*?</div>\s*</div>', s, re.S))
    assert items, path
    span = '<span>' in items[-1].group(0).split('faq-icon')[0][-200:]
    new = ''
    for q, a in faqs:
        qh = f'<span>{q}</span>' if span else q
        new += (f'<div class="faq-item">\n          <h3 class="faq-h"><button class="faq-q" aria-expanded="false" onclick="{ONCLICK}">\n'
                f'            {qh}\n            <span class="faq-icon">+</span>\n          </button></h3>\n'
                f'          <div class="faq-a"><p>{a}</p></div>\n        </div>\n        ')
    pos = items[-1].start() if before_last else items[-1].end()
    s = s[:pos] + new + s[pos:]
    # JSON-LD
    m = None
    for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        if '"FAQPage"' in mm.group(1):
            m = mm
    assert m, 'no FAQPage json in ' + path
    data = json.loads(m.group(1))
    ents = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs]
    me = data['mainEntity']
    data['mainEntity'] = (me[:-1] + ents + me[-1:]) if before_last else (me + ents)
    s = s[:m.start(1)] + '\n  ' + json.dumps(data, indent=2, ensure_ascii=False).replace('\n', '\n  ') + '\n  ' + s[m.end(1):]
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        json.loads(b)
    open(path, 'w', encoding='utf-8').write(s)
    return [(q, plain(a)) for q, a in faqs]
