import json,glob,re
seen=set(open('/private/tmp/claude-501/-Users-user-Desktop-sedorin/3e28d13e-a104-4340-8f47-e10244b696c9/scratchpad/seen.txt').read().split())
c={}
for f in sorted(glob.glob('search/*.jsonl'),key=lambda x:int(re.findall(r'\d+',x)[0])):
    q=f
    for l in open(f):
        try: v=json.loads(l)
        except: continue
        i=v['id']
        if i in seen: continue
        if i in c: c[i]['hits']+=1; continue
        c[i]=dict(id=i,title=v.get('title'),ch=v.get('channel') or v.get('uploader'),views=v.get('view_count') or 0,dur=int(v.get('duration') or 0),hits=1,q=f)
kw=re.compile(r'eBay|ebay|イーベイ|輸出|海外')
out=[v for v in c.values() if kw.search(v['title'] or '') and 240<=v['dur']<=3600]
out.sort(key=lambda v:(-v['hits'],-v['views']))
print(len(c),len(out))
for v in out: print(v['id'],v['hits'],v['views'],v['dur']//60,v['ch'],'|',v['title'])
json.dump(out,open('cands.json','w'),ensure_ascii=False,indent=0)
