import re, os, io, glob, urllib.parse
from PIL import Image
R='/home/claude/site/'; BD=R+'image/Blogs Banners/'
U='/mnt/user-data/uploads/'
M={'ff24e3ce-image.png':('High Flow Nasal Cannula','blog-high-flow-nasal-cannula.html','Elderly patient in an ICU bed receiving high flow nasal cannula oxygen from a heated humidifier set to 37 degrees and 60 L/min, with a patient monitor behind'),
'573b94f1-image.png':('Kidney Failure Symptoms','blog-kidney-failure-symptoms.html','Person holding their lower back in pain beside a kidney illustration, a urine sample cup and a blood pressure cuff, for kidney failure symptoms'),
'68d6bf31-image.png':('Centrifuge Machine Price','blog-centrifuge-machine-price-india.html','Benchtop laboratory centrifuge with open lid, digital display at 4000 RPM and a rack of blood sample tubes, for centrifuge machine price in India'),
'1d6c2ca5-image.png':('Central Line Insertion','blog-central-line-insertion.html','Doctor in sterile gown, cap and gloves inserting a central venous catheter in the neck under sterile drapes, for central line insertion'),
'f1403533-image.png':('Dengue Test','blog-dengue-test.html','Gloved hand holding a blood sample tube labelled dengue test beside a rapid test card for NS1 antigen, IgM and IgG, for the dengue test'),
'2c27ff35-image.png':('Dark Circle Laser Treatment','blog-dark-circle-laser-treatment.html','Woman wearing protective eye shields while a doctor treats the under-eye area with a laser handpiece, for dark circle laser treatment'),
'aacd6b91-image.png':('Urine Analyzer Price','blog-urine-analyzer-price-india.html','Benchtop urine analyzer with a touchscreen showing test strip results beside a urine sample cup and reagent strips, for urine analyzer price in India'),
'41fac9bd-image.png':('Ureteral Stent','blog-ureteral-stent.html','Model of a double-J ureteral stent running from the kidney to the bladder, held with forceps by a gloved hand, for ureteral stent'),
'a48c065a-image.png':('Urea Creatinine Ratio','blog-urea-creatinine-ratio.html','Gloved hand holding a blood sample tube labelled urea creatinine ratio beside a kidney cross-section model, for urea creatinine ratio'),
'63988b1e-image.png':('HBsAg Test','blog-hbsag-test.html','Gloved hand holding a blood sample tube labelled HBsAg test beside a liver model, for the hepatitis B surface antigen test'),
'17eab438-image.png':('Laser Hair Removal at Home','blog-laser-hair-removal-at-home.html','Woman using a handheld at-home laser hair removal device on her leg, for laser hair removal at home')}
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
