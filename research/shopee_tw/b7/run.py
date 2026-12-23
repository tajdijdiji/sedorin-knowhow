import json,re,urllib.request,urllib.parse,statistics,time,sys
sys.path.insert(0,'../../../shopee-kit'); import rieki_tw as R
rate,ts=R.fx()
items=json.load(open('amz.json'))
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
def g_of(t):
    m=re.search(r'(\d{2,4})\s*ピース',t); n=int(m.group(1)) if m else 1000
    return 700 if n>=1000 else 500 if n>=500 else 400 if n>=300 else 250
def ag(g): return 200 if g<=100 else 280 if g<=250 else 400 if g<=500 else 600 if g<=900 else 800
out=[]
for x in items:
    m=re.search(r'\b(\d{3,4}[A-Za-z]?-\d{2,4})\b',x['title'])
    if not m: continue
    model=m.group(1).upper(); cost=int(x['price']); g=g_of(x['title'])
    try:
        s=get("https://rtapi.ruten.com.tw/api/search/v3/index.php/core/prod?"+urllib.parse.urlencode({'q':model+' 拼圖','type':'direct','sort':'rnk/dc','limit':20,'offset':1}))
        ids=[r['Id'] for r in s.get('Rows',[])]
        ps=[];sold=0
        if ids:
            for r in get("https://rtapi.ruten.com.tw/api/prod/v2/index.php/prod?id="+",".join(ids)):
                name=(r.get('ProdName') or '').upper().replace(' ','')
                p=(r.get('PriceRange') or [None])[0]
                if p and p>=cost/rate*0.5 and model.replace(' ','') in name:
                    ps.append(p); sold+=r.get('SoldQty') or 0
        med=statistics.median(ps) if ps else None
        prof=R.calc(round(med*0.95),cost,g,ag(g),rate=rate)['利益_円'] if med else None
        out.append(dict(asin=x['asin'],model=model,title=x['title'][:70],cost=cost,g=g,prime=x['prime'],n=len(ps),med=med,mn=min(ps) if ps else None,sold=sold,price=round(med*0.95) if med else None,profit=prof))
    except Exception as e:
        out.append(dict(asin=x['asin'],model=model,err=str(e)[:50]))
    time.sleep(0.4)
json.dump(dict(rate=rate,ts=ts,rows=out),open('out2.json','w'),ensure_ascii=False,indent=1)
ok=[o for o in out if o.get('profit') is not None]
ok.sort(key=lambda o:-o['profit'])
print('checked',len(out),'with TW data',len(ok),'profit>=1000 & n>=2:',sum(1 for o in ok if o['profit']>=1000 and o['n']>=2))
for o in ok[:40]: print(f"{o['profit']:>6} n{o['n']:>2} sold{o['sold']:>3} | {o['model']:<10} 仕入{o['cost']} TW中央{o['med']} 最安{o['mn']} | {o['title'][:46]}")
