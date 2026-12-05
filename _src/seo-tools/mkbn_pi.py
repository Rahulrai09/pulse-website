import sys, os
sys.path.insert(0,'/home/claude/work')
from make_banner import make
from PIL import Image
R='/home/claude/site/'
B=R+'image/Blogs Banners/'
V=R+'image/Critical care/pulse-universal-icu-ventilator.webp'
P=R+'image/Renal care/pdm-6000-precision-haemodialysis-system-transparent.png'
Z='/home/claude/work/bn/zt_clean.png'
J=[('Perfusion Index PI','Critical Care','Perfusion Index (PI) Normal Range',['PI vs SpO2','Low PI','Newborns','ICU'],'The number next to SpO2, explained.',R+'image/Critical care/patient-monitor-transparent.png')]
for name,cat,title,topics,sub,prod in J:
    png='/home/claude/work/bn/'+name+'.png'
    make(png,cat,title,topics,sub,prod)
    im=Image.open(png).convert('RGB')
    for suf,size,lim in [(' banner.webp',(640,475),30000),(' share.webp',(1200,891),60000)]:
        out=B+name+suf; q=82
        r=im.resize(size,Image.LANCZOS)
        while True:
            r.save(out,'WEBP',quality=q,method=6)
            if os.path.getsize(out)<=lim or q<40: break
            q-=6
        print(out.split('/')[-1], os.path.getsize(out), q)
