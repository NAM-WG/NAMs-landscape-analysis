import glob,json,xml.etree.ElementTree as ET
out={}
for f in sorted(glob.glob('pm/*.xml')):
    root=ET.parse(f).getroot()
    for a in root.iter('PubmedArticle'):
        mc=a.find('MedlineCitation'); pmid=mc.findtext('PMID')
        art=mc.find('Article')
        title=''.join(art.find('ArticleTitle').itertext()) if art.find('ArticleTitle') is not None else ''
        ab=[]
        for t in art.findall('Abstract/AbstractText'):
            lab=t.get('Label'); txt=''.join(t.itertext())
            ab.append((lab+': ' if lab else '')+txt)
        mesh=[m.findtext('DescriptorName') for m in mc.findall('MeshHeadingList/MeshHeading')]
        chem=[c.findtext('NameOfSubstance') for c in mc.findall('ChemicalList/Chemical')]
        kw=[''.join(k.itertext()) for k in mc.findall('KeywordList/Keyword')]
        pt=[p.text for p in art.findall('PublicationTypeList/PublicationType')]
        pmc=None
        for aid in a.findall('PubmedData/ArticleIdList/ArticleId'):
            if aid.get('IdType')=='pmc': pmc=aid.text
        out[pmid]=dict(title=title,abstract=' '.join(ab),mesh=mesh,chem=chem,kw=kw,pt=pt,pmc=pmc,journal=art.findtext('Journal/Title'))
json.dump(out,open('pm.json','w'))
print(len(out), sum(1 for v in out.values() if v['abstract']), sum(1 for v in out.values() if v['pmc']))
