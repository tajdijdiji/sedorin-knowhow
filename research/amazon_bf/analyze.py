import json,sys,re
def load(f):
    s=open(f).read()
    try: return json.loads(json.loads(s))
    except: return json.loads(s)
t={x[2]:x for x in json.load(open('targets.json'))}
res=load(sys.argv[1])
rows=[]
for r in res:
    if r.get('none') or r.get('error') or not r.get('price'): continue
    p=int(re.sub(r'\D','',r['price'])); k=t[r['j']]; kp=k[3]
    pt=0
    rows.append((kp-p+pt, kp, p, pt, r.get('deal'), r.get('coupon'), k[1][:45], r['asin'], r['title'][:40]))
rows.sort(reverse=True)
print(len(res), 'checked', len(rows),'priced')
for x in rows[:25]: print(x)
