import json, time, urllib.request
C=json.load(open("classified.json"))
H={"User-Agent":"AARPA-research-script/0.1"}
res={}
ids=[c["orcid"] for c in C]
for i in range(0,len(ids),50):
    b=ids[i:i+50]
    url="https://api.openalex.org/authors?per_page=50&select=orcid,works_count,cited_by_count,summary_stats,topics&filter=orcid:"+"|".join(b)
    for t in range(3):
        try: r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=60)); break
        except Exception as e: print("err",e); time.sleep(3); r=None
    for a in (r or {}).get("results",[]):
        o=(a.get("orcid") or "").split("/")[-1]
        f=(a.get("topics") or [{}])[0].get("field",{}).get("display_name") if a.get("topics") else None
        prev=res.get(o)
        if not prev or a["works_count"]>prev["works"]:
            res[o]=dict(works=a["works_count"],cites=a["cited_by_count"],h=a["summary_stats"]["h_index"],i10=a["summary_stats"]["i10_index"],m2=a["summary_stats"]["2yr_mean_citedness"],field=f)
    time.sleep(0.3)
json.dump(res,open("oa.json","w")); print(len(res),"matched of",len(ids))
