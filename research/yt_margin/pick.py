import json, glob, re, os
done=set()
for d in ['../yt_schemes/tx','../yt_schemes/subs','../sourcing_yt/tx','../tcg/yt/tx','../fba_yt']:
    for f in glob.glob(d+'/**/*',recursive=True): done.add(os.path.basename(f).split('.')[0])
seen={}
for f in sorted(glob.glob('search/*.jsonl'), key=lambda p:int(re.findall(r'\d+',p)[0])):
    q=int(re.findall(r'\d+',f)[0])
    for line in open(f):
        try: d=json.loads(line)
        except: continue
        vid=d.get('id'); dur=d.get('duration') or 0; v=d.get('view_count') or 0
        if not vid or vid in seen or vid in done or not (240<=dur<=3000): continue
        seen[vid]=dict(id=vid,q=q,title=d.get('title'),ch=d.get('channel'),dur=dur,views=v,lang='ja' if q<=20 else 'en')
byq={}
for v in seen.values(): byq.setdefault(v['q'],[]).append(v)
out=[]
for q,vs in sorted(byq.items()): out+=sorted(vs,key=lambda v:-v['views'])[:4]
json.dump(out,open('selected.json','w'),ensure_ascii=False,indent=1)
print(len(seen),'unique;',len(out),'selected;',sum(v['dur'] for v in out)//60,'min; skipped already-done',len(done))
