# Reads the review table at 2_ref-selected/4_review.csv (repository-relative).
# Renamed 2026-12-13: was Test1/4_final.csv.
import csv,json,re,os,collections,sys
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2_ref-selected', '4_review.csv')
rows=list(csv.DictReader(open(SRC,encoding='utf-8-sig')))
FIELDS=list(rows[0].keys())
pm=json.load(open('pm.json'))
def ft(pmid):
    p=f'pmc/{pmid}.txt'
    if os.path.exists(p):
        t=open(p).read()
        if len(t)>5000:
            body,_,back=t.partition('#BACK#')
            return body,back
    return None,None
def any_(pats,t): return any(re.search(p,t,re.I) for p in pats)
def cnt(p,t): return len(re.findall(p,t,re.I))
def join(xs):
    seen=[]
    for x in xs:
        if x and x not in seen: seen.append(x)
    return '; '.join(seen)
INVITRO=[
 ('Organ-on-chip',[r'organs?[- ]on[- ](a[- ])?chips?',r'organ[- ]chips?',r'\b\w+[- ]on[- ]a[- ]chip',r'microfluidic (device|chip|platform|culture)',r'tissue[- ]chips?']),
 ('Microphysiological system (MPS)',[r'microphysiolog',r'\bMPS\b',r'multi-?organ (system|platform|device)',r'body[- ]on[- ]a[- ]chip']),
 ('Organoid',[r'organoid',r'tubuloid',r'enteroid',r'colonoid',r'tumoroid',r'assembloid']),
 ('Spheroid/3D culture',[r'spheroid',r'\b3D\b',r'three[- ]dimensional',r'microtissue',r'micro-tissue',r'bioprint',r'hydrogel',r'scaffold',r'organotypic',r'air[- ]liquid interface',r'precision[- ]cut',r'\bPCLS\b',r'reconstructed (human )?(epidermis|skin|tissue)']),
 ('Standard 2D/primary cells',[r'\b2D\b',r'two[- ]dimensional',r'monolayer',r'transwell']),
]
INSILICO=[
 ('QSP',[r'quantitative systems pharmacolog',r'\bQSP\b',r'systems pharmacolog']),
 ('QST',[r'quantitative systems toxicolog',r'\bQST\b',r'DILIsym',r'systems toxicolog']),
 ('PBPK',[r'physiologically[- ]based (pharmaco|bio|toxico)?kinetic',r'\bPBPK\b',r'\bPBBK\b',r'\bPBTK\b',r'Simcyp',r'GastroPlus',r'PK-Sim']),
 ('PK/PD',[r'\bPK/?PD\b',r'pharmacokinetic[- /]pharmacodynamic',r'PK[- ]PD',r'pharmacodynamic model',r'pharmacokinetic model',r'exposure[- ]response model',r'\bEmax\b',r'compartment(al)? model']),
 ('Hybrid ML-mechanistic',[r'(machine learning|neural network|deep learning)[^.]{0,120}(mechanistic|PBPK|QSP|ODE|differential equation)',r'(mechanistic|PBPK|QSP|differential equation)[^.]{0,120}(machine learning|neural network|deep learning)',r'physics[- ]informed',r'hybrid (mechanistic|modeling|modelling)']),
 ('ML/AI',[r'machine learning',r'deep learning',r'neural network',r'artificial intelligence',r'random forest',r'support vector',r'\bXGBoost\b',r'convolutional']),
 ('QSAR',[r'\bQSAR\b',r'quantitative structure[- ]activity']),
 ('Other in silico',[r'mathematical model',r'computational model',r'in silico',r'agent[- ]based',r'finite[- ]element',r'computational fluid dynamic',r'\bCFD\b',r'(ordinary|partial) differential equation',r'\bODEs?\b',r'reaction[- ]diffusion',r'mechanistic model',r'kinetic model',r'simulation',r'multiscale model',r'network model',r'constraint[- ]based',r'flux balance',r'genome[- ]scale metabolic',r'model(l)?ing (framework|approach)',r'computational (framework|approach|study)']),
]
ORGANS=[('Liver',r'\bliver|hepat'),('Kidney',r'kidney|renal|nephr|tubuloid|proximal tubule|glomerul'),('Heart',r'\bheart\b|cardi(ac|o)|myocard'),
 ('Lung',r'\blung|pulmonar|airway|alveol|bronch|respirator'),('Intestine',r'intestin|\bgut\b|colon|enteroid|colonoid|bowel|duoden|jejun|ile(um|al)|caco-?2|colorectal'),
 ('Brain/CNS',r'\bbrain|cerebr|neur(on|al|o)|\bCNS\b|glio|cortical|blood[- ]brain'),('Skin',r'\bskin\b|epiderm|dermal|keratinocyte|melanoma'),
 ('Vasculature',r'vascul|endotheli|vessel|angiogen'),('Bone/marrow',r'\bbone\b|osteo|marrow|hematopoie|cartilage|chondr'),('Pancreas',r'pancrea|islet'),
 ('Breast',r'breast|mammary'),('Stomach',r'gastric|stomach'),('Eye',r'retin|cornea|ocular|\beye\b'),('Muscle',r'skeletal muscle|myotube|muscle tissue'),
 ('Reproductive',r'ovar|uter|endometri|testi(s|cular)|placent|prostat|cervical'),('Adipose',r'adipo'),('Blood/immune',r'\bblood\b(?![- ]brain)|immune cell|lymph|T[- ]cell|macrophage|PBMC')]
