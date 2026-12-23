# -*- coding: utf-8 -*-
"""Shopee の出品一覧（listed_all.json）に、仕入れ値・見込み利益・公開可否を足して TSV にする"""
import json, glob, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '../../shopee-kit')
import rieki_tw as R

rate, ts = R.fx()
rows = json.load(open('listed_all.json'))
# 型番 → 仕入れ値・ASIN・片数（過去の全バッチから）
info = {}
for f in glob.glob('*/items*.json') + glob.glob('*.json'):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if isinstance(d, dict):
        d = d.get('rows', [])
    for x in d if isinstance(d, list) else []:
        if isinstance(x, dict) and x.get('model') and x.get('cost'):
            info.setdefault(x['model'], x)
NG = {'1000-272', '1000-595', '1000T-554', '1000-592', '300-298', '500-267', '300-279', '1000T-399', '1000T-163',
      '1000-215', '1000T-175', '1000T-142', '1000-274', '1000T-388', '1000C-201', '03-043', '06-062', '10-1407', '05-998'}
out = [['No', '商品名（繁体字）', 'ブランド', '型番', '売値(NT$)', '在庫', '状態', '仕入れ(円)', '見込み利益(円)', '公開', 'Item ID']]
for i, (iid, name, price, stock) in enumerate(rows, 1):
    m = re.search(r'([A-Z]{0,3}-?\d{1,4}[A-Z]?-\d{2,4}[a-z]?|\d{2}-\d{3,4}[a-z]?)\s*$', name)
    model = m.group(1) if m else ''
    brand = (re.search(r'】(\w+)', name) or [None, ''])[1]
    it = info.get(model)
    cost = it['cost'] if it else ''
    profit = ''
    if it and price:
        pcs = it.get('pcs', 1000)
        kg = it.get('kg') or (0.7 if pcs >= 950 else 0.5 if pcs >= 500 else 0.4)
        profit = R.calc(int(price), cost, kg * 1000, 600, rate=rate)['利益_円']
    ok = '出さない' if (model in NG or '油屋」50×75cm 日本正版' in name) else 'OK'
    out.append([i, name, brand, model, price, stock, '非公開', cost, profit, ok, iid])
open('listed_all.tsv', 'w').write('\n'.join('\t'.join(str(c) for c in r) for r in out) + '\n')
filled = sum(1 for r in out[1:] if r[7] != '')
print('rows', len(out) - 1, 'with cost', filled, 'NG', sum(1 for r in out[1:] if r[9] == '出さない'))
