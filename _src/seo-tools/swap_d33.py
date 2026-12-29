import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'409bda27-image.png':('CT Coronary Angiography','blog-ct-coronary-angiography.html','Patient lying on a CT scanner table beside a monitor showing a 3D image of the heart and coronary arteries, for CT coronary angiography'),
'21bd418a-image.png':('Lip Pigmentation Treatment','blog-lip-pigmentation-treatment.html','Woman having her lips treated in a clinic with a before-and-after view of dark and pink lips, for lip pigmentation treatment'),
'bf615917-image.png':('Peritoneal Dialysis','blog-peritoneal-dialysis.html','Woman at home on a sofa pointing to her peritoneal dialysis catheter site, with a dialysis fluid bag on a drip stand, for peritoneal dialysis')}
def save(im,size,path,limit):
    im=im.resize(size,Image.LANCZOS)
    for q in range(85,30,-5):
        b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6)
        if b.tell()<=limit: break
    open(path,'wb').write(b.getvalue()); return q,b.tell()
files=[f for f in glob.glob(R+'**/*',recursive=True) if f.endswith(('.html','.xml','.txt','.json','.js')) and '/.git/' not in f and '/_src/' not in f and not re.search(r'types-of-ventilators|top-medical-equipment-companies|dialysis-machine-price|ecg-machine-price|patient-monitor-price|5para-vs-7para',f)]
for up,(name,page,alt) in M.items():
    im=Image.open(U+up).convert('RGB')
    print(name, im.size, save(im,(640,475),BD+name+' banner.webp',30000), save(im,(1200,891),BD+name+' share.webp',60000))
    enc=urllib.parse.quote(name)
    pat=re.compile(r'Banners/'+re.escape(enc)+r'%20(banner|share)\.webp(\?v=\d+)?')
    altq=alt.replace('"','&quot;')
    for f in files:
        s=open(f,encoding='utf-8').read()
        if enc+'%20' not in s: continue
        t=pat.sub(lambda m: 'Banners/'+enc+'%20'+m.group(1)+'.webp?v=2', s)
        def fix(m):
            tag=m.group(0)
            if 'Banners/'+enc+'%20banner.webp' not in tag and 'Banners/'+enc+'%20share.webp' not in tag: return tag
            return re.sub(r'alt="[^"]*"','alt="'+altq+'"',tag) if 'alt="' in tag else tag.replace('<img ','<img alt="'+altq+'" ')
        t=re.sub(r'<img [^>]*>',fix,t)
        if f.endswith(page):
            t=t.replace('Banners/'+enc+'%20inner%20banner.webp','Banners/'+enc+'%20share.webp?v=2')
            t=t.replace('<meta property="og:image:width" content="1440">','<meta property="og:image:width" content="1200">').replace('<meta property="og:image:height" content="560">','<meta property="og:image:height" content="891">')
            for prop,attr in [('og:image:alt','property'),('twitter:image:alt','name')]:
                if prop in t: t=re.sub(r'(<meta %s="%s" content=")[^"]*'%(attr,re.escape(prop)), lambda m: m.group(1)+altq, t)
                else:
                    anchor=re.search(r'  <meta name="twitter:image" content="[^"]*">\n',t)
                    t=t[:anchor.end()]+'  <meta %s="%s" content="%s">\n'%(attr,prop,altq)+t[anchor.end():]
        if t!=s: open(f,'w',encoding='utf-8').write(t); print('   ',f.replace(R,''))
