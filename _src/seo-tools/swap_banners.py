import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'e7a5b4a3-image.png':('What Is an AV Fistula','blog-what-is-av-fistula.html','What is an AV fistula: dialysis patient\'s forearm with fistula needles, with an inset showing an artery joined to a vein'),
 'c549201d-image.png':('Excimer Laser for Vitiligo','blog-excimer-laser-vitiligo.html','Excimer laser for vitiligo: 308 nm UVB handpiece treating white patches on the skin'),
 '8911422f-image.png':('Pico Laser Treatment','blog-pico-laser-treatment.html','Pico laser treatment: picosecond laser handpiece treating pigmentation on a woman\'s cheek'),
 '1a2a5b85-image.png':('AV Fistula Surgery','blog-av-fistula-surgery.html','AV fistula surgery for dialysis access: a pair of AV fistula needles with green and orange wings'),
 '4b4d2f30-image.png':('Laser Skin Whitening','blog-laser-skin-whitening.html','Laser skin whitening guide: Wavelength Pro X laser and BBL IPL machines in an aesthetic clinic'),
 '29ef13db-image.png':('Laser Hair Removal Face','blog-laser-hair-removal-face.html','Laser hair removal for the face: Wavelength Pro X diode laser and BBL Super IPL machines in a clinic')}
def save(im,size,path,limit):
    im=im.resize(size,Image.LANCZOS)
    for q in range(85,30,-5):
        b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6)
        if b.tell()<=limit: break
    open(path,'wb').write(b.getvalue()); return q,b.tell()
files=[f for f in glob.glob(R+'**/*',recursive=True) if f.endswith(('.html','.xml','.txt','.json','.js')) and '/.git/' not in f and '/_src/' not in f]
for up,(name,page,alt) in M.items():
    im=Image.open(U+up).convert('RGB')
    print(name, im.size, save(im,(640,475),BD+name+' banner.webp',30000), save(im,(1200,891),BD+name+' share.webp',60000))
    enc=urllib.parse.quote(name)
    pat=re.compile(re.escape(enc)+r'%20(banner|share)\.webp(\?v=\d+)?')
    altq=alt.replace('"','&quot;')
    for f in files:
        s=open(f,encoding='utf-8').read()
        if enc+'%20' not in s: continue
        t=pat.sub(lambda m: enc+'%20'+m.group(1)+'.webp?v=2', s)
        def fix(m):
            tag=m.group(0)
            if enc+'%20banner.webp' not in tag and enc+'%20share.webp' not in tag: return tag
            return re.sub(r'alt="[^"]*"','alt="'+altq+'"',tag) if 'alt="' in tag else tag.replace('<img ','<img alt="'+altq+'" ')
        t=re.sub(r'<img [^>]*>',fix,t)
        if f.endswith(page):
            for prop,attr in [('og:image:alt','property'),('twitter:image:alt','name')]:
                if prop in t: t=re.sub(r'(<meta %s="%s" content=")[^"]*'%(attr,re.escape(prop)), lambda m: m.group(1)+altq, t)
                else:
                    anchor=re.search(r'  <meta name="twitter:image" content="[^"]*">\n',t)
                    t=t[:anchor.end()]+'  <meta %s="%s" content="%s">\n'%(attr,prop,altq)+t[anchor.end():]
        if t!=s: open(f,'w',encoding='utf-8').write(t); print('   ',f.replace(R,''))
