import json, statistics as st, math, random
C=json.load(open("classified.json")); O=json.load(open("oa.json"))
RICH={"US","GB","DE","CA","CH","SG","NL","DK","SE","NO","FI","FR","BE","AT","IE","NZ","JP","HK","IL","IT","ES"}
rows=[]
for c in C:
    o=O.get(c["orcid"])
    if not o or not c["phd"] or not c["byear"] or o["works"]<3: continue
    if c["abroad"] and c["country"] not in RICH: continue
    rows.append(dict(**c,**o))
def summ(g,k): v=[r[k] for r in g]; return f"n={len(v)} median={st.median(v):.1f} mean={st.mean(v):.1f}"
for lab,lo,hi in [("all",0,3000),("bach<=1995",0,1995),("1996-2005",1996,2005),("2006-2015",2006,2015),("2016+",2016,3000)]:
    g=[r for r in rows if lo<=r["byear"]<=hi]
    a=[r for r in g if r["abroad"]]; h=[r for r in g if not r["abroad"]]
    if len(a)<3: print(lab,"too few abroad",len(a)); continue
    print(f"\n{lab}")
    for k in ["h","cites","works","m2"]:
        print(f"  {k:6} abroad {summ(a,k)} | AU {summ(h,k)}")
# regression: log(cites+1) ~ abroad + bachelor year FE (5-yr bins) + field FE
import collections
def fit(k):
    import itertools
    ys=[math.log1p(r[k]) for r in rows]
    bins=sorted({r["byear"]//5 for r in rows}); fields=sorted({r["field"] or "NA" for r in rows})
    X=[[1,int(r["abroad"])]+[int(r["byear"]//5==b) for b in bins[1:]]+[int((r["field"] or "NA")==f) for f in fields[1:]] for r in rows]
    # OLS via normal equations
    n=len(X[0]); XtX=[[sum(x[i]*x[j] for x in X) for j in range(n)] for i in range(n)]; Xty=[sum(x[i]*y for x,y in zip(X,ys)) for i in range(n)]
    # gaussian elimination with ridge tiny
    A=[row[:]+[b] for row,b in zip(XtX,Xty)]
    for i in range(n): A[i][i]+=1e-6
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(A[r][i])); A[i],A[p]=A[p],A[i]
        for r in range(n):
            if r!=i:
                f=A[r][i]/A[i][i]; A[r]=[a-f*b for a,b in zip(A[r],A[i])]
    beta=[A[i][n]/A[i][i] for i in range(n)]
    return beta[1]
def boot(k,B=300):
    global rows
    base=rows; est=fit(k); bs=[]
    random.seed(0)
    for _ in range(B):
        rows=[random.choice(base) for _ in base]; bs.append(fit(k))
    rows=base; bs.sort()
    return est,bs[int(.025*B)],bs[int(.975*B)]
print("\nN total",len(rows),"abroad",sum(r["abroad"] for r in rows))
for k in ["cites","h","m2"]:
    e,l,u=boot(k); print(f"log1p({k}) abroad coef {e:.2f} [{l:.2f},{u:.2f}] => x{math.exp(e):.2f} [{math.exp(l):.2f},{math.exp(u):.2f}]")
print(collections.Counter((r["byear"]//10)*10 for r in rows))
