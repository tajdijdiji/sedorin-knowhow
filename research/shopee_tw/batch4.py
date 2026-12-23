import json,urllib.request,urllib.parse,statistics,math,time,re
r=4.877893
amz={x['q']:x.get('r',[]) for x in json.load(open('/tmp/amz4.json'))}
items=json.load(open('/tmp/items4.json'))
def get(u):return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
def sls(w):return 70+1.3*max(0,math.ceil((w-10)/10))
def ag(w):return 200 if w<=100 else 280 if w<=250 else 400 if w<=500 else 600 if w<=900 else 800
out=[]
for jq,cq,w in items:
    cands=[a for a in amz.get(jq,[]) if a.get('price')]
    if not cands: out.append((jq,None));continue
    a=cands[0];cost=int(a['price'].replace('￥','').replace(',',''))
    need=math.ceil((10000+cost+ag(w)+sls(w)*r)/(r*0.8475*0.98))
    s=get("https://rtapi.ruten.com.tw/api/search/v3/index.php/core/prod?"+urllib.parse.urlencode({'q':cq,'type':'direct','sort':'rnk/dc','limit':20,'offset':1}))
    ids=[x['Id'] for x in s.get('Rows',[])];pr=[];sold=0;ex=[]
    if ids:
        for x in get("https://rtapi.ruten.com.tw/api/prod/v2/index.php/prod?id="+",".join(ids)):
            p=(x.get('PriceRange') or [0])[0]
            if p and p>=cost/r*0.4: pr.append(p);sold+=x.get('SoldQty') or 0;ex.append(f"{p}:{x.get('SoldQty')}:{x.get('ProdName','')[:30]}")
    med=statistics.median(pr) if pr else None
    prof=None
    if med: prof=round(med*r*0.8475*0.98-sls(w)*r-ag(w)-cost)
    out.append(dict(jq=jq,title=a['title'][:60],asin=a['asin'],cost=cost,w=w,need=need,med=med,n=len(pr),sold=sold,profit_at_med=prof,ex=ex[:3]))
    time.sleep(0.4)
json.dump(out,open('batch4_out.json','w'),ensure_ascii=False,indent=1)
for o in out:
    if isinstance(o,dict): print(o['jq'][:28],'| cost',o['cost'],'need',o['need'],'| med',o['med'],'n',o['n'],'sold',o['sold'],'| profit@med',o['profit_at_med'])
    else: print(o)
