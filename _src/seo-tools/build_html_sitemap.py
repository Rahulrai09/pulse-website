import re,html,os
R='/home/claude/site/'
os.chdir(R)
locs=re.findall(r'<loc>https://www\.pulseio\.in/([^<]*)</loc>',open('sitemap.xml').read())
HUBS=[('critical-care','Critical Care'),('renal-care','Renal Care'),('cardiac-care','Cardiac Care'),('aesthetics','Aesthetics'),('ivd-diagnostics','IVD Diagnostics'),('hospital-setup','Hospital Setup'),('surgical','Surgical'),('rehabilitation','Rehabilitation')]
HN=dict(HUBS)
def fpath(u):
    if u=='' : return 'index.html'
    if u.endswith('/'): return u[:-1]+'.html' if os.path.exists(u[:-1]+'.html') else u+'index.html'
    return u
def title(f):
    try: s=open(f,encoding='utf-8').read()
    except Exception: return None,''
    t=re.search(r'<title>(.*?)</title>',s,re.S)
    t=html.unescape(t.group(1)).strip() if t else f
    t=re.split(r'\s+[|–-]\s+Pulse\b',t)[0].strip()
    return t,s
main=[];prod={k:[] for k,_ in HUBS};guides={k:[] for k,_ in HUBS};gen=[]
for u in locs:
    f=fpath(u)
    t,s=title(f)
    if t is None: continue
    url='/'+u
    if u.startswith('blog-'):
        body=s.split('<div id="global-footer"')[0]
        m=re.search(r'href="/(critical-care|renal-care|cardiac-care|aesthetics|ivd-diagnostics|hospital-setup|surgical|rehabilitation)\.html"',body)
        (guides[m.group(1)] if m else gen).append((t,url))
    elif '/' in u.strip('/'):
        k=u.split('/')[0]
        (prod[k] if k in prod else main).append((t,url))
    else:
        main.append((t,url))
def ul(items):
    items=sorted(set(items),key=lambda x:x[0].lower())
    return '<ul class="sm-list">'+''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for t,u in items)+'</ul>'
parts=['<h2>Main pages</h2>',ul(main)]
pc=sum(len(v) for v in prod.values()); gc=sum(len(v) for v in guides.values())+len(gen)
parts.append(f'<h2>Products ({pc})</h2>')
for k,n in HUBS:
    if prod[k]: parts+= [f'<h3><a href="/{k}.html">{n}</a></h3>',ul(prod[k])]
parts.append(f'<h2>Guides and articles ({gc})</h2>')
for k,n in HUBS:
    if guides[k]: parts+= [f'<h3>{n} guides</h3>',ul(guides[k])]
if gen: parts+=['<h3>Company news and general guides</h3>',ul(gen)]
content='\n'.join(parts)
tpl=open('privacy-policy.html',encoding='utf-8').read()
total=len(main)+pc+gc
desc=f'All {total} pages on pulseio.in in one place: Pulse medical equipment products by category, price guides, clinical guides and company pages.'
T='Sitemap: All Pages on pulseio.in | Pulse'
tpl=tpl.replace('How Pulse collects, uses and protects your personal data, including cookies and enquiry forms, as a medical equipment manufacturer in India.',desc)
tpl=tpl.replace('Privacy Policy | Pulse Medical Equipment Manufacturer',T)
tpl=tpl.replace('https://www.pulseio.in/privacy-policy.html','https://www.pulseio.in/sitemap.html')
tpl=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"Sitemap","url":"https://www.pulseio.in/sitemap.html","isPartOf":{"@type":"WebSite","name":"Pulse","url":"https://www.pulseio.in/"}}</script>',tpl,count=1,flags=re.S)
tpl=tpl.replace('<span class="legal-hero-eyebrow">LEGAL</span>','<span class="legal-hero-eyebrow">SITEMAP</span>').replace('<h1>Privacy Policy</h1>','<h1>Sitemap</h1>')
tpl=re.sub(r'<div class="legal-hero-updated">[^<]*</div>',f'<div class="legal-hero-updated">{total} pages · Updated 15 December 2026</div>',tpl)
a=tpl.index('<!-- CONTENT -->'); b=tpl.index('<div id="global-footer"')
sec=tpl[a:b]
open_tag=re.search(r'<section[^>]*>',sec).group(0)
css='<style>.sm-list{columns:3 260px;column-gap:32px;list-style:none;margin:8px 0 28px;padding:0}.sm-list li{break-inside:avoid;padding:4px 0;font-size:15px;line-height:1.4}.sm-list a{color:#1B2F6E;text-decoration:none}.sm-list a:hover{color:#E63946;text-decoration:underline}.sm-wrap h3{margin-top:18px}.sm-wrap h3 a{color:inherit}</style>'
new='<!-- CONTENT -->\n'+css+'\n'+open_tag.replace('class="','class="sm-wrap ',1) if 'class="' in open_tag else open_tag
new='<!-- CONTENT -->\n'+css+'\n'+(open_tag[:-1]+' style="max-width:1200px;margin:0 auto;padding:48px 5%">' if 'class' not in open_tag else open_tag)+'\n<p>Every page on pulseio.in, grouped by product category and guide topic. For wheelchairs, visit <a href="https://pulsemotion.in/">pulsemotion.in</a>.</p>\n<div class="sm-wrap">'+content+'</div>\n</section>\n\n'
tpl=tpl[:a]+new+tpl[b:]
open('sitemap.html','w',encoding='utf-8').write(tpl)
print(total,len(main),pc,gc,len(gen), {k:len(v) for k,v in guides.items()})
