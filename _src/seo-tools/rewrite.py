import re,glob,urllib.parse,sys,html,os,collections
sys.path.insert(0,'/home/claude/work/alt'); from altmap import P
os.chdir('/home/claude/site')
FROZEN=('types-of-ventilators','top-medical-equipment-companies','dialysis-machine-price','ecg-machine-price','patient-monitor-price','5para-vs-7para')
def norm(src):
    b=urllib.parse.unquote(src.split('?')[0].split('/')[-1]).lower()
    b=re.sub(r'\.(webp|png|jpe?g|svg|gif)$','',b); b=b.replace('.opt','').replace('-transparent','').replace(' transparent','')
    return re.sub(r'[^a-z0-9]','',b)
stems=sorted(P,key=len,reverse=True)
SPECIAL={'kit':'kit contents','parts':None,'needle':'dual air-chamber handpiece','benefits':'treatment benefits','partsexplain':'parts explained',
 'birthmarkremoval':'birthmark removal result','pigmentation':'pigmentation treatment result','tattooremoval':'tattoo removal result',
 'angle2':'second angle','explain':'features explained','specification':'technical specifications','connectwithphone':'app connectivity',
 'brochure':'brochure cover','balloonbrochure':'brochure cover','1':None,'2':None}
VIEW=re.compile(r'(front view|rear view|side view|in an ICU room|applicator view \d|parts and size chart[^"]*)',re.I)
def new_alt(st,rest,old):
    g,b=P[st]; base=f'{g} – Pulse {b}'
    w=re.search(r'\bwith ([^"]+)$',old or '')
    if w and w.group(1).lower() not in base.lower() and 'view' not in w.group(1): base+=' with '+w.group(1)
    v=VIEW.search(old or '')
    if v: return base+', '+v.group(1)
    if st=='nodd' and rest=='parts': return base+', gold-plated needle cartridge'
    if st=='coolshape' and rest=='parts': return base+', applicator parts'
    if rest in SPECIAL and SPECIAL[rest]: return base+', '+SPECIAL[rest]
    m=re.fullmatch(r'0?([2-9])',rest)
    if m and st not in ('ventilator','circumease'): return base+f', photo {m.group(1)}'
    if st=='emcode' and rest in('1','2'): return base+f', applicator view {rest}'
    return base
H1={}
for f in glob.glob('blog-*.html'):
    m=re.search(r'<h1[^>]*>(.*?)</h1>',open(f,errors='ignore').read(),re.S)
    if m: H1[f]=re.sub(r'\s+',' ',re.sub('<[^>]+>','',m.group(1))).strip()
EXTRA={'chatgptimagemay282026041039pm':'Baby warmer (infant radiant warmer) for NICU and labour rooms – Pulse',
 'otexaminationlight':'LED examination light, mobile – Pulse','otlightpremiumglobusdome':'LED dome OT light for operation theatres – Pulse Globus Dome',
 'modularottheatre':'Modular operation theatre (modular OT) – Pulse'}
stats=collections.Counter(); changed=[]
for f in glob.glob('**/*.html',recursive=True):
    if f.startswith(('_src','pulse-page-generator','scripts','admin')) or any(x in f for x in FROZEN): continue
    s=open(f,encoding='utf-8').read(); orig=s
    def fix(m):
        tag=m.group(0); sm=re.search(r'src="([^"]+)"',tag); am=re.search(r'alt="([^"]*)"',tag)
        if not sm or '${' in tag or "' +" in tag or not am: return tag
        src=sm.group(1); old=html.unescape(am.group(1)); n=norm(src); new=None
        if 'Banner' in src:
            if len(old.split())<5:
                pre=s[max(0,m.start()-600):m.start()]
                hs=re.findall(r'href="/?(blog-[^"#]+\.html)',pre)
                if hs and hs[-1] in H1 and len(H1[hs[-1]].split())>len(old.split()): new=H1[hs[-1]]
                elif f in H1 and old and old.lower() in H1[f].lower(): new=H1[f]
        else:
            st=next((x for x in stems if n.startswith(x)),None)
            if st:
                if st=='ventilator' and n=='ventilator1' and not VIEW.search(old): new=f'{P[st][0]} – Pulse {P[st][1]}'
                else: new=new_alt(st,n[len(st):],old)
            elif n in EXTRA: new=EXTRA[n]
        if not new or new==old: return tag
        stats['banner' if 'Banner' in src else 'product']+=1
        return tag[:am.start(1)]+html.escape(new,quote=True).replace('&#x27;',"'")+tag[am.end(1):]
    s=re.sub(r'<img\b[^>]*>',fix,s)
    if s!=orig: open(f,'w',encoding='utf-8',newline='').write(s); changed.append(f)
print(stats,len(changed))
