import json, random, sys, time, urllib.request, urllib.parse
UNIS=["University of Sydney","University of Melbourne","Australian National University","University of Queensland","University of New South Wales","Monash University","University of Western Australia","University of Adelaide"]
H={"Accept":"application/json","User-Agent":"AARPA-research-script/0.1"}
def get(url):
    for i in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=30))
        except Exception as e: time.sleep(2)
    return None
random.seed(1)
ids=set()
for u in UNIS:
    q=urllib.parse.quote(f'affiliation-org-name:"{u}"')
    n=get(f"https://pub.orcid.org/v3.0/expanded-search/?q={q}&rows=1")["num-found"]
    for start in random.sample(range(0,min(n,10000)-200,200),3):
        r=get(f"https://pub.orcid.org/v3.0/expanded-search/?q={q}&rows=200&start={start}")
        for x in (r or {}).get("expanded-result") or []: ids.add(x["orcid-id"])
    print(u,n,len(ids),file=sys.stderr)
json.dump(sorted(ids),open("ids.json","w"))
