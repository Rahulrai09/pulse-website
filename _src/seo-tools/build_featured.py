import re, html, urllib.parse
R='/home/claude/site/'
s=open(R+'index.html',encoding='utf-8').read()
a=s.index('<!-- WHO WE SERVE -->'); b=s.index('<!-- FAQ -->')
old=s[a:b]
ab=open(R+'articles-blogs.html',encoding='utf-8').read()
CARDIMG={h.strip('/'):i for h,i in re.findall(r'<a href="([^"]+)" class="article-card".*?<img src="([^"]+)"',ab,re.S)}
def mins(href):
    f=href.strip('/')
    try: m=re.search(r'(\d+) Min Read',open(R+f,encoding='utf-8').read()); return m.group(1) if m else ''
    except Exception: return ''
def thumb(href):
    f=href.strip('/')
    if f in CARDIMG: return '/'+CARDIMG[f].split('?')[0]
    if '5-para-patient-monitor' in f: return '/image/Critical%20care/patient-monitor-transparent.webp'
    p=open(R+f.rstrip('/')+('.html' if f.endswith('/') is False and not f.endswith('.html') else ''),encoding='utf-8').read() if False else ''
    return None
P='/image/Portfolio/'; D='/image/Design%20to%20delivery/'; AM='/image/Amtz%20carousal%20moving%20images/compressed/'
# items: (href, title, sub, photo-for-feature or None)
old_links=re.findall(r'<a class="(?:wws|pg)-card" href="([^"]+)"><b>([^<]+)</b><span>([^<]+)</span>',old)
L={t:(h,t,sub) for h,t,sub in old_links}
WWS=[('New hospitals',P+'hospital-setup.webp'),('Existing hospitals',D+'after-sales-service.webp'),('Clinics, labs and dialysis',P+'renal-care.webp'),('Patients at home',P+'rehabilitation.webp'),('Dealers and distributors',D+'delivery-%26-installation-1.webp'),('Government and tenders',AM+'amtz-factory-1.opt.webp')]
PRICE_F=[('ICU ventilator price',P+'critical-care.webp'),('Stent price',P+'cardiac-care.webp'),('Hydrafacial cost',P+'aesthetics.webp'),('Biochemistry analyzer price',P+'ivd-diagnostics.opt.webp')]
CLIN_F=[('Patient monitor normal values',P+'critical-care.webp'),('Ventilator modes explained',D+'delivery-installation.webp'),('Recovery after angioplasty',P+'cardiac-care.webp'),('Abnormal ECG report',D+'design.webp')]
price_titles=[t for h,t,sub in old_links[6:22]]
clin_titles=[t for h,t,sub in old_links[22:30]]
# latest articles
st=ab.index('id="blogs-section"')
lat=re.findall(r'<a href="([^"]+)" class="article-card".*?<img src="([^"]+)".*?<div class="article-meta">([A-Z][a-z]+ \d+, \d{4}).*?(\d+) MIN READ.*?<h3>(.*?)</h3>',ab[st:],re.S)[:8]
LAT_PH=[P+'critical-care.webp',D+'engineer.webp',D+'manufacturing.webp',D+'design.webp']
e=html.escape
def feat(cls,href,title,sub,img,label,mn):
    meta=f'<span class="ft-min">{mn} min read</span>' if mn else ''
    return (f'<a class="ft-card {cls}" href="{href}"><img src="{img}" alt="" loading="lazy">'
            f'<span class="ft-lab">{label}</span><span class="ft-txt">{meta}<b>{title}</b><span class="ft-sub">{sub}</span></span></a>')
def small(href,title,sub,img,label,extra=''):
    im=f'<img src="{img}" alt="" loading="lazy">' if img else ''
    return (f'<a class="ft-s" href="{href}"><span class="ft-dot">{im}</span><span class="ft-st">'
            f'<b>{title}</b><span class="ft-ss">{sub}</span><span class="ft-sl">{extra}{label}</span></span></a>')
