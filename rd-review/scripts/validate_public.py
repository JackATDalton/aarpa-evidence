#!/usr/bin/env python3
"""Offline consistency checks for the published snapshot."""
import csv,json
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data'
def read(name):return json.loads((D/name).read_text())
rows=list(csv.DictReader((D/'submissions.csv').open()));summary=read('summary.json')
assert len(rows)==len({r['id'] for r in rows})==summary['submissions']==392
by_number={int(r['number']):r for r in rows}
for term in ['ARPA','DARPA','ARIA']:
 assert sum(int(r[term])>0 for r in rows)==summary[term]
assert sum(any(int(r[t]) for t in ['ARPA','DARPA','ARIA']) for r in rows)==summary['either']==23
matches=read('acronym-matches.json');assert len(matches)==23
assert {x['id'] for x in matches}=={r['id'] for r in rows if any(int(r[t]) for t in ['ARPA','DARPA','ARIA'])}
assert sum(int(r['ARPA'])>0 and int(r['DARPA'])>0 for r in rows)==summary['both']
assert not summary['issues'] and all(not r['issues'] for r in rows)
broad=read('broad-proposals.json');items=broad['items']
assert broad['count']==len(items)==len({x['number'] for x in items})==72
assert dict(Counter(x['category'] for x in items))==broad['categories']
assert broad['percent']==round(100*len(items)/len(rows),1)
for x in items:assert x['url']==by_number[x['number']]['url']
strict=read('explicit-agency-proposals.json');assert strict['count']==len(strict['included'])==3
assert {x['number'] for x in strict['included']}=={101,184,201}
manifest=read('source-manifest.json')['submissions'];assert len(manifest)==392
files=[a for x in manifest for a in x['attachments']]
assert len(files)==summary['attachments']==328
assert len({a['id'] for a in files})==328
assert all(len(a['sha256'])==64 and a['size_bytes']>0 for a in files)
for p in D.iterdir():
 text=p.read_text()
 for forbidden in ['/Users/','/private/tmp/','GoogleAccessId=','Signature=','gho_','ghp_','local_text']:
  assert forbidden not in text,(p.name,forbidden)
print('Validated 392 submissions, 328 attachment hashes, 23 acronym matches and 72 coded broad proposals.')