TUMOR=r'tumou?r|cancer|carcinom|oncolog|neoplas|glioblastom|sarcom|melanom|leukemi|lymphom|metasta'
TA=[('Oncology',TUMOR),
 ('Infectious disease',r'infect|viral|virus|SARS|COVID|bacteri|antibiot|antimicrob|tuberculos|malari|parasit|fung|HIV|hepatitis [BC]|influenza|pathogens?\b|pathogenic (bacteria|microb|fung|vir)'),
 ('I&I',r'inflammat|autoimmun|immun(e|o)[- ]mediated|rheumat|arthritis|psoria|atopic|asthma|\bIBD\b|crohn|colitis|fibros|lupus|sepsis|cytokine release'),
 ('Neuroscience',r'alzheimer|parkinson|neurodegen|epilep|seizure|neuropath|amyotroph|\bALS\b|huntington|autism|schizophren|depress|neurotox|multiple sclerosis|stroke|migraine|\bpain\b'),
 ('Metabolic',r'diabet|obes|NAFLD|MASLD|NASH|MASH|steatosis|steatohep|metabolic syndrome|insulin resist|dyslipid|hyperglyc'),
 ('Cardiovascular',r'cardiovascular|cardiotox|arrhythm|heart failure|hypertens|atheroscl|cardiomyopath|thromb|QT prolong|torsade'),
 ('Rare disease',r'rare disease|orphan|cystic fibrosis|fabry|duchenne|muscular dystrophy|polycystic|gaucher|pompe|spinal muscular|rett|fragile X|sickle cell|hemophilia|inborn error|lysosomal storage|niemann|mitochondrial disease|\bDMD\b')]
AGNOSTIC=r'drug[- ]induced liver injury|\bDILI\b|hepatotox|cardiotox|nephrotox|neurotox|toxicity|clearance|drug[- ]drug interaction|\bDDI\b|metabolism|absorption|permeab|ADME|pharmacokinetic|bioavailab|IVIVE|safety assessment'
MOD=[('ADC',r'antibody[- ]drug conjugate|\bADCs?\b'),
 ('Cell/gene therapy',r'CAR[- ]?T\b|CAR[- ]?NK|cell therap|gene therap|oncolytic vir|engineered T cells|TCR[- ]T\b'),
 ('Oligonucleotide',r'siRNA|antisense|oligonucleotide|\bASOs?\b|mRNA[- ](LNP|lipid nanoparticle|vaccine|therap)'),
 ('Biologic (mAb/protein)',r'monoclonal antibod|\bmAbs?\b|bispecific|checkpoint inhibitor|\b\w+(zu|xi|u|mo)mab\b|recombinant (human )?protein|fusion protein|biologics?\b'),
 ('Peptide',r'\bpeptides? (drug|therap)|therapeutic peptide|peptide[- ]based (drug|therap)|cyclic peptide|GLP-1'),
 ('Small molecule',r'small[- ]molecule|kinase inhibitor|chemotherap|cisplatin|doxorubicin|paclitaxel|gemcitabine|5-fluorouracil|\b5-FU\b|acetaminophen|paracetamol|diclofenac|troglitazone|tolcapone|midazolam|caffeine|metformin|tamoxifen|oxaliplatin|irinotecan|temozolomide|sorafenib|imatinib|erlotinib|gefitinib|osimertinib|olaparib|rifampi|ketoconazole|amiodarone|verapamil|digoxin|atorvastatin|\b\w+tinib\b|\b\w+platin\b|\b\w+conazole\b|\b\w+floxacin\b|\b\w+parib\b|\b\w+ciclib\b|\b\w+rubicin\b|\b\w+taxel\b|\b\w+mycin\b')]
