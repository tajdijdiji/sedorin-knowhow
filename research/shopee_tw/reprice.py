#!/usr/bin/env python3
"""BigGo の結果（model -> [{title, price, store}]）から、出品39件の売値と利益を計算し直す

  python3 reprice.py biggo.json

・その型番を名前に含む出品だけを数える（額縁・のり・別の型番を除く）
・仕入れ値の台湾ドル換算の半分未満は付属品とみなして捨てる
・新しい売値 = 一致した出品の最安値 − 1台湾ドル（最安で並ぶ）。一致が無ければ今の値段のまま「相場なし」
・出荷代行は 300〜600円（ラクロジの料金が未確定）の両方で計算
"""
import json, sys, statistics
sys.path.insert(0, '../../shopee-kit')
import rieki_tw as R

def ag(kg):
    g = kg * 1000
    return 200 if g <= 100 else 280 if g <= 250 else 400 if g <= 500 else 600 if g <= 900 else 800

def main(path):
    bg = json.load(open(path))
    rows = json.load(open('listed39.json'))
    rate, ts = R.fx()
    out = []
    for r in rows:
        key = r['model'] or '神隱少女 油屋 拼圖 1000 ensky'
        items = bg.get(key, [])
        floor = r['cost'] / rate * 0.5
        if r['model']:
            m = r['model'].upper().replace(' ', '')
            hit = [i for i in items if m in i['title'].upper().replace(' ', '') and i['price'] >= floor]
        else:
            hit = [i for i in items if '1000' in i['title'] and '油屋' in i['title'] and i['price'] >= floor]
        shopee = [i for i in hit if '蝦皮' in i['store']]
        prices = sorted(i['price'] for i in hit)
        new = prices[0] - 1 if prices else r['price']
        lo = R.calc(new, r['cost'], r['kg'] * 1000, 600, rate=rate)['利益_円']
        hi = R.calc(new, r['cost'], r['kg'] * 1000, 300, rate=rate)['利益_円']
        out.append(dict(model=r['model'] or '(油屋)', asin=r['asin'], cost=r['cost'], old=r['price'], n=len(hit), n_shopee=len(shopee),
                        min=prices[0] if prices else None, med=statistics.median(prices) if prices else None,
                        new=new, profit_600=lo, profit_300=hi))
    out.sort(key=lambda o: -o['profit_600'])
    json.dump(dict(rate=rate, ts=ts, rows=out), open('reprice_out.json', 'w'), ensure_ascii=False, indent=1)
    good = [o for o in out if o['n'] and o['profit_600'] >= 500]
    thin = [o for o in out if o['n'] and o['profit_600'] < 500]
    none = [o for o in out if not o['n']]
    print(f"rate {rate} ({ts}) | 相場あり {len(out)-len(none)} / 相場なし {len(none)} | 利益500円以上 {len(good)} / 薄い・赤字 {len(thin)}")
    for o in out:
        print(f"{o['model']:<10} 仕入{o['cost']:>5} 今{o['old']:>5} → 新{o['new']:>5} (最安{o['min']} 中央{o['med']} 件{o['n']} 蝦皮{o['n_shopee']}) 利益 {o['profit_600']}〜{o['profit_300']}円")

if __name__ == '__main__':
    main(sys.argv[1])
