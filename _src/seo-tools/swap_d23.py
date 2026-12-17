import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'68a0a1e0-image.png':('Digoxin ECG','blog-digoxin-effect-toxicity-ecg.html','Digoxin effect and toxicity on ECG: scooped ST segment of therapeutic effect beside an arrhythmia strip of digoxin toxicity, with a heart and digoxin vial'),
'debd03e1-image.png':('Pacemaker ECG','blog-pacemaker-ecg-paced-rhythm.html','Pacemaker ECG paced rhythm: implanted pacemaker with a lead into the heart, and an ECG strip with pacemaker spikes before each beat'),
'87a25178-image.png':('Dextrocardia ECG','blog-dextrocardia-ecg.html','Dextrocardia and ECG: heart on the right side of the chest, with a normal ECG compared to a dextrocardia ECG'),
'2977f816-image.png':('Hyperkalemia ECG','blog-hyperkalemia-ecg-changes.html','Hyperkalemia ECG changes in order: peaked T waves, widened QRS, loss of P wave and sine wave, with a potassium symbol and heart'),
'df24b3fc-image.png':('Epsilon Wave ARVC ECG','blog-epsilon-wave-arvc-ecg.html','Epsilon wave and ARVC on ECG: a small epsilon wave circled at the end of the QRS, beside a heart showing the right ventricle'),
'6d8781c0-image.png':('Long QT Torsades ECG','blog-long-qt-torsades-de-pointes-ecg.html','Long QT and torsades de pointes on ECG: a prolonged QT interval strip beside the twisting rhythm of torsades de pointes'),
'0629b8b5-image.png':('Osborn Wave ECG','blog-hypercalcemia-hypothermia-osborn-wave-ecg.html','Hypercalcemia, hypothermia and the Osborn wave on ECG: an ECG trace with a calcium symbol and a low-reading thermometer in snow'),
'948c0e42-image.png':('Junctional Rhythm ECG','blog-junctional-rhythm-ecg.html','Junctional rhythm on ECG: a heart with a magnified narrow-complex rhythm strip')}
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
