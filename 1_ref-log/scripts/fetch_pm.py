# Reads the review table at 2_ref-selected/4_review.csv (repository-relative).
# Renamed 2026-12-13: was Test1/4_final.csv.
import csv,time,urllib.request,urllib.parse,os
rows=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2_ref-selected', '4_review.csv'),encoding='utf-8-sig')))
ids=[r['identifier'].replace('PMID:','').strip() for r in rows]
for i in range(0,len(ids),200):
    fn=f'pm/b{i:05d}.xml'
    if os.path.exists(fn) and os.path.getsize(fn)>1000: continue
    data=urllib.parse.urlencode({'db':'pubmed','id':','.join(ids[i:i+200]),'retmode':'xml'}).encode()
    for t in range(3):
        try:
            x=urllib.request.urlopen('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',data,timeout=60).read()
            open(fn,'wb').write(x);break
        except Exception as e: print(e);time.sleep(3)
    time.sleep(0.5)
print('done')
