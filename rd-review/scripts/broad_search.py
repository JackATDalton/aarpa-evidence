import csv,json,re,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent
signals=r'\b(?:ARPA|DARPA|ARIA|AARPA|IARPA)\b|Advanced Research (?:Projects|and Invention)|moonshots?|grand challenges?|mission[- ](?:driven|led|oriented|based|focused)|high[- ,–]*(?:risk|reward)|fail[- ]fast|challenge[- ](?:fund|program|grant)|frontier (?:fund|grant)|transformative research|breakthrough (?:research|technolog)|blue[- ]sky|risk[- ]toleran\w*|risk[- ]taking|\b(?:SPRIND|BARDA|FROs?)\b|Wellcome Leap|focused research organi[sz]ation|skunkworks|challenge[- ]based|national missions?'
proposal=r'establish|introduc|creat|launch|implement|recommend|propos|new |dedicated|expand|pilot|adopt|support|should|need|must|fund'
out=[]
for r in csv.DictReader((R/'results.csv').open()):
 t=(R/'text'/f"{r['id']}.txt").read_text();t=''.join(c for c in unicodedata.normalize('NFKC',t) if unicodedata.category(c)!='Cf');t=re.sub(r'\s+',' ',t)
 windows=[]
 for m in re.finditer(signals,t,re.I):
  w=t[max(0,m.start()-280):m.end()+420]
  if re.search(proposal,w,re.I):
   score=len(re.findall(r'establish|introduc|creat|launch|recommend|propos|new |dedicated|pilot|adopt',w,re.I))*2+len(re.findall(r'fund|program|agenc|body|challenge|mission',w,re.I))
   if not any(abs(m.start()-x['position'])<250 for x in windows):windows.append({'position':m.start(),'score':score,'excerpt':w})
 if windows:out.append(dict(number=int(r['number']),respondent=r['respondent'],id=r['id'],url=r['url'],windows=sorted(windows,key=lambda x:-x['score'])))
(R/'broad-search-candidates.json').write_text(json.dumps(out,indent=2))
print('Candidates',len(out))
for i,r in enumerate(out):
 print(f"{i}: #{r['number']} {r['respondent']}")
