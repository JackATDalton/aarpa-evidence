#!/usr/bin/env python3
"""Download public Converlens submissions and attachments; count ARPA/DARPA mentions."""
import concurrent.futures as cf, csv, json, re, subprocess, math, unicodedata, zipfile, tempfile, shutil
from pathlib import Path
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parent
BASE='https://au.system.converlens.com'
for d in ['index','responses','attachments','text','links']: (ROOT/d).mkdir(exist_ok=True)
def fetch(url,path,body=None):
    if path.exists(): return path
    temp=Path(tempfile.mktemp(prefix='converlens-',dir='/private/tmp'))
    cmd=['curl','--fail','-LsS','--retry','3','--max-time','120',url,'-o',str(temp)]
    if body is not None:cmd+=['-H','Content-Type: application/json','--data-binary',json.dumps(body)]
    subprocess.run(cmd,check=True);shutil.copyfile(temp,path);temp.unlink();return path
def js(url,path,body=None):return json.loads(fetch(url,path,body).read_text())
def strings(x):
    if isinstance(x,str): yield x
    elif isinstance(x,dict):
        for v in x.values():yield from strings(v)
    elif isinstance(x,list):
        for v in x:yield from strings(v)
def process(r):
    full=js(BASE+'/posts/au_ind/'+r['id']+'?public=true',ROOT/'responses'/f"{r['id']}.json")['data']
    texts=[('response','\n'.join(strings(full.get('content',{}))))];issues=[];files=[]
    for fid,f in {**r.get('_files',{}),**full.get('_files',{})}.items():
        name=re.sub(r'[^\w. -]','_',f['filename']);path=ROOT/'attachments'/f'{fid}_{name}'
        try:
            link=js(BASE+'/files/au_ind/link/'+fid+'?json=true',ROOT/'links'/f'{fid}.json')['data']
            fetch(link,path);files.append(str(path.relative_to(ROOT)))
            out=ROOT/'text'/f'{fid}.txt'
            if path.suffix.lower()=='.pdf':
                subprocess.run(['pdftotext','-layout',str(path),str(out)],check=True,stderr=subprocess.DEVNULL);txt=out.read_text()
            elif path.suffix.lower()=='.docx':
                with zipfile.ZipFile(path) as z:txt=' '.join(' '.join(ElementTree.fromstring(z.read(n)).itertext()) for n in z.namelist() if re.match(r'word/(document|footnotes|endnotes|header[0-9]*|footer[0-9]*)\.xml$',n))
                out.write_text(txt)
            elif path.suffix.lower()=='.doc':
                txt=subprocess.check_output(['textutil','-convert','txt','-stdout',str(path)]).decode();out.write_text(txt)
            elif path.suffix.lower()=='.xlsx':
                with zipfile.ZipFile(path) as z:
                    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
                    shared=[''.join(e.itertext()) for e in ElementTree.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
                    cells=[]
                    for n in z.namelist():
                        if re.match(r'xl/worksheets/sheet[0-9]+\.xml$',n):
                            for cell in ElementTree.fromstring(z.read(n)).findall('.//s:c',ns):
                                value=cell.find('s:v',ns)
                                if cell.get('t')=='s' and value is not None:cells.append(shared[int(value.text)])
                                else:cells.append(' '.join(cell.itertext()))
                    txt=' '.join(cells)
                out.write_text(txt)
            elif path.suffix.lower() in ['.txt','.html','.htm','.csv']:txt=path.read_text(errors='replace');out.write_text(txt)
            else:raise ValueError('Unsupported format '+path.suffix)
            if len(re.sub(r'\s','',txt))<40 and path.suffix.lower()=='.pdf':
                txt=subprocess.check_output(['/private/tmp/converlens-ocr',str(path)]).decode();out.write_text(txt)
            if len(re.sub(r'\s','',txt))<40:issues.append(fid+': little/no extracted text')
            texts.append((name,txt))
        except Exception as e:issues.append(fid+': '+str(e))
    hits=[];counts={'ARPA':0,'DARPA':0,'ARIA':0}
    for source,txt in texts:
        txt=''.join(c for c in unicodedata.normalize('NFKC',txt) if unicodedata.category(c)!='Cf')
        for m in re.finditer(r'(?<!\w)(DARPA|ARPA|ARIA)(?!\w)',txt,re.I):
            term=m[1].upper();counts[term]+=1
            hits.append({'term':term,'source':source,'excerpt':re.sub(r'\s+',' ',txt[max(0,m.start()-180):m.end()+220])})
    row={'id':r['id'],'number':r['short_id'],'respondent':r['content'].get('zovp5q48') or 'Anonymous','ARPA':counts['ARPA'],'DARPA':counts['DARPA'],'ARIA':counts['ARIA'],'either':bool(hits),'attachments':len(files),'issues':'; '.join(issues),'url':'https://app.converlens.com/industry/strategic-examination-rd-discussion-paper/submission/'+str(r['short_id'])}
    (ROOT/'text'/f"{r['id']}.txt").write_text('\n\n'.join('SOURCE: '+s+'\n'+t for s,t in texts))
    return row,dict(row,hits=hits,files=files)
def main():
    query={'org_id':'org1125ed1a132fef49f441b','edge':'au_ind','spaces':['spc31a02fcf4b9e35d0610eb'],'include':{'list':True},'page':1,'limit':25,'sort':'created','public':True,'where':[{'filters':[],'mode':'any','search':'','type':'or'}]}
    first=js(BASE+'/query/au_ind/search',ROOT/'index/1.json',query);total=first['meta']['count'];records=list(first['data'])
    for page in range(2,math.ceil(total/25)+1):
        query['page']=page;records+=js(BASE+'/query/au_ind/search',ROOT/'index'/f'{page}.json',query)['data']
    assert len(records)==len({r['id'] for r in records})==total
    print('Indexed',total,flush=True)
    results=[]
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(process,records):
            results.append(result)
            if len(results)%25==0:print('Processed',len(results),flush=True)
    rows=[r[0] for r in results]
    with (ROOT/'results.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (ROOT/'matches.json').write_text(json.dumps([r[1] for r in results if r[0]['either']],indent=2))
    summary={'submissions':total,'ARPA':sum(r['ARPA']>0 for r in rows),'DARPA':sum(r['DARPA']>0 for r in rows),'both':sum(r['ARPA']>0 and r['DARPA']>0 for r in rows),'either':sum(r['either'] for r in rows),'ARIA':sum(r['ARIA']>0 for r in rows),'ARPA_or_DARPA':sum(bool(r['ARPA'] or r['DARPA']) for r in rows),'ARIA_and_ARPA_or_DARPA':sum(bool(r['ARIA'] and (r['ARPA'] or r['DARPA'])) for r in rows),'attachments':sum(r['attachments'] for r in rows),'issues':[r for r in rows if r['issues']]}
    (ROOT/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