SMALLMOL_MESH=r'Antineoplastic Agents|Enzyme Inhibitors|Protein Kinase Inhibitors|Anti-Bacterial Agents|Antiviral Agents|Analgesics|Pharmaceutical Preparations|Antifungal|Anti-Inflammatory Agents, Non-Steroidal|Cytochrome P-450 Enzyme Inhibitors|Hypoglycemic Agents|Anticonvulsants|Cardiovascular Agents|Antimalarials|Antitubercular'
VENDORS=[('Emulate',r'\bEmulate\b|Chip-S1|Zo[eë] culture module'),('CN Bio',r'CN[- ]?Bio|PhysioMimix|LC12 |Liverchip'),('Mimetas',r'Mimetas|MIMETAS|OrganoPlate'),
 ('InSphero',r'InSphero|GravityPLUS|GravityTRAP|Akura'),('TissUse',r'TissUse|HUMIMIC|Multi-Organ-Chip'),
 ('Other',r'Hesperos|AIM Biotech|Nortis|MatTek|EpiDerm|EpiAirway|EpiAlveolar|EpiIntestinal|Epithelix|MucilAir|SmallAir|EpiSkin|SkinEthic|PREDICT96|AxoSim|Vivoflow|CellASIC|Kirkstall|Quasi Vivo|SynVivo|BiomimX|Dynamic42|React4life|Organovo|AlveoliX|Hurel|HepatoPac|BiOND|Cherry Biotech')]
