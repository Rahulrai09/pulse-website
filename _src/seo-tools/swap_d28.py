import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'d0584453-image.png':('Holter Monitor Test','blog-holter-monitor-test.html','Man lying in a hospital bed wearing a Holter monitor with chest electrodes and a belt recorder, with an ECG trace, for the Holter monitor test'),
'756ad043-image.png':('Microscope Price','blog-microscope-price-india.html','White binocular laboratory microscope with objective lenses on a lab bench, for microscope price in India'),
'3c2cf805-image.png':('Pulse Oximeter Price','blog-pulse-oximeter-price-india.html','Fingertip pulse oximeter on a finger showing SpO2 98% and pulse rate 72, for pulse oximeter price in India'),
'd4db44e0-image.png':('Nebulizer Machine Price','blog-nebulizer-machine-price-india.html','Child breathing medicine mist through a nebulizer mask connected to a compressor nebulizer machine, for nebulizer machine price in India'),
'e58484ef-image.png':('Open Pores Treatment','blog-open-pores-treatment.html','Woman checking enlarged open pores on her cheek with a magnifying glass, with skincare products and a pore diagram'),
'a4d36ade-image.png':('TMT Test Price','blog-tmt-test-price-india.html','Man walking on a treadmill with ECG electrodes and a blood pressure cuff while a doctor watches the monitor, for TMT test price in India')}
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
