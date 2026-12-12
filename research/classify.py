import json, re
R=json.load(open("records.json"))
BACH=re.compile(r"\b(bachelor|b\.?\s?sc|bsc|b\.?\s?a\.?\b|ba\b|b\.?\s?eng|be\b|beng|mbbs|b\.?\s?med|bvsc|b\.?\s?com|bcom|llb|b\.?\s?ed|b\.?\s?app|bpharm|bphty|b\.?\s?tech|honours|hons|undergrad)",re.I)
out=[]
for r in R:
    au_b=[e for e in r["edu"] if e["country"]=="AU" and e["role"] and BACH.search(e["role"])]
    if not au_b: continue
    byr=min([e["end"] or (e["start"]+3 if e["start"] else 9999) for e in au_b])
    cur=[e for e in r["emp"] if e["end"] is None and e["country"]]
    if not cur: continue
    cur.sort(key=lambda e:e["start"] or 0); c=cur[-1]["country"]
    phd=any(e["role"] and re.search(r"ph\.?\s?d|doctor|dphil",e["role"],re.I) for e in r["edu"])
    out.append(dict(orcid=r["orcid"],byear=byr if byr<9999 else None,country=c,abroad=c!="AU",phd=phd,emp_org=cur[-1]["org"]))
json.dump(out,open("classified.json","w"))
import collections
print(len(R),"records;",len(out),"with AU bachelor + current job")
print("abroad:",sum(o["abroad"] for o in out),"PhD:",sum(o["phd"] for o in out),"abroad&PhD:",sum(o["abroad"] and o["phd"] for o in out))
print(collections.Counter(o["country"] for o in out if o["abroad"]).most_common(12))