def panel(pid,heading,sub,feats,smalls,more):
    cls=['ft-a','ft-b','ft-c','ft-d']
    g=''.join(feat(cls[i],*f) for i,f in enumerate(feats))
    sm=''.join(small(*x) for x in smalls)
    return (f'<div class="ft-panel" id="ft-{pid}" role="tabpanel" aria-labelledby="ft-t-{pid}"{" hidden" if pid!="serve" else ""}>'
            f'<h3 class="ft-h">{heading}</h3><p class="ft-p">{sub}</p><div class="ft-grid">{g}</div>'
            f'<span class="ft-dots" aria-hidden="true">{"<i></i>"*len(feats)}</span>'
            f'<div class="ft-row{" ft-clip" if len(smalls)>5 else ""}">{sm}</div>'
            f'{"<button class=ft-mbtn type=button>Show all " + str(len(smalls)) + " guides</button>" if len(smalls)>5 else ""}{more}</div>')
def F(t,img,label): h,t2,sub=L[t]; return (h,t2,sub,img,label,mins(h))
def S(t,label): h,t2,sub=L[t]; return (h,t2,sub,thumb(h),label)
serve=panel('serve','One partner for every medical equipment buyer','New hospitals and old ones, clinics, dealers, government buyers and families at home. Pulse supplies, installs and services for all of them, across India.',
    [F(t,i,'Who we serve') for t,i in WWS[:4]],
    [(L[t][0],L[t][1],L[t][2],i,'Who we serve') for t,i in WWS[4:]],
    '<a class="ft-more" href="/who-we-serve.html">See everyone we serve &rarr;</a>')
pf=[t for t,_ in PRICE_F]
price=panel('price','Medical equipment prices in India, 2026','Plain price ranges, what drives the cost and what to check before you buy.',
    [F(t,i,'Price guide') for t,i in PRICE_F],[S(t,'Price guide') for t in price_titles if t not in pf],
    '<a class="ft-more" href="/medical-equipment-price-index.html">See the 2026 price index &rarr;</a>')
cf=[t for t,_ in CLIN_F]
clin=panel('clinical','How hospital equipment works, explained simply','Plain-language explainers on monitors, ventilators, ECGs and more, for doctors, nurses and families.',
    [F(t,i,'Clinical guide') for t,i in CLIN_F],[S(t,'Clinical guide') for t in clin_titles if t not in cf],
    '<a class="ft-more" href="/articles-blogs.html">See all guides &rarr;</a>')
