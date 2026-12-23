import glob, os, re, json
meta = {v['id']: v for v in json.load(open('selected.json'))}
os.makedirs('tx', exist_ok=True)
n = 0
for f in glob.glob('subs/*.srt'):
    vid = os.path.basename(f).split('.')[0]
    lines, last = [], None
    for l in open(f, encoding='utf-8', errors='ignore'):
        l = l.strip()
        if not l or l.isdigit() or '-->' in l: continue
        l = re.sub(r'<[^>]+>', '', l)
        if l != last: lines.append(l); last = l
    m = meta.get(vid, {})
    with open(f'tx/{vid}.txt', 'w') as o:
        o.write(f"# {m.get('title')} | {m.get('ch')} | views {m.get('views')} | {m.get('dur',0)//60} min | https://youtu.be/{vid}\n")
        o.write(' '.join(lines))
    n += 1
print(n, 'converted')