CUSTOM=r'soft lithograph|PDMS|polydimethylsiloxane|were fabricated|was fabricated|custom[- ](made|built|designed)|in[- ]house (designed|fabricated|built|developed)|3D[- ]printed (device|chip|mold)|micromill|laser[- ]cut'
N2W={'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'eleven':11,'twelve':12,'fifteen':15,'twenty':20,'thirty':30}
def ncomp(t):
    best=None
    for m in re.finditer(r'\b(\d{1,5}|'+'|'.join(N2W)+r')\s+(?:[\w-]+\s+){0,2}?(compounds|drugs|chemicals|test (?:compounds|articles|substances)|reference (?:compounds|drugs)|pharmaceuticals|inhibitors|anticancer agents|antibiotics|chemotherapeutics|drug candidates)\b',t,re.I):
        g=m.group(1).lower();n=N2W.get(g) or int(g)
        if 2<=n<=100000 and not re.search(r'patients|mice|cell lines|donors|days|hours|genes|concentrations|doses',m.group(0),re.I):
            best=max(best or 0,n)
    return best
def cou_cat(t):
    s=collections.Counter()
    s['PK/exposure']+=cnt(r'pharmacokinetic|\bPK\b|clearance|absorption|permeab|bioavailab|hepatic metabolism|drug metabolism|exposure|tissue distribution|transporter|drug[- ]drug interaction|\bDDI\b|IVIVE|\bAUC\b|plasma concentration|Cmax|half-life|ADME|first[- ]pass|penetration',t)*1.2
    s['Safety - acute']+=cnt(r'toxicit|cytotox|hepatotox|cardiotox|nephrotox|neurotox|\bDILI\b|drug[- ]induced|adverse|safety|arrhythm|\bQT\b|injury|irritat|sensiti[sz]ation|genotox',t)
    s['Efficacy']+=cnt(r'efficac|drug (response|sensitiv|screen)|treatment response|anti-?tumou?r|tumou?r (growth|regression|response|killing|inhibition)|antiviral|antibacterial|therapeutic (effect|response)|inhibit(ed|s) (growth|proliferation|replication)|chemosensitiv|resistan|cell kill|potency|IC50',t)
    s['Dose selection']+=cnt(r'dose selection|dosing regimen|dose optimi|first[- ]in[- ]human dose|starting dose|precision dosing|dosing schedule|recommended dose|dose (prediction|finding|regimen)',t)*2.5
    s['Target/mechanism']+=cnt(r'mechanism|signal(l)?ing|pathway|target (identification|validation|engagement)|mode of action|regulatory network',t)*0.6
    if s and max(s.values())>=1:
        c,v=s.most_common(1)[0]
        if c=='Safety - acute' and re.search(r'chronic|repeat(ed)?[- ]dos|long[- ]term|\b(1[4-9]|[2-9]\d)[- ]day|weeks|fibros|steatosis|cumulative',t,re.I): c='Safety - chronic'
        return c
    return 'Other'
def cou_stmt(cat,t,org,plat,models):
    o=org.split('; ')[0] if org else ''
    orgtxt='' if o in('','Not organ-specific') else ('multi-organ ' if o=='Multi-organ' else (o.lower() if o in('Tumor','Vasculature','Skin','Muscle') else o)+' ')
    p=plat or 'in vitro system'
    m=(' with '+'/'.join(models)+' model') if models else ''
    if cat=='PK/exposure':
        what='drug clearance/metabolism' if re.search(r'clearance|metabol',t,re.I) else ('absorption/permeability' if re.search(r'absorption|permeab|bioavailab',t,re.I) else 'drug exposure/disposition')
        return f'predict {what} from {orgtxt}{p} data{m}'
    if cat.startswith('Safety'):
        tox=('drug-induced liver injury' if re.search(r'hepatotox|DILI|liver injury',t,re.I) else 'cardiotoxicity' if re.search(r'cardiotox|arrhythm|\bQT\b',t,re.I) else 'nephrotoxicity' if re.search(r'nephrotox',t,re.I) else 'neurotoxicity' if re.search(r'neurotox',t,re.I) else 'toxicity')
        return f'assess {tox} using {orgtxt}{p}{m}'
    if cat=='Efficacy':
        tgt='anti-tumor' if re.search(TUMOR,t,re.I) else ('antimicrobial/antiviral' if re.search(r'infect|virus|viral|bacteri',t,re.I) else 'therapeutic')
        return f'characterize/predict {tgt} drug response in {orgtxt}{p}{m}'
    if cat=='Dose selection':
        return f'inform dose/regimen selection from {orgtxt}{p} data{m}'
    if cat=='Target/mechanism':
        return f'elucidate disease/drug mechanism in {orgtxt}{p}{m}'
    if cat=='Policy/Framework':
        return 'regulatory/adoption framework for NAMs'
    if re.search(r'platform|device|fabricat|develop(ed|ment) of|novel (method|system)',t,re.I):
        return f'platform/method development - {orgtxt}{p}{m}'
    return f'disease/physiology modelling - {orgtxt}{p}{m}'
PLAT=[('organ-on-chip',r'organs?[- ]on[- ]a?[- ]?chips?|organ[- ]chips?|on[- ]a[- ]chip'),('microphysiological system',r'microphysiolog'),('microfluidic culture',r'microfluidic'),('organoids',r'organoids?|tubuloids?|enteroids?|colonoids?|tumoroids?'),
 ('spheroids',r'spheroids?'),('bioprinted tissue',r'bioprint'),('precision-cut slices',r'precision[- ]cut'),('air-liquid interface culture',r'air[- ]liquid interface'),('3D co-culture',r'3D co-?cultur'),('hydrogel/scaffold 3D culture',r'hydrogel|scaffold'),('3D culture',r'\b3D\b|three[- ]dimensional'),('patient-derived cells',r'patient[- ]derived'),('2D monolayer',r'\b2D\b|monolayer')]
CELLS=[('iPSC-derived cells',r'iPSC|induced pluripotent'),('hESC-derived',r'embryonic stem'),('primary human hepatocytes',r'primary human hepatocytes|\bPHH\b'),('HepG2',r'HepG2'),('HepaRG',r'HepaRG'),('Caco-2',r'Caco-?2'),
 ('cardiomyocytes',r'cardiomyocyte'),('endothelial cells',r'endothelial cells|HUVEC'),('fibroblasts',r'fibroblast'),('macrophages',r'macrophage'),('T cells',r'T[- ]cells?\b'),('PBMCs',r'PBMC'),('neurons',r'neurons?\b'),('astrocytes',r'astrocyte'),
 ('MCF-7',r'MCF-?7'),('MDA-MB-231',r'MDA-MB-231'),('HCT116',r'HCT-?116'),('A549',r'A549'),('U87',r'U-?87'),('keratinocytes',r'keratinocyte'),('epithelial cells',r'epithelial cells'),('patient-derived tumor cells',r'patient[- ]derived (tumou?r|cancer)'),('mesenchymal stromal/stem cells',r'mesenchymal')]
READS=[('viability',r'viabilit'),('imaging',r'imaging|microscop'),('transcriptomics',r'RNA-?seq|transcriptom|single[- ]cell'),('proteomics',r'proteom'),('metabolomics',r'metabolom'),('TEER/barrier',r'TEER|barrier'),
 ('drug concentrations',r'concentration[- ]time|LC-MS|mass spectrometry|drug concentration'),('cytokines',r'cytokine'),('electrophysiology',r'electrophysiolog|\bMEA\b|field potential|calcium transient|action potential'),('growth kinetics',r'growth (curve|kinetic|rate)'),('oxygen/nutrient gradients',r'oxygen|hypoxi|nutrient')]
MODELS=[('PBPK',r'PBPK|physiologically[- ]based'),('QSP',r'\bQSP\b|systems pharmacolog'),('QST',r'\bQST\b|DILIsym'),('PK/PD',r'PK/?PD|pharmacokinetic[- /]pharmacodynamic'),('agent-based',r'agent[- ]based'),('ODE',r'\bODEs?\b|ordinary differential'),('PDE/reaction-diffusion',r'partial differential|reaction[- ]diffusion'),
 ('finite-element',r'finite[- ]element'),('CFD',r'computational fluid dynamic|\bCFD\b'),('IVIVE',r'IVIVE|in vitro[- ](to[- ])?in vivo extrapolation'),('ML',r'machine learning|deep learning|neural network'),('QSAR',r'QSAR'),('genome-scale metabolic',r'genome[- ]scale|flux balance|constraint[- ]based'),('mathematical model',r'mathematical model'),('computational model',r'computational model')]
def extract(r):
    pmid=r['identifier'].replace('PMID:','').strip()
    d=pm.get(pmid,{})
    title=d.get('title',r['title']); ab=d.get('abstract',''); kw=' '.join(d.get('kw',[]))
    mesh=d.get('mesh',[]); chem=d.get('chem',[]); M=' | '.join(mesh+chem)
    TA_=f'{title} {ab} {kw}'
    TA_=re.sub(r'(lenti|retro|adeno)[- ]?vir\w*|adeno-associated virus|\bAAV\w*|viral vectors?|viral transduc\w*|virus-mediated',' vector ',TA_,flags=re.I)
    body,back=ft(pmid); F=body or ''
    out={}; primary=r['article_type']=='Primary research'
    iv=[n for n,ps in INVITRO if any_(ps,TA_)]
    if re.search(r'Organoids',M) and 'Organoid' not in iv: iv.append('Organoid')
    if re.search(r'Spheroids, Cellular|Cell Culture Techniques, Three Dimensional',M) and 'Spheroid/3D culture' not in iv: iv.append('Spheroid/3D culture')
    if re.search(r'Lab-On-A-Chip|Microphysiological',M) and not set(iv)&{'Organ-on-chip','Microphysiological system (MPS)'}: iv.append('Organ-on-chip')
    if not iv: iv=['Other in vitro']
    isl=[n for n,ps in INSILICO if any_(ps,TA_)]; src_is='TA'
    if 'Hybrid ML-mechanistic' in isl and 'ML/AI' in isl: isl.remove('ML/AI')
    if len(isl)>1 and 'Other in silico' in isl: isl.remove('Other in silico')
    if not isl and F:
        fs=[n for n,ps in INSILICO if n not in('Other in silico','Hybrid ML-mechanistic') and cnt('|'.join(ps),F)>=3]
        if not fs and cnt(r'mathematical model|computational model|agent[- ]based|finite[- ]element|computational fluid dynamic|differential equation|in silico model|mechanistic model|kinetic model',F)>=3: fs=['Other in silico']
        if fs: isl=fs; src_is='FT'
    if not isl and re.search(r'Models, Biological|Computer Simulation|Models, Theoretical',M): isl=['Other in silico']; src_is='MeSH'
    if not primary and not isl and re.search(r'regulat|policy|roadmap|guidance',TA_,re.I): cat='Policy/Framework'
    elif isl: cat='Hybrid (in vitro + in silico)'
    else: cat='In vitro'
    out['nam_category']=cat; out['nam_sub_category']=join(iv+isl)
    orgs=[o for o,p in ORGANS if re.search(p,title,re.I)]
    if not orgs: orgs=[o for o,p in ORGANS if cnt(p,ab)>=2]
    if not orgs: orgs=[o for o,p in ORGANS if re.search(p,ab+' '+kw,re.I)]
    if not orgs and F:
        c=collections.Counter({o:cnt(p,F) for o,p in ORGANS}); orgs=[o for o,v in c.most_common(2) if v>=10]
    tumor=bool(re.search(TUMOR,title+' '+ab,re.I))
    if re.search(r'multi[- ]?organ|body[- ]on[- ]a?[- ]?chip|multiple organs|inter-?organ|organ[- ]organ|gut[- ]liver|liver[- ]kidney|\w+-\w+ axis',TA_,re.I) or len(orgs)>=4: org='Multi-organ'
    else: org=join(orgs[:3]+(['Tumor'] if tumor else []))
    out['organ_system']=org or 'Not organ-specific'
    pt=[l for l,p in PLAT if re.search(p,TA_,re.I)]
    if '3D culture' in pt and len(pt)>1: pt.remove('3D culture')
    ce=[l for l,p in CELLS if re.search(p,TA_,re.I)]
    rd=[l for l,p in READS if re.search(p,TA_,re.I)]
    mt=[l for l,p in MODELS if re.search(p,TA_)]
    parts=[]
    if pt: parts.append('Platform: '+', '.join(pt))
    if ce: parts.append('Cells: '+', '.join(ce[:6]))
    if rd: parts.append('Readouts: '+', '.join(rd))
    if mt: parts.append('Model: '+', '.join(mt))
    elif src_is=='FT': parts.append('Model: '+'/'.join(isl)+' (full text only)')
    elif src_is=='MeSH': parts.append('Model: MeSH indexing only')
    out['system_details']=' | '.join(parts)
    V=[n for n,p in VENDORS if re.search(p,TA_+' '+F)]
    chipish=re.search(r'chip|microfluid|microphysiolog|\bMPS\b|perfus',TA_,re.I)
    if not V and F and re.search(CUSTOM,F,re.I) and chipish: V=['Academic/custom']
    if not V and F and chipish: V=['Not reported']
    out['platform_vendor']=join(V)
    tas=[n for n,p in TA if re.search(p,title+' '+ab+' '+kw,re.I)]
    if 'I&I' in tas and 'Infectious disease' in tas and not re.search(r'autoimmun|rheumat|arthritis|psoria|IBD|crohn|colitis|asthma|fibros|lupus',TA_,re.I): tas.remove('I&I')
    if not tas and re.search(AGNOSTIC,TA_,re.I): tas=['Agnostic']
    if not tas and F:
        c=collections.Counter({n:cnt(p,F) for n,p in TA}); tas=[n for n,v in c.most_common(1) if v>=15]
    if not tas: tas=['Other'] if re.search(r'disease|disorder|syndrome|patholog',TA_,re.I) else ['Agnostic']
    out['therapeutic_area']=join(tas)
    mods=[n for n,p in MOD if re.search(p,TA_,re.I)]
    if not mods and re.search(SMALLMOL_MESH,M): mods=['Small molecule']
    if 'Biologic (mAb/protein)' in mods and 'ADC' in mods: mods.remove('Biologic (mAb/protein)')
    if not mods and F:
        c=collections.Counter({n:cnt(p,F) for n,p in MOD}); mods=[n for n,v in c.most_common(1) if v>=8]
    if not mods and re.search(r'nanoparticle|liposom|exosome|extracellular vesicle|nanomedicine',TA_,re.I): mods=['Other']
    if not mods and re.search(r'\b(drugs?|compounds?|chemotherapeutics?|pharmaceuticals?)\b',TA_,re.I) and re.search(r'drug (screen|test|response|candidate|discovery|efficacy|toxicity|metabolism|clearance)|compounds? (screen|test)|anti\w+ drugs?|treated with|pharmacokinetic|toxicity',TA_,re.I): mods=['Small molecule']
    out['drug_modality']=join(mods)
    n=ncomp(TA_) or (ncomp(F) if F else None)
    if not n:
        DRUG=r'\b(cisplatin|carboplatin|oxaliplatin|doxorubicin|epirubicin|daunorubicin|paclitaxel|docetaxel|gemcitabine|5-fluorouracil|5-FU|acetaminophen|paracetamol|APAP|diclofenac|troglitazone|tolcapone|midazolam|caffeine|metformin|tamoxifen|irinotecan|SN-38|temozolomide|etoposide|vincristine|vinblastine|methotrexate|cyclophosphamide|ifosfamide|cytarabine|bortezomib|dexamethasone|prednisolone|ibuprofen|amiodarone|verapamil|digoxin|dofetilide|E-4031|terfenadine|cisapride|quinidine|atorvastatin|simvastatin|rosuvastatin|ketoconazole|itraconazole|fluconazole|rifampicin|rifampin|isoniazid|remdesivir|nirmatrelvir|ritonavir|valproate|valproic acid|amitriptyline|chlorpromazine|nefazodone|bosentan|fialuridine|trovafloxacin|levofloxacin|ciprofloxacin|vancomycin|gentamicin|tobramycin|colistin|amphotericin|nicotine|ethanol|cyclosporin[e]?|tacrolimus|sirolimus|rapamycin|everolimus|trametinib|dabrafenib|vemurafenib|\w+tinib|\w+ciclib|\w+parib|\w+lisib|\w+mab)\b'
        names={m.group(1).lower() for m in re.finditer(DRUG,title+' '+ab,re.I)}
        if names: n=len(names)
    out['n_compounds']=str(n) if n else ''
    tm=[]
    if re.search(r'IVIVE|in vitro[- ](to[- ])?in vivo extrapolat|in vitro[- ]in vivo (extrapolat|correlat)|scaled? (up )?to (in vivo|human)|scaling factor',TA_,re.I): tm.append('IVIVE')
    if 'PBPK' in isl: tm.append('PBPK-linked exposure')
    if 'QSP' in isl or 'QST' in isl: tm.append('QSP/QST calibration')
    if 'PK/PD' in isl: tm.append('PK/PD linkage')
    if set(isl)&{'ML/AI','Hybrid ML-mechanistic','QSAR'} or re.search(r'regression model|statistical model',TA_,re.I): tm.append('ML/statistical')
    if re.search(r'allometr|physiological(ly)? scal|functional(ly)? scal|scaled to physiolog',TA_,re.I): tm.insert(0,'Direct/physiological scaling')
    if not tm and cat=='Hybrid (in vitro + in silico)':
        tm=['IVIVE'] if (F and re.search(r'IVIVE|in vitro[- ]to[- ]in vivo extrapolation',F)) else ['Other']
    out['translation_method']=join(tm)
    C=TA_+' '+F
    cr=[]
    def hit(p,need=2):
        return bool(re.search(p,TA_,re.I)) or (len(re.findall(p,F,re.I))>=need if F else False)
    PCL=r'(compar\w*|agree\w*|consistent|in accordance|correlat\w*|concordan\w*|validat\w* (against|with|using))[^.]{0,70}(clinical (data|observations?|outcomes?|responses?|trials? data|pharmacokinetic|exposure|PK|results)|patients?\'? (data|responses?|outcomes?)|observed (human|clinical|in patients)|human (in vivo|pharmacokinetic|plasma) data)'
    PAN=r'(compar\w*|agree\w*|consistent|in accordance|correlat\w*|concordan\w*|validat\w* (against|with|in|using))[^.]{0,70}(in vivo (data|results|findings|experiments|observations|studies|model)|animal (data|studies|models?)|mouse (data|model|studies)|xenograft|rat (data|studies))'
    if hit(PCL): cr.append('Compared with clinical data')
    if hit(PAN) or re.search(r'xenograft|in vivo (experiment|study|studies|validation)',TA_,re.I): cr.append('Compared with in vivo animal data')
    if hit(r'(compar\w*|versus|vs\.?|than)[^.]{0,60}(2D|two[- ]dimensional|monolayer|conventional (culture|model)|static (culture|condition))'): cr.append('Compared with other in vitro data')
    if re.search(r'cross[- ]validat|leave[- ]one[- ]out|external validation|hold[- ]?out (set|data)',C,re.I): cr.append('Internal/cross-validation only')
    if re.search(r'sensitivity analys|uncertainty (analys|quantif)|Monte Carlo|bootstrap|identifiab|profile likelihood|Sobol|virtual population',C,re.I): cr.append('Uncertainty/sensitivity analysis')
    if re.search(r'V&V ?40|VV40|ICH M15|credibility (assessment|framework)|model credibility',C,re.I): cr.append('Formal credibility framework')
    if re.search(r'regulatory (acceptance|submission|approval)|accepted by (the )?(FDA|EMA)|FDA[- ](qualified|accepted)|ISTAND',TA_,re.I): cr.append('Regulatory acceptance')
    if not cr and F: cr=['Not reported']
    out['credibility']=join(cr)
    bm=[]
    if re.search(r'average fold error|\bAAFE\b|\bAFE\b|geometric mean fold error|\bGMFE\b',C): bm.append('AFE')
    if re.search(r'within (a )?(2|two)[- ]?fold|within twofold|2-fold (range|error)|twofold (range|error)',C,re.I): bm.append('% within 2-fold')
    if re.search(r'\bR\s?\^?2\b|R²|R-squared|coefficient of determination',C): bm.append('R2')
    if re.search(r'AUROC|AUC-ROC|ROC (curve|AUC|analysis)|area under the (receiver|ROC)',C,re.I): bm.append('AUROC')
    if re.search(r'hazard ratio|odds ratio',C,re.I): bm.append('HR/OR')
    if re.search(r'RMSE|root[- ]mean[- ]squar|mean absolute (percentage )?error|\bMAPE\b|Pearson|Spearman|concordance (correlation|index)|sensitivity and specificity|positive predictive|Bland',C,re.I): bm.append('Other')
    if not bm and any(x.startswith('Compared') for x in cr): bm=['Qualitative']
    if not bm and F: bm=['Not reported']
    out['benchmark_metric']=join(bm)
    fp=[]
    if re.search(r'context[- ]of[- ]use|\bCOU\b',C): fp.append('Context of use')
    if re.search(r'human[- ]relevan|human relevance|human biolog(ical|y) relevan|physiologically relevant human|human[- ]based (model|system|platform)|recapitulat\w* (the )?human|mimic\w* (the )?human',C,re.I): fp.append('Human biological relevance')
    if re.search(r'reproducib|robustness|inter-?(donor|batch|chip|laboratory)|batch[- ]to[- ]batch|chip[- ]to[- ]chip|well[- ]to[- ]well|coefficient of variation|repeatab',C,re.I): fp.append('Technical characterization')
    if re.search(r'fit[- ]for[- ]purpose',C,re.I): fp.append('Fit-for-purpose')
    if not fp and F: fp=['None stated']
    out['fda_principles_addressed']=join(fp)
    rr=[]
    if re.search(r'replac\w* (of |the use of )?(animal|in vivo)|alternatives? to (animal|in vivo)|animal[- ]free|without (the use of )?animals|non-animal|animal alternative',C,re.I): rr.append('Replace')
    if re.search(r'reduc\w* (the )?(number of |need for |use of |reliance on )?(animal|in vivo (stud|test|experiment)|laboratory animals)|fewer animals',C,re.I): rr.append('Reduce')
    if re.search(r'refine\w* (animal|in vivo)|\brefinement\b[^.]{0,60}animal',C,re.I): rr.append('Refine')
    if not rr and re.search(r'\b3Rs\b|three Rs',C): rr.append('Reduce' if re.search(r'reduc',C,re.I) else 'Replace')
    if not rr and F: rr=['Not discussed']
    out['three_rs_impact']=join(rr)
    cc='Policy/Framework' if cat=='Policy/Framework' else cou_cat(TA_)
    out['cou']=f"{cc}: {cou_stmt(cc,TA_,org,(pt[0] if pt else ''),[x for x in isl if x!='Other in silico'][:2])}"
    ds=[]
    if re.search(r'drug discovery|hit identification|high[- ]throughput screen|compound screen|drug screen|screening (platform|of (drug|compound))|candidate (selection|prioriti)|repurpos|target (identification|validation)',TA_,re.I): ds.append('Discovery')
    if re.search(r'lead optimi|structure[- ]activity|candidate optimi',TA_,re.I): ds.append('Lead optimization')
    if re.search(r'preclinical (safety|development|toxicolog|testing|assessment)|IND[- ]enabling|\bIND\b|nonclinical|safety assessment|regulatory toxicolog',TA_,re.I): ds.append('IND-enabling')
    if re.search(r'first[- ]in[- ]human|\bFIH\b|starting dose|phase (I|1)\b',TA_): ds.append('FIH')
    if re.search(r'phase (II|III|2|3)\b|clinical trial|precision (medicine|oncology|dosing)|personali[sz]ed (medicine|therap|treatment)|patient stratification|treatment selection|co-clinical',TA_,re.I): ds.append('Phase 2/3')
    if re.search(r'post[- ]?marketing|approved drugs?|marketed drugs?|withdrawn|pharmacovigilance',TA_,re.I): ds.append('Post-marketing')
    if re.search(r'regulatory (submission|review|decision)|FDA (review|submission)',TA_,re.I): ds.append('Regulatory review')
    if not ds: ds=['Discovery'] if re.search(r'\bdrugs?\b|compounds?\b|therap|treatment|inhibitor|pharmacolog|toxicit',TA_,re.I) else ['Not applicable']
    out['development_stage']=join(ds)
    if re.search(r'regulatory (submission|interaction|review|decision)|submitted to (the )?(FDA|EMA)|FDA (review|feedback)|ISTAND|qualification (program|submission)',TA_,re.I): di='Regulatory interaction'
    elif re.search(r'(informed|guided|supported|used to (select|choose|inform|guide|design))[^.]{0,60}(dose|dosing|clinical trial|first[- ]in[- ]human|candidate selection|go/no[- ]go|trial design)|prospective(ly)? (applied|used|predicted)',TA_,re.I): di='Prospective decision'
    elif any(x.startswith('Compared') for x in cr) or re.search(r'retrospectiv|benchmark|reference compounds|known (hepato|cardio|nephro)?toxic',TA_,re.I): di='Retrospective/benchmark only'
    else: di='None/not reported'
    out['decision_informed']=di
    note='Auto-charted v2 2026-11-30 from title/abstract/MeSH'+(f' + PMC full text ({d.get("pmc")})' if F else ' (no open full text)')+' - unverified'
    if src_is=='MeSH': note+='. In silico evidence is MeSH indexing only (no model term in abstract'+(' or full text' if F else '')+') - check E7/E8'
    elif src_is=='FT': note+='. In silico model found in full text only - check E7/E8'
    if cat=='In vitro': note+='. No in silico model detected - E7/E8 candidate'
    return out,note,bool(F)
COLS=['nam_category','nam_sub_category','system_details','platform_vendor','organ_system','cou','development_stage','decision_informed','translation_method','therapeutic_area','drug_modality','n_compounds','credibility','benchmark_metric','fda_principles_addressed','three_rs_impact']
new=[];nft=0
for r in rows:
    o,note,hasft=extract(r); r2=dict(r)
    for c in COLS: r2[c]=o.get(c,'')
    r2['contributor_comments']=r['contributor_comments'].split('; Auto-charted')[0]+'; '+note
    nft+=hasft; new.append(r2)
outp=sys.argv[1] if len(sys.argv)>1 else 'out.csv'
w=csv.DictWriter(open(outp,'w',newline='',encoding='utf-8'),fieldnames=FIELDS); w.writeheader(); w.writerows(new)
print('fulltext rows',nft)
for c in COLS:
    f=sum(1 for x in new if x[c].strip()); print(f'{c:26s} {f:5d} {100*f/len(new):5.1f}%')
