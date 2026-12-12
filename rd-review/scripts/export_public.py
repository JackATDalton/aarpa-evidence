#!/usr/bin/env python3
"""Export a publication-safe, deterministic snapshot from the local download cache."""
import csv, hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
CACHE=R/'.cache';DATA=R/'data';DATA.mkdir(exist_ok=True)
def read(name):return json.loads((CACHE/name).read_text())
def write(name,value):(DATA/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')
rows=list(csv.DictReader((CACHE/'results.csv').open()))
with (DATA/'submissions.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
write('summary.json',read('summary.json'))
# Keep counts and source filenames; lengthy source excerpts stay in the local cache.
write('acronym-matches.json',[{**{k:v for k,v in x.items() if k not in ['hits','files']},'hits':[{k:v for k,v in h.items() if k!='excerpt'} for h in x['hits']]} for x in read('matches.json')])
broad=read('broad-proposals-coded.json')
broad['items']=[{k:v for k,v in x.items() if k not in ['excerpt','evidence_phrase']} for x in broad['items']]
write('broad-proposals.json',broad)
# Narrow membership is a saved analyst decision, not inferred from keywords.
strict_path=DATA/'explicit-agency-proposals.json'
strict=json.loads(strict_path.read_text()) if strict_path.exists() else {
 'definition':'Explicit proposal for a new Australian ARPA/ARIA-like agency or body.',
 'count':3,'denominator':392,'percentage':3/392*100,
 'included':[x for x in broad['items'] if x['category']=='Explicit ARPA-style body'],
 'borderline_excluded':{}}
strict['included']=[{k:v for k,v in x.items() if k!='excerpt'} for x in strict['included']]
write('explicit-agency-proposals.json',strict)
write('institutional-evidence.json',[{k:v for k,v in x.items() if k not in ['local_text','matches','verified_phrase']} for x in read('essay-evidence.json')])
index={r['id']:r for p in (CACHE/'index').glob('*.json') for r in json.loads(p.read_text())['data']}
manifest=[]
for row in rows:
 r=index[row['id']];files=[]
 for fid,meta in sorted(r.get('_files',{}).items()):
  paths=[p for p in (CACHE/'attachments').glob(fid+'_*') if not p.name.endswith('.part')]
  assert len(paths)==1,(fid,paths)
  p=paths[0]
  files.append({'id':fid,'filename':meta['filename'],'size_bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'public_link_endpoint':f'https://au.system.converlens.com/files/au_ind/link/{fid}?json=true'})
 manifest.append({'id':row['id'],'number':int(row['number']),'respondent':row['respondent'],'url':row['url'],'attachments':files})
write('source-manifest.json',{'snapshot_download_date':'2026-11-11','analysis_dates':['2026-11-11','2026-11-12'],'submissions':manifest})
print(f'Exported {len(rows)} submissions, {sum(len(x["attachments"]) for x in manifest)} attachment hashes and public analysis tables.')
