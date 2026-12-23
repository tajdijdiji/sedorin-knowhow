import glob, os, re, json
os.makedirs('tx', exist_ok=True)
meta=[]
for f in glob.glob('subs/*.info.json'):
    d=json.load(open(f)); vid=d['id']
    m=dict(id=vid,title=d.get('title'),channel=d.get('channel'),date=d.get('upload_date'),views=d.get('view_count'),dur=d.get('duration') or 0,desc=(d.get('description') or '')[:1500])
    srt=f'subs/{vid}.ja.srt'
    m['has_sub']=os.path.exists(srt)
    meta.append(m)
    if not m['has_sub']: continue
    lines,last=[],None
    for l in open(srt,encoding='utf-8',errors='ignore'):
        l=l.strip()
        if not l or l.isdigit() or '-->' in l: continue
        l=re.sub(r'<[^>]+>','',l)
        if l!=last: lines.append(l); last=l
    with open(f'tx/{vid}.txt','w') as o:
        o.write(f"# {m['title']} | {m['channel']} | date {m['date']} | views {m['views']} | {m['dur']//60} min | https://youtu.be/{vid}\n")
        o.write("# 概要欄: "+m['desc'].replace('\n',' / ')+"\n")
        o.write(' '.join(lines))
json.dump(meta,open('meta.json','w'),ensure_ascii=False,indent=0)
print(len(meta),'meta', sum(m['has_sub'] for m in meta),'subs')
for m in sorted(meta,key=lambda m:m['date'] or ''): print(m['date'],m['id'],m['has_sub'],(m['title'] or '')[:50])
