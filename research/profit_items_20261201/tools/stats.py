import json,sys,re,statistics
# usage: stats.py file include_regex exclude_regex [show]
f,inc,exc=sys.argv[1],sys.argv[2],sys.argv[3]
show=len(sys.argv)>4
d=json.load(open(f))
if isinstance(d,str): d=json.loads(d)
base_exc=r'ジャンク|部品|パーツ|専用|まとめ|セット売り|難あり|訳あり|故障|不動|動作未確認|レプリカ|ノベルティ|kids|キッズ'
ok=[];ng=[]
for it in d['items']:
    t=it['t'];p=it['p']
    if p is None: continue
    if re.search(inc,t,re.I) and not re.search(exc,t,re.I) and not re.search(base_exc,t,re.I): ok.append((p,t))
    else: ng.append((p,t))
ps=sorted(p for p,_ in ok)
def q(a,x):
    if not a: return None
    k=(len(a)-1)*x; lo=int(k); hi=min(lo+1,len(a)-1); return round(a[lo]+(a[hi]-a[lo])*(k-lo))
print(f"total={len(d['items'])} matched={len(ps)} P25={q(ps,.25)} median={q(ps,.5)} P75={q(ps,.75)} min={ps[0] if ps else None} at={d.get('at')}")
if show:
    for p,t in ok: print('  OK',p,t[:80])
    for p,t in ng[:40]: print('  --',p,t[:80])
