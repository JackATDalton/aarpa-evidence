import json, re, time, urllib.request, concurrent.futures as cf
H={"Accept":"application/json","User-Agent":"AARPA-research-script/0.1"}
def get(url):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=30))
        except Exception: time.sleep(2)
def summ(group):
    out=[]
    for g in (group or {}).get("affiliation-group",[]):
        for s in g.get("summaries",[]):
            v=list(s.values())[0]; o=v.get("organization") or {}; a=o.get("address") or {}
            yr=lambda d: int(d["year"]["value"]) if d and d.get("year") else None
            out.append(dict(org=o.get("name"),country=a.get("country"),role=v.get("role-title"),dept=v.get("department-name"),start=yr(v.get("start-date")),end=yr(v.get("end-date"))))
    return out
def one(oid):
    r=get(f"https://pub.orcid.org/v3.0/{oid}/activities")
    if not r: return None
    return dict(orcid=oid,edu=summ(r.get("educations"))+summ(r.get("qualifications")),emp=summ(r.get("employments")))
ids=json.load(open("ids.json"))
with cf.ThreadPoolExecutor(8) as ex: res=[x for x in ex.map(one,ids) if x]
json.dump(res,open("records.json","w")); print(len(res))