lf=[('/'+h,html.unescape(t),d,LAT_PH[i],'Article',m) for i,(h,img,d,m,t) in enumerate(lat[:4])]
ls=[('/'+h,html.unescape(t),'','/'+img.split('?')[0],'Article',f'{d} &middot; ') for h,img,d,m,t in lat[4:8]]
lat_p=panel('latest','Recently published','The newest guides from the Pulse team.',lf,ls,'<a class="ft-more" href="/articles-blogs.html">See all articles &rarr;</a>')
CSS='''<style>
#featured{padding:64px 5% 48px;background:#fff}
#featured .ft-in{max-width:1240px;margin:0 auto}
#featured .ft-top{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;flex-wrap:wrap}
#featured .ft-k{font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#F07C2A}
#featured h2{font-size:clamp(30px,4.2vw,52px);font-weight:800;color:#0a1e40;margin:6px 0 0;line-height:1.05;letter-spacing:-.5px}
#featured .ft-rec{display:inline-flex;align-items:center;gap:10px;color:#0a1e40;font-weight:800;font-size:clamp(16px,1.6vw,22px);text-decoration:none;white-space:nowrap}
#featured .ft-rec i{display:inline-flex;width:24px;height:24px;border-radius:50%;background:#E63946;color:#fff;align-items:center;justify-content:center;font-style:normal;font-size:14px}
#featured .ft-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:26px 0 22px;border-bottom:1px solid #e4e9f2}
#featured .ft-tab{appearance:none;border:0;background:none;padding:12px 4px;margin-right:18px;font:inherit;font-size:13px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#7a8398;cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-1px}
#featured .ft-tab[aria-selected="true"]{color:#0a1e40;border-bottom-color:#E63946}
#featured .ft-h{font-size:clamp(20px,2.2vw,26px);font-weight:800;color:#0a1e40;margin:0 0 4px}
#featured .ft-p{color:#5b6478;font-size:15px;margin:0 0 20px;max-width:720px}
#featured .ft-grid{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:255px 255px;gap:18px}
#featured .ft-card{position:relative;display:block;overflow:hidden;background:#0f1f4b;text-decoration:none;color:#fff}
#featured .ft-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
#featured .ft-card:hover img{transform:scale(1.05)}
#featured .ft-card:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,14,38,.55) 0%,rgba(6,14,38,0) 38%,rgba(6,14,38,.15) 55%,rgba(6,14,38,.88) 100%)}
#featured .ft-a{grid-row:1/3}#featured .ft-b{grid-row:1/3}
#featured .ft-lab,#featured .ft-txt{position:absolute;z-index:1;left:28px;right:28px}
#featured .ft-lab{top:26px;font-size:12px;font-weight:600;letter-spacing:3px;text-transform:uppercase}
#featured .ft-txt{bottom:26px;display:flex;flex-direction:column;gap:6px}
#featured .ft-min{font-size:12px;letter-spacing:3px;text-transform:uppercase;opacity:.9}
#featured .ft-txt b{font-size:clamp(20px,2vw,28px);line-height:1.15;font-weight:800}
#featured .ft-c .ft-txt b,#featured .ft-d .ft-txt b,#featured .ft-b .ft-txt b{font-size:clamp(17px,1.45vw,22px)}
#featured .ft-c .ft-txt b,#featured .ft-d .ft-txt b{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
#featured .ft-dot img[src*='transparent']{object-fit:contain;object-position:center;background:#f3f6fb;padding:8px}
#featured .ft-sub{font-size:14px;opacity:.85}
#featured .ft-row{display:grid;grid-template-columns:repeat(4,1fr);gap:26px 22px;margin-top:30px}
#featured .ft-s{display:flex;gap:16px;align-items:center;text-decoration:none}
#featured .ft-dot{flex:0 0 92px;width:92px;height:92px;border-radius:50%;overflow:hidden;background:#1B2F6E}
#featured .ft-dot img{width:100%;height:100%;object-fit:cover;object-position:right center}
#featured .ft-st{display:flex;flex-direction:column;gap:4px}
#featured .ft-st b{color:#0a1e40;font-size:16px;line-height:1.25}
#featured .ft-s:hover b{color:#E63946}
#featured .ft-ss{color:#5b6478;font-size:13px}
#featured .ft-sl{font-size:11px;letter-spacing:2.5px;text-transform:uppercase;color:#7a8398}
#featured .ft-more{display:inline-block;margin-top:26px;color:#1B2F6E;font-weight:700;text-decoration:none}
#featured .ft-mbtn,#featured .ft-dots{display:none}
@media(max-width:1000px){#featured .ft-grid{grid-template-columns:1fr 1fr;grid-template-rows:300px 220px 220px}#featured .ft-a{grid-column:1/3;grid-row:auto}#featured .ft-b{grid-row:auto}#featured .ft-row{grid-template-columns:1fr 1fr}}
@media(max-width:600px){
#featured{padding:40px 0 32px;background:#f6f8fc}
#featured .ft-top,#featured .ft-h,#featured .ft-row,#featured .ft-more,#featured .ft-mbtn{margin-left:16px;margin-right:16px}
#featured .ft-top{display:block}
#featured .ft-k{font-size:11px}
#featured h2{font-size:28px;letter-spacing:-.3px}
#featured .ft-rec{display:none}
#featured .ft-tabs{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding:2px 16px;margin:18px 0 20px;gap:8px;border:0}
#featured .ft-tabs::-webkit-scrollbar{display:none}
#featured .ft-tab{flex:0 0 auto;margin:0;padding:9px 16px;border:1px solid #d6deec;border-radius:999px;background:#fff;font-size:12px;letter-spacing:1px;color:#3c4760}
#featured .ft-tab[aria-selected="true"]{background:#0a1e40;border-color:#0a1e40;color:#fff}
#featured .ft-h{font-size:19px;line-height:1.25;margin-bottom:14px}
#featured .ft-p{display:none}
#featured .ft-grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding:0 16px;scrollbar-width:none}
#featured .ft-grid::-webkit-scrollbar{display:none}
#featured .ft-card{flex:0 0 84%;height:270px;scroll-snap-align:start;scroll-margin-left:16px;border-radius:14px}
#featured .ft-lab,#featured .ft-txt{left:18px;right:18px}#featured .ft-lab{top:16px;font-size:10px;letter-spacing:2px;background:rgba(255,255,255,.16);backdrop-filter:blur(4px);padding:5px 10px;border-radius:999px;right:auto}
#featured .ft-txt{bottom:16px;gap:4px}#featured .ft-min{font-size:10px;letter-spacing:2px}
#featured .ft-txt b,#featured .ft-c .ft-txt b,#featured .ft-d .ft-txt b,#featured .ft-b .ft-txt b{font-size:20px}
#featured .ft-sub{font-size:13px}
#featured .ft-dots{display:flex;justify-content:center;gap:6px;margin-top:12px}
#featured .ft-dots i{width:6px;height:6px;border-radius:50%;background:#c9d4ec}
#featured .ft-dots i:first-child{width:18px;border-radius:3px;background:#0a1e40}
#featured .ft-row{display:block;margin-top:20px;background:#fff;border:1px solid #e4e9f2;border-radius:14px;overflow:hidden}
#featured .ft-s{padding:12px 14px;border-bottom:1px solid #eef1f7;gap:12px}
#featured .ft-s:last-child{border-bottom:0}
#featured .ft-s:after{content:"›";margin-left:auto;color:#9aa3b8;font-size:22px;padding-left:8px}
#featured .ft-dot{flex-basis:52px;width:52px;height:52px;border-radius:12px}
#featured .ft-st b{font-size:15px}#featured .ft-ss{font-size:12.5px}#featured .ft-sl{display:none}
#featured .ft-row.ft-clip .ft-s:nth-child(n+6){display:none}
#featured .ft-mbtn{display:block;width:calc(100% - 32px);margin-top:12px;padding:12px;border:0;border-radius:10px;background:#0a1e40;color:#fff;font:inherit;font-weight:700;font-size:14px;cursor:pointer}
#featured .ft-more{display:block;text-align:center;margin-top:16px;font-size:14px}
}
</style>'''
JS='''<script>
(function(){var t=document.querySelectorAll('#featured .ft-tab');t.forEach(function(b){b.addEventListener('click',function(){t.forEach(function(x){var on=x===b;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});});});
document.querySelectorAll('#featured .ft-grid').forEach(function(g){var d=g.nextElementSibling;if(!d||!d.classList.contains('ft-dots'))return;g.addEventListener('scroll',function(){var i=Math.round(g.scrollLeft/(g.children[0].offsetWidth+12));[].forEach.call(d.children,function(x,k){x.style.width=k===i?'18px':'6px';x.style.borderRadius=k===i?'3px':'50%';x.style.background=k===i?'#0a1e40':'#c9d4ec';});},{passive:true});});
document.querySelectorAll('#featured .ft-mbtn').forEach(function(m){m.addEventListener('click',function(){m.previousElementSibling.classList.remove('ft-clip');m.remove();});});})();
</script>'''
tabs=''.join(f'<button class="ft-tab" role="tab" id="ft-t-{p}" aria-controls="ft-{p}" aria-selected="{"true" if p=="serve" else "false"}"{"" if p=="serve" else " tabindex=\"-1\""}>{n}</button>' for p,n in [('serve','Who we serve'),('price','Price guides'),('clinical','Clinical guides'),('latest','Latest articles')])
NEW=(f'<!-- FEATURED: who we serve, price guides, clinical guides, latest articles -->\n<section id="featured" aria-label="Featured guides">\n<span id="who-we-serve"></span><span id="price-guides"></span>\n{CSS}\n<div class="ft-in"><div class="ft-top"><div><span class="ft-k">Guides and resources</span><h2>Featured from Pulse</h2></div>'
     f'<a class="ft-rec" href="/articles-blogs.html">Recently published <i aria-hidden="true">&rarr;</i></a></div>'
     f'<div class="ft-tabs" role="tablist">{tabs}</div>{serve}{price}{clin}{lat_p}</div>\n{JS}\n</section>\n')
# check every old link kept
for h,t,sub in old_links: assert f'href="{h}"' in NEW, h
out=s[:a]+NEW+s[b:]
import sys
open(sys.argv[1],'w',encoding='utf-8').write(out)
print('ok', len(old_links), NEW.count('class="ft-card'), NEW.count('class="ft-s"'))
