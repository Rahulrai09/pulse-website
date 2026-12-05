import re,sys
def fl(t):
    t=re.sub(r'<table.*?</table>',' ',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'&[a-z]+;',' ',t)
    w=re.findall(r"[A-Za-z]+",t); sen=max(1,len(re.findall(r'[.!?:](\s|$)',t)))
    syl=sum(max(1,len(re.findall(r'[aeiouy]+',x.lower()))-(1 if x.lower().endswith('e') and len(x)>3 else 0)) for x in w)
    return round(206.835-1.015*len(w)/sen-84.6*syl/max(1,len(w)),1), len(w)
ns={'GUIDES':[], 'S':'', 'table':lambda h,r:'<table></table>', 'A':lambda h,t:t, 'rel':lambda *a:None}
exec(open(sys.argv[1]).read(),ns); g=ns['GUIDES'][0]
for sec in re.split(r'<h2[^>]*>',g['body']): print(fl(sec), re.sub('<[^>]+>','',sec).strip()[:50])
print('snippet',fl(g['snippet']))
for q,a in g['faqs']: print(fl(a),q)
