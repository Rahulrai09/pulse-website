import re, html, json, sys
T = {
'blog-biomedical-waste-colour-coding.html': ('Biomedical Waste Colour Code Chart (BMW Rules 2016) | Pulse',
  'Biomedical waste colour coding: yellow for body parts and soiled dressings, red for plastics, white for sharps, blue for glass. Bin chart and 48-hour rule.'),
'blog-normal-delivery-c-section-cost-india.html': ('Delivery Charges in Private Hospital 2026: Normal, C-Section',
  'Normal delivery costs about Rs 45,000–75,000 and a C-section Rs 75,000–1.75 lakh in private hospitals. Free in govt hospitals under JSSK; CGHS rates.'),
'blog-icu-charges-per-day-india.html': ('ICU Charges per Day in India 2026: Rs 7,000–60,000 | Pulse',
  'ICU charges per day in private hospitals: Rs 7,000–30,000, or Rs 15,000–60,000+ on a ventilator. CGHS pays Rs 5,400 a day. Ventilator cost per day.'),
'blog-stent-price-india.html': ('Heart Stent Price in India 2026: Max Rs 39,186 (Govt Cap)',
  'Heart stent price in India: drug-eluting stent capped at Rs 39,186 and bare metal at Rs 10,762, plus GST. The most a hospital can charge for the stent.'),
'blog-circumcision-cost-india.html': ('Circumcision Surgery Cost in India 2026: ZSR Rs 25,000',
  'Circumcision surgery cost in India: open about Rs 18,000, ZSR stapler about Rs 25,000, laser about Rs 38,000. City averages, CGHS rate and insurance.'),
'blog-lft-kft-test-price-india.html': ('LFT KFT Test Price in India 2026: From Rs 350 | Pulse',
  'LFT KFT test price: LFT about Rs 350–900, KFT about Rs 440–1,100 by city. CGHS pays Rs 500 each in metros. What each test checks.'),
'blog-rf-microneedling-cost-india.html': ('Microneedling Cost in India 2026: MNRF Rs 12,000+ a Session',
  'Microneedling (MNRF) cost in India: about Rs 12,000–25,000 a session, up to Rs 40,000 at premium clinics. 3–4 sessions, 2–3 days downtime, vs CO2.'),
'blog-gst-on-medical-equipment-india.html': ('GST Rate on Medical Equipment 2026: 5% or 18%? HSN Table',
  'GST on medical equipment in India: most devices 5% since 22 Sep 2025; hospital beds and OT tables 18%; AMC 18%. HSN code table and worked examples.'),
'blog-angioplasty-cost-india.html': ('Angioplasty Cost in India 2026: City-Wise Prices | Pulse',
  'Angioplasty cost in India: Rs 1.5–4.5 lakh private. City averages from Rs 1.1 lakh in Kolkata to Rs 2.19 lakh in Mumbai, plus Kerala, PM-JAY and CGHS.'),
'blog-hematology-analyzer-price-india.html': ('CBC Machine Price in India 2026: From Rs 1.7 Lakh | Pulse',
  'CBC machine price in India: 3-part hematology analyzer about Rs 1.7–4 lakh, 5-part from Rs 3.6 lakh. Blood test machine running costs and what to check.'),
'blog-cbc-test-price-india.html': ('CBC Test Charges in India 2026: Rs 160–480, CGHS Rs 300',
  'CBC test price in India: about Rs 160–480 at large labs by city, CGHS rate Rs 300 in metros. What a CBC measures, fasting and home collection.'),
'blog-co2-laser-treatment-cost-india.html': ('CO2 Laser Treatment Cost in India 2026: Rs 8,500+ a Session',
  'CO2 laser treatment cost in India: about Rs 8,500–25,000 a session for acne scars, 3–6 sessions, so about Rs 25,000–1 lakh in total. Downtime explained.'),
}
SNIP = {}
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
    s=re.sub(r'"dateModified": *"[^"]*"','"dateModified": "2026-12-29"',s)
    open(f,'w').write(s); print(f, n)
sm=open('sitemap.xml').read()
for f in T:
    sm=re.sub(r'(<loc>https://www\.pulseio\.in/'+re.escape(f)+r'</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-29', sm)
open('sitemap.xml','w').write(sm)
