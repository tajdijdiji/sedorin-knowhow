#!/usr/bin/env python3
"""b8（エポック・やのまん）: BigGo の型番一致の最安値で利益を出す

  python3 analyze.py biggo.json
入力: {model: ["価格|店", ...]}（店の名前にその型番が入っている出品だけ）
"""
import json, sys
sys.path.insert(0, '../../../shopee-kit')
import rieki_tw as R

def ag(kg):
    g = kg * 1000
    return 200 if g <= 100 else 280 if g <= 250 else 400 if g <= 500 else 600 if g <= 900 else 800

items = json.load(open('items.json'))
bg = json.load(open(sys.argv[1]))
rate, ts = R.fx()
rows = []
for it in items:
    hits = [int(h.split('|')[0]) for h in bg.get(it['model'], []) if h != 'ERR' and h.split('|')[0].isdigit()]
    floor = it['cost'] / rate * 0.5
    hits = sorted(h for h in hits if h >= floor)
    kg = 0.7 if it['pcs'] >= 1000 else 0.5 if it['pcs'] >= 500 else 0.4
    if not hits:
        rows.append(dict(it, n=0, min=None, new=None, p600=None, p300=None))
        continue
    new = hits[0] - 1
    rows.append(dict(it, n=len(hits), min=hits[0], new=new, kg=kg,
                     p600=R.calc(new, it['cost'], kg * 1000, 600, rate=rate)['利益_円'],
                     p300=R.calc(new, it['cost'], kg * 1000, 300, rate=rate)['利益_円']))
json.dump(dict(rate=rate, ts=ts, rows=rows), open('out.json', 'w'), ensure_ascii=False, indent=1)
data = [r for r in rows if r['n']]
good = sorted([r for r in data if r['p600'] >= 500], key=lambda r: -r['p600'])
print(f"rate {rate} | 台湾に一致あり {len(data)}/{len(rows)} | 利益500円以上 {len(good)}")
for r in good:
    print(f"{r['p600']:>6}〜{r['p300']} | {r['brand']} {r['model']} 仕入{r['cost']} 台湾最安{r['min']}(件{r['n']}) → 売値{r['new']} | {r['title'][:60]}")
