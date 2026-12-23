import json,urllib.request,urllib.parse,time,sys
items=json.load(open('items.json'))
done=set(json.load(open('biggo_part1.json')).keys())
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
out={}
for it in items:
    m=it['model']
    if m in done: continue
    try:
        s=get("https://rtapi.ruten.com.tw/api/search/v3/index.php/core/prod?"+urllib.parse.urlencode({'q':m+' 拼圖','type':'direct','sort':'rnk/dc','limit':20,'offset':1}))
        ids=[r['Id'] for r in s.get('Rows',[])]
        hits=[]
        if ids:
            for r in get("https://rtapi.ruten.com.tw/api/prod/v2/index.php/prod?id="+",".join(ids)):
                name=(r.get('ProdName') or '').replace(' ','')
                p=(r.get('PriceRange') or [None])[0]
                if p and m in name: hits.append(f"{int(p)}|露天")
        out[m]=hits
    except Exception as e:
        out[m]=['ERR']
    time.sleep(1.0)
json.dump(out,open('ruten_part2.json','w'),ensure_ascii=False)
print(len(out), sum(1 for v in out.values() if v and v!=['ERR']), sum(1 for v in out.values() if v==['ERR']))
