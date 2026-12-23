import re,sys,glob,os,json
d=sys.argv[1]
for f in sorted(glob.glob(d+'/subs/*.vtt')):
    vid=os.path.basename(f).split('.')[0]
    if f.endswith('.ja.vtt') and os.path.exists(f.replace('.ja.vtt','.ja-orig.vtt')): continue
    out=d+'/tx/'+vid+'.txt'
    lines=[];last='';t0=None;buf=[]
    cur=None
    for l in open(f,encoding='utf-8'):
        l=l.strip()
        m=re.match(r'(\d+):(\d+):(\d+)\.\d+ -->',l)
        if m: cur=int(m[1])*3600+int(m[2])*60+int(m[3]); continue
        if not l or l.startswith(('WEBVTT','Kind:','Language:')) or '-->' in l: continue
        txt=re.sub(r'<[^>]+>','',l).strip()
        if not txt or txt==last: continue
        last=txt
        if lines and txt.startswith(lines[-1][1]): lines[-1]=(lines[-1][0],txt); continue
        lines.append((cur,txt))
    # merge into ~30s chunks
    chunks=[];cs=None;ct=''
    for t,x in lines:
        if cs is None: cs=t
        ct+=x+' '
        if t-cs>=30: chunks.append((cs,ct));cs=None;ct=''
    if ct: chunks.append((cs or 0,ct))
    meta={}
    ij=d+'/subs/'+vid+'.info.json'
    if os.path.exists(ij):
        j=json.load(open(ij)); meta={k:j.get(k) for k in ['id','title','channel','upload_date','duration','view_count','channel_follower_count']}
        meta['desc']=(j.get('description') or '')[:1500]
    with open(out,'w') as o:
        o.write(json.dumps(meta,ensure_ascii=False)+'\n')
        for t,x in chunks: o.write(f'[{t//60:02d}:{t%60:02d}] {x.strip()}\n')
print('ok')
