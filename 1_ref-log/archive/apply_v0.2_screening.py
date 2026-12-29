# HISTORICAL - run once on 2026-11-30 to apply the v0.2 screening criteria.
# It refers to the file names in use then:
#   Test1/1_include.csv      -> now 1_ref-log/1_search_include.csv
#   Test1/2_excluded.csv     -> now 1_ref-log/2_search_excluded.csv
#   Test1/3_human_review.csv -> retired; its 5 E10 judgement calls were folded into the review table
#   Test1/4_final.csv        -> now 2_ref-selected/4_review.csv
# Kept for the record only; do not re-run against the current layout.
import csv,json,os,collections
T=os.path.expanduser('~/mnt/NAM-WG/NAMs-landscape-analysis/Test1/')
newids=set(json.load(open('newids.json')))
def load(f): return list(csv.DictReader(open(T+f,encoding='utf-8-sig')))
inc,exc,rev,fin=load('1_include.csv'),load('2_excluded.csv'),load('3_human_review.csv'),load('4_final.csv')
F=list(inc[0].keys())
pid=lambda r:r['identifier'].replace('PMID:','').strip()
ABS=['0025','0225','0357','0453','0716','0737','1036','1139','1166','1198','1422','1473','1493','1565','1622','1661','1681','1829','1491','1033','1840','1917','1956','2373','2529','2589','2597','2689','2705','2761','2979','1459','0529','0904','2287','2703','1408']
FT=['0425','0690','0927','1892','1960','1974','2052','2257','2493','2730','2816']
REV={'0687':'E10 unclear: CFD used to design the LNP mixing chip, plus a mathematical uptake model - is the uptake model a translation step?',
     '0763':'E10 unclear: finite-element model of nutrient/water flux benchmarked against human explants - characterisation of the system or a prediction?',
     '2803':'E10 unclear: device-level model of drug biotransformation under shear (Part II) - design tool or prediction of in vivo metabolism?',
     '2804':'E10 unclear: device-level model of drug biotransformation under shear (Part I) - design tool or prediction of in vivo metabolism?',
     '0822':'E10 unclear: CFD of the lymphatics-on-chip (full text); mAb absorption rank-ordering compared with clinical data but no model translation found'}
E10={'NAMWG-'+k:'E10 (AI pre-screen, title/abstract: in silico used only for device/culture design or characterisation, e.g. CFD/FEM flow, shear or oxygen; no in vivo/human prediction)' for k in ABS}
E10.update({'NAMWG-'+k:'E10 (AI pre-screen, PMC full text: abstract names no model; the only model in the full text is CFD/FEM of the device; no in vivo/human prediction)' for k in FT})
REV={'NAMWG-'+k:v for k,v in REV.items()}
blankcols=F[F.index('nam_category'):F.index('three_rs_impact')+1]
def base_comment(c): return c.split('; Auto-charted')[0]
new_inc,new_exc,new_rev,new_fin=[],[],list(rev),[]
removed=collections.Counter()
for r in exc:
    if pid(r) not in newids: removed['excluded '+r['exclusion_reason']]+=1; continue
    new_exc.append(r)
finmap={r['record_id']:r for r in fin}
for r in inc:
    if pid(r) not in newids: removed['include']+=1; continue
    k=r['record_id']
    if k in E10:
        x=dict(r); x.update(screening_decision='Exclude',exclusion_reason='E10',auto_flag=E10[k])
        for c in blankcols: x[c]=''
        x['contributor_comments']=base_comment(r['contributor_comments']); new_exc.append(x)
    elif k in REV:
        x=dict(r); x.update(screening_decision='Unclear',exclusion_reason='',auto_flag=REV[k]); new_rev.append(x)
    else:
        new_inc.append(r); new_fin.append(finmap[k])
assert len(new_fin)==len(new_inc)
order=lambda L: sorted(L,key=lambda r:-int(pid(r)))
for L in (new_exc,new_rev): L.sort(key=lambda r:r['record_id'])
for f,L in [('1_include.csv',new_inc),('2_excluded.csv',new_exc),('3_human_review.csv',new_rev),('4_final.csv',new_fin)]:
    w=csv.DictWriter(open(T+f,'w',newline='',encoding='utf-8-sig'),fieldnames=F); w.writeheader(); w.writerows(L)
print(removed); print('include',len(new_inc),'excluded',len(new_exc),'review',len(new_rev),'total',len(new_inc)+len(new_exc)+len(new_rev))
print(collections.Counter(r['exclusion_reason'] for r in new_exc))
