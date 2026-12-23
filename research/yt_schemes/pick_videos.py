import json, glob, re
seen = {}
for f in sorted(glob.glob('search/*.jsonl'), key=lambda p: int(re.findall(r'\d+', p)[0])):
    q = int(re.findall(r'\d+', f)[0])
    for line in open(f):
        try: d = json.loads(line)
        except Exception: continue
        vid = d.get('id'); dur = d.get('duration') or 0; views = d.get('view_count') or 0
        if not vid or vid in seen or not (300 <= dur <= 2700): continue
        seen[vid] = dict(id=vid, q=q, title=d.get('title'), ch=d.get('channel'), dur=dur, views=views, lang='ja' if q <= 20 else 'en')
# per query: top 4 by views
out = []
byq = {}
for v in seen.values(): byq.setdefault(v['q'], []).append(v)
for q, vs in sorted(byq.items()):
    out += sorted(vs, key=lambda v: -v['views'])[:4]
json.dump(out, open('selected.json', 'w'), ensure_ascii=False, indent=1)
print(len(seen), 'unique;', len(out), 'selected;', sum(v['dur'] for v in out)//60, 'min total')
