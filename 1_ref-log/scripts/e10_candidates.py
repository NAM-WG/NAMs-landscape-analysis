# Reads the review table at 2_ref-selected/4_review.csv (repository-relative).
# Renamed 2026-12-13: was Test1/4_final.csv.
import csv,json,re,os,sys,collections
pm=json.load(open('pm.json'))
rows=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2_ref-selected', '4_review.csv'),encoding='utf-8-sig')))
DESIGN=r'computational fluid dynamic|\bCFD\b|finite[- ]element|COMSOL|multiphysics|ANSYS|lattice Boltzmann|Navier|(simulat\w*|numerical\w*|modell?ed|modell?ing|computed|calculated)[^.]{0,60}\b(flow|shear|fluid dynamic|velocit\w*|pressure|hydrodynamic|oxygen|nutrient|mass transport|perfusion|strain|stretch|temperature|electric field)|\b(flow|shear|velocit\w*|pressure|hydrodynamic|oxygen|nutrient|mass transport|strain)[^.]{0,40}(simulat\w*|numerical|modell?ed|computational model)|digital twins? of (the|an|a|our)? ?(device|chip|MPS|microphysiological|platform|bioreactor|system|organ[- ]on)|(chip|device|bioreactor|platform|microwell|scaffold|channel|network) design|design (of|and) (the |a )?(device|chip|platform|bioreactor|microfluidic)|(simulation|computer|model)[- ](assisted|based|aided|guided) design|in silico design'
MODELWORD=r'model(l)?(ing|ed|s)?\b|simulat|in silico|computational|numerical|digital twin|mathematical|equation'
DRUGISH=r'\bdrugs?\b|nanoparticle|nanodrug|compound|penetrat|uptake|tumou?r growth|cell growth|proliferat|pharmacokinetic|\bdose|toxicit|metabolism|clearance|drug response|efficacy|kill|apoptos|signal(l)?ing|gene|protein|binding|receptor|IVIVE|PBPK|QSP|PK/?PD|predict\w*[^.]{0,40}(human|in vivo|clinical|patient)'
NOTDESIGN=r'simulated (gastric|intestinal|body|lung|colonic|digestive|saliva)\w* fluid'
def sentences(t): return re.split(r'(?<=[.;!?])\s+',t)
res={}
for r in rows:
    pid=r['identifier'][6:].strip(); d=pm.get(pid,{})
    t=f"{d.get('title','')}. {d.get('abstract','')}"
    t=re.sub(NOTDESIGN,' ',t,flags=re.I)
    if not re.search(DESIGN,t,re.I) and not re.search(DESIGN,' '.join(d.get('kw',[])),re.I): continue
    msents=[s for s in sentences(t) if re.search(MODELWORD,s,re.I)]
    design=[s for s in msents if re.search(DESIGN,s,re.I)]
    other=[s for s in msents if not re.search(DESIGN,s,re.I)]
    drug_in_design=[s for s in design if re.search(DRUGISH,s,re.I)]
    # non-design model sentences that really describe a model (not just 'model' meaning in vitro model)
    other_model=[s for s in other if re.search(r'mathematical|computational|in silico|simulat|numerical|equation|digital twin|PBPK|QSP|PK/?PD|IVIVE|agent[- ]based|machine learning',s,re.I)]
    if not design: continue
    if drug_in_design or other_model:
        dec='review'; why=('design model also covers drug/biology: '+drug_in_design[0][:160]) if drug_in_design else ('other model content: '+other_model[0][:160])
    else:
        dec='E10'; why='design-only model: '+design[0][:160]
    res[r['record_id']]=(dec,why,d.get('title','')[:100])
json.dump(res,open('e10_cands.json','w'))
print(collections.Counter(v[0] for v in res.values()))
for k,v in res.items(): print(k,v[0],'|',v[2],'|',v[1][:150])
