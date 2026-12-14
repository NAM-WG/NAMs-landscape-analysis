import json,os,time,urllib.request,urllib.parse,xml.etree.ElementTree as ET,sys
pm=json.load(open('pm.json'))
pairs=[(k,v['pmc'].replace('PMC','')) for k,v in pm.items() if v['pmc']]
todo=[p for p in pairs if not os.path.exists(f'pmc/{p[0]}.txt')]
start=time.time()
for i in range(0,len(todo),40):
    if time.time()-start>160: break
    b=todo[i:i+40]
    data=urllib.parse.urlencode({'db':'pmc','id':','.join(x[1] for x in b),'retmode':'xml'}).encode()
    try: x=urllib.request.urlopen('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',data,timeout=90).read()
    except Exception as e: print('err',e); time.sleep(3); continue
    root=ET.fromstring(x)
    m={v:k for k,v in b}
    for art in root.iter('article'):
        pid=None
        for aid in art.iter('article-id'):
            if aid.get('pub-id-type') in ('pmc','pmcid','pmcaid'): pid=aid.text.replace('PMC','')
            if aid.get('pub-id-type')=='pmid' and aid.text in pm: pmid=aid.text
        k=m.get(pid)
        if not k: continue
        body=art.find('body')
        secs=[]
        if body is not None:
            for el in body.iter():
                if el.tag in ('p','title'):
                    secs.append(''.join(el.itertext()))
        # methods/back matter: data availability
        back=art.find('back')
        btxt=' '.join(''.join(e.itertext()) for e in back.iter() if e.tag in ('p','title')) if back is not None else ''
        # strip ref list text from back
        open(f'pmc/{k}.txt','w').write('\n'.join(secs)+'\n#BACK#\n'+btxt[:20000])
    for k,_ in b:
        if not os.path.exists(f'pmc/{k}.txt'): open(f'pmc/{k}.txt','w').write('')
    time.sleep(0.4)
done=sum(1 for p in pairs if os.path.exists(f'pmc/{p[0]}.txt'))
print('done',done,'of',len(pairs))
