import csv,json,re,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent
rows=list(csv.DictReader((R/'results.csv').open()))
items=[
(460,'proportional to the addition of additional funding schemes','Protection of existing funding','Recommends university block grants grow alongside new schemes; also proposes a $2.5bn moonshot program. Supports budget protection, contradicts blanket hostility to new instruments.'),
(464,'vitally important that these do not come at the expense','Protection of discovery funding','Welcomes research-industry collaboration subject to preserving the ecosystem that generates basic research. This can reflect genuine complementarity, not simply self-interest.'),
(423,'Sustained funding for PFRAs in real terms is critical','Existing agency capacity','CSIRO argues that real funding for publicly funded research agencies must be sustained; also calls for applied, goal-oriented R&D and system reform.'),
(96,'would be a grave mistake','Explicit distributional opposition','Swanson Reed opposes shifting support from the R&D Tax Incentive to grant-based priority funding. This is sectoral budget defence, not evidence of opposition to AARPA specifically.'),
(157,'stronger and more diversified base of research capabilities','Constituency alignment','RUN seeks diversification towards regional and smaller universities. Contrasts with Go8 concentration proposals; does not establish that either allocation is inefficient.'),
(428,'single National Agency for Research & Innovation','Counterexample: new agency','Go8 explicitly recommends a new whole-of-government agency and full economic-cost funding. New coordination machinery is different from an ARPA with autonomous program managers.'),
(256,'Establish a government agency to coordinate and guide','Counterexample: new agency and risk','ATSE recommends a coordinating agency and discusses higher-risk, fail-fast mission funding, with DARPA as an example.'),
(412,'new national coordination agency','Counterexample: new agency','IRU proposes a coordinating agency to update, broaden or scale existing public programs and fund university mission diversity.'),
(255,'introducing a high-risk, high-gain funding stream','Counterexample: new risk instrument','AAMRI advocates high-risk funding for early inventions, full-cost funding, and considers a single granting agency.'),
(436,'advancement of radical ideas','Counterexample: structural reform','Academy of Science advocates substantial system redesign and learning from DARPA/SBIR. Its position cannot fairly be described as preservation of the status quo.'),
(363,'Advanced Research and Invention Agency','Counterexample: ARIA and new bodies','Melbourne cites ARIA favourably and recommends new coordination/infrastructure bodies and early-stage high-risk translation support.'),
(437,'exploring leadership and coordination models','Counterexample: DARPA model','Newcastle proposes rethinking the PFRA role using DARPA as a model, alongside support for proven existing programs.'),
(201,'Australian Advanced Research Projects Agency','Explicit AARPA advocacy','Nucleate explicitly proposes an independent, high-agility AARPA with term-limited sector-expert program managers; this is substantially more specific than an acronym mention.'),
]
evidence=[]
for n,phrase,theme,interpretation in items:
 r=next(x for x in rows if int(x['number'])==n);p=R/'text'/f"{r['id']}.txt";t=p.read_text()
 norm=lambda t:re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFKC',t) if unicodedata.category(c)!='Cf')).strip()
 found=[]
 for i,page in enumerate(t.split('\f'),1):
  tx=norm(page);m=re.search(re.escape(phrase),tx,re.I)
  if m:
   # Combined text starts with a response preamble; first PDF page is segment 1.
   found.append({'segment':i,'excerpt':tx[max(0,m.start()-150):m.end()+350]})
 if not found:raise ValueError((n,phrase))
 evidence.append({'number':n,'respondent':r['respondent'],'theme':theme,'verified_phrase':phrase,'interpretation':interpretation,'source_url':r['url'],'local_text':str(p),'matches':found[:3]})
(R/'essay-evidence.json').write_text(json.dumps(evidence,indent=2))
for e in evidence:print(e['number'],e['respondent'],e['matches'][0]['segment'],e['verified_phrase'])
