import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'5b87066a-image.png':('Acne Scar Treatment','blog-acne-scar-treatment.html','Woman with acne scars on her cheek and a before-and-after skin close-up, with microneedling, laser treatment, chemical peel and dermaroller shown for acne scar treatment'),
'a9bce48e-image.png':('Creatinine Normal Range','blog-creatinine-normal-range.html','Gloved hand holding a blood sample tube labelled creatinine beside an illustration of the kidneys, for creatinine normal range'),
'54e10688-image.png':('Cardiac Arrest vs Heart Attack','blog-cardiac-arrest-vs-heart-attack.html','Rescuer giving CPR with an AED beside a collapsed man, next to a man clutching his chest and a blocked artery, comparing cardiac arrest and heart attack'),
'79756e29-image.png':('ELISA Test','blog-elisa-test.html','Gloved hand pipetting blue liquid into a 96-well ELISA plate in a laboratory, for the ELISA test'),
'5a27dbaf-image.png':('Oxygen Concentrator Price','blog-oxygen-concentrator-price-india.html','Elderly man using a nasal cannula connected to a home oxygen concentrator with a flow meter and humidifier bottle, for oxygen concentrator price in India'),
'19e00f7f-image.png':('Surgical Instruments Names','blog-surgical-instruments-names-uses.html','Surgeon holding forceps in an operation theatre beside a tray of scissors, forceps and clamps, for surgical instruments names and uses')}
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
