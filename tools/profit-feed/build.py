"""利益商品フィード（Muse のアプリが読む JSON）を作る
入力: raw/morimori_uniq_YYYYMMDD.json（森森買取の新品買取価格）
      raw/rakuten_YYYYMMDD.json（楽天 JAN 検索・安い順。[jan, [[title, price, url], ...], n]）
      flips.json（中古の横流し：手で確認した実例）
出力: feed.json
使い方: python3 build.py 20261206
"""
import json, sys, datetime, re

day = sys.argv[1]
mm = {x['jan']: x for x in json.load(open(f'raw/morimori_uniq_{day}.json'))}
rk = json.load(open(f'raw/rakuten_{day}.json'))
ks = {j: pr for j, pr, n in json.load(open(f'raw/kaitorishouten_{day}.json'))['items']}
checked = datetime.datetime.strptime(day, '%Y%m%d').strftime('%Y-%m-%d')

items = []
for jan, rows, n in rk:
    m = mm.get(jan)
    # 延長保証の加入料だけの出品（商品ではない）を除く
    rows = [r for r in rows if not re.search(r'保証|加入料|修理', r[0])]
    if not m or not rows:
        continue
    title, buy, url = rows[0]
    kaitori = m['kaitori']
    # 送料・振込手数料などの目安（郵送買取は着払いOKの店が多い。即フリ手数料0.5%）
    cost = round(kaitori * 0.005)
    profit = kaitori - buy - cost
    items.append({
        'type': '新品→買取店（横流し）',
        'category': m['cat'],
        'name': m['name'],
        'jan': jan,
        'buy': {'where': '楽天市場（最安・新品）', 'price': buy, 'title': title, 'url': url},
        'sell': {'where': '森森買取（新品・通常買取）', 'price': kaitori,
                 'url': f'https://www.morimori-kaitori.jp/search?keyword={jan}'},
        'profit': profit,
        'profit_note': '買取額 − 楽天の値段 − 即フリ手数料0.5%。ポイント・送料は含まない',
        'checked': checked,
    })

ksn = {j: n for j, pr, n in json.load(open(f'raw/kaitorishouten_{day}.json'))['items']}
for t in json.load(open('teika.json')):
    m = mm.get(t['jan'])
    if not m and t['jan'] in ks:
        m = {'cat': 'トレカ' if 'ポケカ' in ksn[t['jan']] else 'その他', 'name': ksn[t['jan']], 'kaitori': ks[t['jan']]}
    if not m:
        continue
    kaitori = max(m['kaitori'], ks.get(t['jan'], 0))
    items.append({
        'type': '定価超え（定価で買えたら）',
        'category': m['cat'], 'name': m['name'], 'jan': t['jan'],
        'buy': {'where': t['where'], 'price': t['teika'], 'title': 'メーカー希望小売価格（税込）', 'url': t['src']},
        'sell': {'where': '買取店の最高値（未開封・新品）', 'price': kaitori,
                 'url': 'https://www.kaitorishouten-co.jp/' if ks.get(t['jan'], 0) >= kaitori else f"https://www.morimori-kaitori.jp/search?keyword={t['jan']}"},
        'teika_note': t.get('teika_note', ''),
        'profit': kaitori - t['teika'] - round(kaitori * 0.005),
        'profit_note': '定価で買えた場合の差額（参考）。注意：ポケモンセンターオンラインは「転売など営利目的の購入はお断り・注文キャンセルと利用制限」と公表。公式ストア・抽選で転売目的で買うのは規約違反になる。即フリ手数料0.5%を引いた額',
        'warning': '公式の抽選・ストアで転売目的に買うのは規約違反（ポケモンセンター等）。参考値として表示',
        'checked': checked,
    })

flips = json.load(open('flips.json'))
for f in flips:
    f.setdefault('checked', checked)
items += flips

# 店舗別の買取額（動画の「店舗別買取」）
for x in items:
    j = x.get('jan')
    if not j:
        continue
    st = []
    if j in mm: st.append({'store': '森森買取', 'price': mm[j]['kaitori']})
    if j in ks: st.append({'store': '買取商店', 'price': ks[j]})
    st.sort(key=lambda s: -s['price'])
    x['stores'] = st

items.sort(key=lambda x: -x['profit'])
feed = {
    'updated': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    'note': '値段は確認した時点のもの。買取価格は1日に何回も変わる。買う前に必ず両方の最新の値段を見ること',
    'count': len(items),
    'profitable': sum(1 for x in items if x['profit'] > 0),
    'items': items,
}
json.dump(feed, open('feed.json', 'w'), ensure_ascii=False, indent=1)
print(feed['count'], 'items,', feed['profitable'], 'profitable')
for x in items[:12]:
    print(x['profit'], x['category'], x['name'][:40])
