import re, html, json, sys
T = {
'blog-ecg-normal-values-pr-qrs-qt.html': ('Normal PR Interval, QRS and QT Range: ECG Chart | Pulse',
  'Normal PR interval: 120–200 ms (3–5 small squares). Normal QRS: under 100 ms. Normal QTc: up to 440 ms (men), 460 ms (women). Chart and abnormal values.'),
'blog-hydrafacial-cost-india.html': ('Hydrafacial Price in India 2026: Rs 1,500–10,000 a Session',
  'Hydra facial price in India: Rs 1,500–3,500 basic, Rs 3,000–10,000 at dermatology clinics, less in packages. City prices and how often to go.'),
'blog-coronary-angiography-cost-india.html': ('Angiogram Cost in India 2026: CT and Cath Lab Prices | Pulse',
  'Angiogram cost in India: CT coronary angiogram Rs 9,000–15,000, cath lab angiography Rs 15,000–60,000, CGHS Rs 13,400. City prices and what is covered.'),
'blog-12-lead-ecg-electrode-placement.html': ('ECG Lead Position Chart: V1 to V6, Limb Leads | Pulse',
  'ECG leads position: V1, V2 in the 4th intercostal space by the sternum, V4 in the 5th at mid-clavicle, V5, V6 level with V4. Limb leads and colour codes.'),
'blog-manual-wheelchair-price-india.html': ('Wheelchair Price in India 2026: Rs 4,300 to 2.5 Lakh by Type',
  'Wheelchair price in India: manual Rs 4,300–18,000, aluminium Rs 6,800–9,600, reclining Rs 11,800, electric Rs 35,000–2.5 lakh. Types compared.'),
'blog-ecg-test-price-india.html': ('ECG Test Price in India 2026: Rs 150 to 900 by City | Pulse',
  'ECG test cost in India: Rs 150–900 at labs, Rs 25–50 in government hospitals, about Rs 650 at home, CGHS Rs 175. City prices plus TMT and Holter costs.'),
'blog-icu-ventilator-price-india.html': ('Ventilator Machine Price in India 2026: Rs 7–22 Lakh',
  'Ventilator machine price in India: ICU Rs 7–22 lakh, transport Rs 1.5–5.5 lakh, BiPAP Rs 1–3 lakh. What drives the cost, tender prices and what to ask.'),
'blog-dialysis-machine-price-india.html': ('Dialysis Machine Price in India 2026: Rs 5–15 Lakh | Pulse',
  'Dialysis machine price in India: new Rs 5–15 lakh, imported up to Rs 25 lakh, refurbished Rs 2–5 lakh. Plus RO plant, consumables and cost per session.'),
'blog-ecg-machine-price-india.html': ('ECG Machine Price in India 2026: From Rs 18,600 | Pulse',
  'ECG machine price in India: 1 channel Rs 18,600+, 3 channel Rs 22,400–60,000, 6 channel Rs 25,000–64,500, 12 channel Rs 32,000–1.3 lakh. Compared.'),
'blog-dialyser-price-india.html': ('Dialyzer Price in India 2026: Rs 620 to 1,250 Each | Pulse',
  'Dialyzer (dialyser) price in India: about Rs 620–1,250 per piece. Total consumables Rs 1,100–1,800 a session, with tubing and needles, item by item.'),
'blog-pigmentation-laser-treatment-cost-india.html': ('Pigmentation Laser Treatment Price in India 2026 | Pulse',
  'Laser pigmentation removal cost in India: Rs 5,000–18,000 a session, 3–6 sessions. Q-switched, pico, IPL and peels compared for dark spots and melasma.'),
}
SNIP = {
'blog-ecg-normal-values-pr-qrs-qt.html': ('<p class="snippet-answer">Normal adult ECG intervals: <strong>PR 120 to 200 ms</strong> (3 to 5 small boxes), <strong>QRS under 100 ms</strong>, and <strong>QTc up to about 440 ms in men and 460 ms in women</strong>.',
  '<p class="snippet-answer">The <strong>normal PR interval is 120 to 200 ms</strong> (3 to 5 small squares), the <strong>normal QRS interval is under 100 ms</strong>, and the <strong>normal QTc is up to about 440 ms in men and 460 ms in women</strong>.'),
'blog-dialyser-price-india.html': ('<p class="snippet-answer"><strong>How much do dialysis consumables cost per session in India?</strong> SMD Medicare\'s September 2026 guide puts <strong>total consumables at about Rs 1,100 to Rs 1,800 per session</strong>, depending on single-use or reprocessing. Online listings show <strong>dialysers at about Rs 620 to Rs 1,250 each</strong>, and the same guide',
  '<p class="snippet-answer"><strong>How much does a dialyzer cost in India?</strong> Online listings show <strong>dialysers (dialyzers) at about Rs 620 to Rs 1,250 each</strong>. SMD Medicare\'s September 2026 guide puts <strong>total consumables at about Rs 1,100 to Rs 1,800 per session</strong>, depending on single-use or reprocessing, and'),
}
def L(s): return len(html.unescape(s))
for f,(t,d) in T.items():
    assert L(t)<=60, (f,L(t)); assert L(d)<=155, (f,L(d))
    s=open(f).read()
    ot=html.unescape(re.search(r'<title>(.*?)</title>',s).group(1))
    od=html.unescape(re.search(r'name="description" content="([^"]*)"',s).group(1))
    n=0
    for old,new in ((ot,t),(od,d)):
        for enc in {old, html.escape(old, quote=True), old.replace('&','&amp;')}:
            c=s.count(enc)
            if c:
                s=s.replace(enc, html.escape(new, quote=True) if enc!=old else new); n+=c
    if f in SNIP:
        a,b=SNIP[f]; assert a in s, f; s=s.replace(a,b)
    s=re.sub(r'"dateModified": *"[^"]*"','"dateModified": "2026-12-16"',s)
    open(f,'w').write(s); print(f, n)
sm=open('sitemap.xml').read()
for f in T:
    sm=re.sub(r'(<loc>https://www\.pulseio\.in/'+re.escape(f)+r'</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-16', sm)
open('sitemap.xml','w').write(sm)
