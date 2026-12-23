import sys,re,os,glob
for f in sys.argv[1:]:
    vid=os.path.basename(f).split('.')[0]
    out=[];last=None;cur=None;buf=[]
    for block in open(f).read().split('\n\n'):
        m=re.search(r'(\d\d):(\d\d):(\d\d)\.\d+ -->',block)
        if not m: continue
        lines=[re.sub(r'<[^>]+>','',l).strip() for l in block.split('\n')[1:] if '-->' not in l]
        for l in lines:
            if l and l!=last:
                t=int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3))
                out.append((t,l));last=l
    # dedupe repeated lines
    seen=set();res=[]
    for t,l in out:
        if l in seen: continue
        seen.add(l);res.append((t,l))
    # merge into ~30s chunks
    with open(f"tx/{vid}.txt","w") as o:
        chunk=[];start=None
        for t,l in res:
            if start is None: start=t
            chunk.append(l)
            if t-start>=30:
                o.write(f"[{start//60:02d}:{start%60:02d}] {' '.join(chunk)}\n");chunk=[];start=None
        if chunk: o.write(f"[{start//60:02d}:{start%60:02d}] {' '.join(chunk)}\n")
    print(vid,len(res))
