#!/usr/bin/env python3
"""BigGo（台湾）の公式の検索APIで、型番が一致する出品の価格を集める

BigGo 社が公開している BigGo-MCP-Server（MIT）と同じ窓口を使う。ブラウザは使わない。

  python3 biggo_api.py items.json out.json [--max 40] [--gap 30]

items.json … [{"model": "D-1000-912", ...}, ...]
out.json   … {model: ["価格|店|題名", ...]}  既にある型番は飛ばす（続きから）
1日の回数は ../research/shopee_tw/biggo_count.txt に「日付 回数」で足していく。上限を超えたら止まる。
"""
import json, sys, time, datetime, urllib.request, urllib.parse, os

COUNT = os.path.join(os.path.dirname(__file__), '..', 'research', 'shopee_tw', 'biggo_count.txt')


def today_count():
    d = datetime.date.today().isoformat()
    n = 0
    if os.path.exists(COUNT):
        for line in open(COUNT):
            p = line.split()
            if len(p) == 2 and p[0] == d and p[1].isdigit():
                n += int(p[1])
    return d, n


def add_count(d):
    with open(COUNT, 'a') as f:
        f.write(f"{d} 1\n")


def search(q):
    url = 'https://api.biggo.com/api/v1/spa/search/' + urllib.parse.quote(q) + '/product'
    req = urllib.request.Request(url, headers={'Content-Type': 'application/json', 'site': 'biggo.com.tw',
                                               'region': 'tw', 'User-Agent': 'biggo-mcp-server/0.2.0'})
    return json.load(urllib.request.urlopen(req, timeout=30))


def norm(s):
    return s.upper().replace('-', '').replace(' ', '').replace('　', '')


def hits_for(model, data):
    m = norm(model)
    out = []
    for it in data.get('list', []):
        if m in norm(it.get('title', '')):
            out.append(f"{int(it.get('price') or 0)}|{(it.get('store') or {}).get('name', '')}|{it.get('title', '')[:60]}")
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 40
    gap = int(sys.argv[sys.argv.index('--gap') + 1]) if '--gap' in sys.argv else 30
    items = json.load(open(src))
    raw = isinstance(items, dict)  # {model: 検索語} … 商品名で探す。上位15件をそのまま残す（一致は人が見る）
    if raw:
        items = [{'model': m, 'q': q} for m, q in items.items()]
    out = json.load(open(dst)) if os.path.exists(dst) else {}
    seen_q = {}
    for it in items:
        m = it['model']
        if m in out:
            continue
        if raw and it['q'] in seen_q:
            out[m] = out[seen_q[it['q']]]
            json.dump(out, open(dst, 'w'), ensure_ascii=False, indent=0)
            continue
        d, n = today_count()
        if n >= mx:
            print(f"STOP: 今日の上限 {mx} 回に達しました"); break
        try:
            if raw:
                data = search(it['q'])
                out[m] = [f"{int(x.get('price') or 0)}|{(x.get('store') or {}).get('name', '')}|{x.get('title', '')[:70]}"
                          for x in data.get('list', [])[:15]]
                seen_q[it['q']] = m
            else:
                data = search(m + ' 拼圖')
                out[m] = hits_for(m, data)
        except Exception as e:
            print('ERR', m, str(e)[:120]); add_count(d); break
        add_count(d)
        json.dump(out, open(dst, 'w'), ensure_ascii=False, indent=0)
        print(m, len(out[m]), out[m][:2])
        time.sleep(gap)
    print('done', len(out), '/', len(items))


if __name__ == '__main__':
    main()
