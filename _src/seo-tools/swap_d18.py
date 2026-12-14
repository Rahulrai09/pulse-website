import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'33e5ec21-image.png':('Hypokalemia ECG U Wave','blog-hypokalemia-ecg-u-wave.html','Hypokalemia on ECG: flat T wave and prominent U wave on an ECG strip, with a potassium blood sample and patient monitor'),
 'f944238a-image.png':('Pulmonary Embolism ECG','blog-pulmonary-embolism-ecg.html','Pulmonary embolism on ECG: lungs and heart illustration with a 12-lead ECG printout and patient monitor'),
 'ea2d740e-image.png':('Heart Attack Location on ECG','blog-heart-attack-location-ecg-inferior-anterior.html','Heart attack location on ECG: heart model marking anterior and inferior wall areas, with an ECG trace'),
 'de8c2f96-image.png':('LVH RVH RBBB ECG','blog-lvh-rvh-rbbb-ecg-criteria.html','LVH, RVH and RBBB ECG criteria: anatomical heart model in front of an ECG trace'),
 'c6f2a713-image.png':('Atrial Flutter WPW Brugada ECG','blog-atrial-flutter-wpw-brugada-ecg.html','Atrial flutter, WPW and Brugada ECG patterns: anatomical heart model in front of an ECG rhythm strip')}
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
