"""Build /sitemap.html (HTML sitemap) from sitemap.xml. Run from anywhere: python3 build.py
Design follows pulsemotion.in/pages/sitemap: light page, kicker + H1, white rounded cards
with an orange-underlined heading, divided link lists, and a help CTA at the end."""
import re, html, os
R = '/home/claude/site/'
os.chdir(R)
locs = re.findall(r'<loc>https://www\.pulseio\.in/([^<]*)</loc>', open('sitemap.xml').read())
locs = [u for u in locs if u != 'sitemap.html']
HUBS = [('critical-care', 'Critical Care'), ('renal-care', 'Renal Care'), ('cardiac-care', 'Cardiac Care'),
        ('aesthetics', 'Aesthetics'), ('ivd-diagnostics', 'IVD Diagnostics'), ('hospital-setup', 'Hospital Setup'),
        ('surgical', 'Surgical'), ('rehabilitation', 'Rehabilitation')]
HUBRE = '|'.join(k for k, _ in HUBS)

def fpath(u):
    if u == '':
        return 'index.html'
    if u.endswith('/'):
        return u[:-1] + '.html' if os.path.exists(u[:-1] + '.html') else u + 'index.html'
    return u

def title(f):
    try:
        s = open(f, encoding='utf-8').read()
    except Exception:
        return None, ''
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    t = html.unescape(t.group(1)).strip() if t else f
    t = re.split(r'\s+[|–-]\s+Pulse\b', t)[0].strip()
    return t, s

main = []; prod = {k: [] for k, _ in HUBS}; guides = {k: [] for k, _ in HUBS}; gen = []
for u in locs:
    f = fpath(u)
    t, s = title(f)
    if t is None:
        continue
    url = '/' + u
    if u == '':
        t = 'Home'
    if u.startswith('blog-'):
        body = s.split('<div id="global-footer"')[0]
        m = re.search(r'href="/(' + HUBRE + r')\.html"', body)
        (guides[m.group(1)] if m else gen).append((t, url))
    elif '/' in u.strip('/'):
        k = u.split('/')[0]
        (prod[k] if k in prod else main).append((t, url))
    else:
        main.append((t, url))

def card(name, items, href=None):
    items = sorted(set(items), key=lambda x: (x[0] != 'Home', x[0].lower()))
    h = f'<a href="{href}">{html.escape(name)}</a>' if href else html.escape(name)
    lis = ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t, u in items)
    return (len(items), f'<section class="sm-card"><h2>{h}</h2><ul>{lis}</ul></section>')

cards = [card('Main pages', main)]
for k, n in HUBS:
    if prod[k]:
        cards.append(card(n + ' products', prod[k], '/' + k + '.html'))
for k, n in HUBS:
    if guides[k]:
        cards.append(card(n + ' guides', guides[k]))
if gen:
    cards.append(card('Company news and general guides', gen))
# balance 3 columns: each card goes to the column with the fewest lines so far (heading counts as 3 lines)
cols = [[], [], []]; load = [0, 0, 0]
for n, html_card in cards:
    i = load.index(min(load)); cols[i].append(html_card); load[i] += n + 3
total = len(main) + sum(map(len, prod.values())) + sum(map(len, guides.values())) + len(gen)

CSS = '''<style>
.sm-page{background:#f6f8fc;padding:128px 5% 72px}
.sm-in{max-width:1200px;margin:0 auto}
.sm-k{font-size:13px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#F07C2A}
.sm-in h1{font-size:clamp(30px,4vw,44px);font-weight:800;color:#0a1e40;margin:8px 0 10px;line-height:1.1}
.sm-lead{font-size:17px;color:#4a5568;max-width:680px;margin:0 0 36px}
.sm-lead a{color:#1B2F6E}
.sm-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;align-items:start}
.sm-card{background:#fff;border:1px solid #e4e9f2;border-radius:16px;padding:26px 26px 18px;margin:0 0 22px;box-shadow:0 8px 24px rgba(10,30,64,.05)}
.sm-card h2{display:inline-block;font-size:18px;font-weight:700;color:#0a1e40;margin:0 0 12px;padding-bottom:10px;border-bottom:2px solid #F07C2A}
.sm-card h2 a{color:inherit;text-decoration:none}
.sm-card ul{list-style:none;margin:0;padding:0}
.sm-card li{border-bottom:1px solid #eef1f6;padding:9px 0;font-size:15px;line-height:1.45}
.sm-card li:last-child{border-bottom:0}
.sm-card li a{color:#1c2b5e;text-decoration:none}
.sm-card li a:hover{color:#E63946}
.sm-cta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:18px;background:#1B2F6E;color:#fff;border-radius:16px;padding:28px 32px;margin-top:14px}
.sm-cta b{display:block;font-size:20px}
.sm-cta span{opacity:.8;font-size:15px}
.sm-cta .sm-btns{display:flex;gap:12px;flex-wrap:wrap}
.sm-cta a{display:inline-block;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none;font-size:15px}
.sm-cta .call{background:#fff;color:#1B2F6E}
.sm-cta .wa{background:#25D366;color:#fff}
@media(max-width:1000px){.sm-grid{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.sm-grid{grid-template-columns:1fr}.sm-page{padding:104px 16px 48px}.sm-card{padding:20px 18px 12px}.sm-cta{padding:22px 20px}}
</style>'''

body = (CSS + '\n<main class="sm-page"><div class="sm-in">'
        '<span class="sm-k">Sitemap</span><h1>Everything on Pulse</h1>'
        f'<p class="sm-lead">Every page on pulseio.in in one place: {total} pages of products, price guides, clinical guides and company news. '
        'For wheelchairs, visit <a href="https://pulsemotion.in/">pulsemotion.in</a>.</p>'
        '<div class="sm-grid">' + ''.join('<div class="sm-col">' + ''.join(c) + '</div>' for c in cols) + '</div>'
        '<div class="sm-cta"><div><b>Need help choosing the right equipment?</b>'
        '<span>Talk to the Pulse team for specifications, a quote or a demo.</span></div>'
        '<div class="sm-btns"><a class="call" href="tel:+919071101108">Call +91 90711 01108</a>'
        '<a class="wa" href="https://wa.me/919071101108" target="_blank" rel="noopener noreferrer">WhatsApp us</a></div></div>'
        '</div></main>\n\n')

tpl = open('privacy-policy.html', encoding='utf-8').read()
desc = f'All {total} pages on pulseio.in in one place: Pulse medical equipment products by category, price guides, clinical guides and company news.'
T = 'Sitemap: All Pages on pulseio.in | Pulse'
tpl = tpl.replace('How Pulse collects, uses and protects your personal data, including cookies and enquiry forms, as a medical equipment manufacturer in India.', desc)
tpl = tpl.replace('Privacy Policy | Pulse Medical Equipment Manufacturer', T)
tpl = tpl.replace('https://www.pulseio.in/privacy-policy.html', 'https://www.pulseio.in/sitemap.html')
tpl = re.sub(r'<script type="application/ld\+json">.*?</script>',
             '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"Sitemap","url":"https://www.pulseio.in/sitemap.html","isPartOf":{"@type":"WebSite","name":"Pulse","url":"https://www.pulseio.in/"}}</script>',
             tpl, count=1, flags=re.S)
a = tpl.index('<!-- HERO -->'); b = tpl.index('<div id="global-footer"')
tpl = tpl[:a] + body + tpl[b:]
open('sitemap.html', 'w', encoding='utf-8').write(tpl)
print('pages', total, 'cards', len(cards))
