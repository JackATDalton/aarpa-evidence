import csv,re,json,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent
patterns={
'funding_expansion':r'(?:increas\w*|boost\w*|expand\w*|doubl\w*|restor\w*|greater|more|additional|adequate|sustain\w*|long.term)\s+(?:\w+[\s,–-]+){0,5}(?:funding|investment|funds|resourcing|support)|(?:funding|investment)\s+(?:\w+\s+){0,4}(?:increas\w*|doubl\w*)',
'full_costs':r'indirect costs?|full(?: economic)? costs?|block grants?|research support program',
'ARC_NHMRC':r'\bARC\b|\bNHMRC\b|Australian Research Council|National Health and Medical Research Council',
'risk':r'high.risk|risk.avers\w*|risk.toleran\w*|transformative|breakthrough|bold research',
'new_institutions':r'new (?:\w+\s+){0,3}(?:agenc\w*|bod\w*|council|institution\w*|fund\w*)|establish\w* (?:\w+\s+){0,6}(?:agenc\w*|council|independent body)|\bAARPA\b|Advanced Research (?:Projects|and Invention) Agenc\w*',
'fragmentation':r'fragment\w*|duplicat\w*|consolidat\w*|streamlin\w*',
'zero_sum':r'zero.sum|at the expense|redistribut\w*|reallocat\w*|existing (?:\w+\s+){0,3}(?:mechanisms|programs|agencies|structures)|rather than creat\w*|new bureaucrac\w*',
'ARPA_family':r'\b(?:ARPA|DARPA|ARIA|AARPA|IARPA)\b|Advanced Research Projects Agenc\w*|Advanced Research and Invention Agenc\w*',
}
rows=[]
for r in csv.DictReader((R/'results.csv').open()):
 t=(R/'text'/f"{r['id']}.txt").read_text();t=''.join(c for c in unicodedata.normalize('NFKC',t) if unicodedata.category(c)!='Cf');t=re.sub(r'\s+',' ',t)
 hits={k:[{'excerpt':t[max(0,m.start()-200):m.end()+400]} for m in re.finditer(p,t,re.I)] for k,p in patterns.items()}
 rows.append(dict(id=r['id'],number=r['number'],respondent=r['respondent'],length=len(t),hits=hits))
(R/'thematic-index.json').write_text(json.dumps(rows,indent=2))
print('DOCUMENT-LEVEL SEARCH SIGNALS (not coded recommendations)')
for k in patterns:print(k,sum(bool(r['hits'][k]) for r in rows))
for r in rows:
 if any(s in r['respondent'].lower() for s in ['group of eight','universities australia','science & technology','australian research council','csiro','cooperative research','medical research institutes','innovative research universities','regional universities','academy of science','academy of technological']):
  print('\n###',r['number'],r['respondent'])
  for k in patterns:
   for h in r['hits'][k][:3]:print(k+':',h['excerpt'])
print('\nARPA FAMILY EXPANSION')
for r in rows:
 if r['hits']['ARPA_family']:print(r['number'],r['respondent'])
