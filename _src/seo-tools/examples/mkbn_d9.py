import sys, os
sys.path.insert(0,'/home/claude/work')
from make_banner import make
from PIL import Image
R='/home/claude/site/'
B=R+'image/Blogs Banners/'
V=R+'image/Critical care/pulse-universal-icu-ventilator.webp'
P=R+'image/Renal care/pdm-6000-precision-haemodialysis-system-transparent.png'
Z='/home/claude/work/bn/zt_clean.png'
J=[('Heart Stent Side Effects','Cardiac Care','Heart Stent Side Effects',['Common','Serious Risks','Stent Clot','When to Get Help'],'What is normal after a stent, and what is not.',R+'image/Cardiac care/evera-everolimus-stent.opt.webp'),('Cryolipolysis Side Effects','Aesthetics','Cryolipolysis Side Effects',['Redness','Numbness','Rare PAH','Who Should Avoid'],'What to expect after fat freezing.',R+'image/Aesthetics images/cool-shape-transparent.webp'),('RF Microneedling Side Effects','Aesthetics','RF Microneedling Side Effects',['Common','FDA Warning','Indian Skin','Aftercare'],'What is normal after RF microneedling.',R+'image/Aesthetics images/nodd-transparent.webp')]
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
