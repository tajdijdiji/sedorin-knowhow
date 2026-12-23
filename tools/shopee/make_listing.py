# -*- coding: utf-8 -*-
"""利益が出た品を、Shopee 出品用の台本（7件ずつ）にする

  python3 make_listing.py <batch_dir> <ok.json> <imgs.json> <out_prefix>

batch_dir/items.json … [{model, asin, cost, brand, pcs, ...}]
batch_dir/tc.json    … {model: [作品名, テーマ]}（items.json に work/theme があればそちらを使う）
ok.json              … [[利益, model, 仕入れ, 台湾最安, 売値], ...]
imgs.json            … {asin: 画像URL}
out_prefix           … .playwright-mcp/<out_prefix>_N.js ができる
"""
import json, os, subprocess, sys

I = './shopee-kit/images/'
PW = './.playwright-mcp/'
TAIL = "・商品從日本直接寄出，為日本國內正版商品（日文包裝）\n・本商品為預購商品，下單後約 7〜14 天送達\n・下單前如有疑問，歡迎聊聊詢問"


def size_of(brand, model, pcs):
    if brand == 'BEVERLY' and model.startswith('1000M'):
        return '26×38cm（超小片）'
    if '-AC' in model:
        return '18.2×25.7cm' if pcs <= 208 else ('26×38cm' if pcs <= 300 else '38×53cm')
    if brand == 'YANOMAN' and model.startswith('36-'):
        return '25×25cm（正方形）'
    if brand == 'YANOMAN':
        return '50×75cm' if pcs >= 1000 else ('38×53cm' if pcs >= 500 else '26×38cm')
    if brand == 'APPLEONE':
        return '50×75cm' if pcs >= 1000 else ('38×53cm' if pcs >= 500 else '26×38cm')
    if brand == 'BEVERLY' and model.startswith('M8'):
        return '26×38cm（超小片）'
    if brand == 'BEVERLY':
        return '49×72cm' if pcs >= 1000 else ('38×53cm' if pcs >= 500 else '26×38cm')
    if brand == 'EPOCH' and model.startswith(('31-', '32-')):
        return '26×38cm（超小片）'
    if brand == 'EPOCH' and pcs <= 300:
        return '18.2×25.7cm' if pcs <= 108 else '26×38cm'
    if brand == 'EPOCH' and model.startswith('52-'):
        return '18.2×25.7cm（超小片）'
    if brand == 'EPOCH' and model.startswith('54-'):
        return '38×53cm（超小片）'
    if brand == 'EPOCH' or model.startswith('1000-'):
        return '50×75cm' if pcs >= 1000 else '38×53cm'
    if model.startswith('DS'):
        return '51.2×73.7cm' if pcs >= 1000 else '25×36cm'
    if brand == 'ENSKY' and pcs <= 300:
        return '18.2×25.7cm' if pcs <= 208 else '26×38cm'
    if brand == 'TENYO' and pcs == 300:
        return '30.5×43cm'
    if model.startswith('TPG'): return '38×53cm'
    if model.startswith(("DSG","DPG")): return "25×36cm"
    if pcs >= 950 and model.startswith('950'):
        return '34×102cm'
    return '51×73.5cm' if pcs >= 1000 else ('35×49cm' if brand == 'TENYO' else '38×53cm')


def main():
    bdir, okf, imgf, prefix = sys.argv[1:5]
    items = {i['model']: i for i in json.load(open(os.path.join(bdir, 'items.json')))}
    tcp = os.path.join(bdir, 'tc.json')
    tc = json.load(open(tcp)) if os.path.exists(tcp) else {}
    imgs = json.load(open(imgf))
    out = []
    for r in json.load(open(okf)):
        m = r[1]; it = items[m]
        work, theme = (it.get('work'), it.get('theme')) if it.get('work') else tc[m]
        b, pcs = it['brand'], it['pcs']
        p = I + f"p_{it['asin']}.jpg"
        if not os.path.exists(p):
            subprocess.run(['curl', '-sSfL', '-A', 'Mozilla/5.0', '-o', p, imgs[it['asin']]], check=True)
        name = f"【日本直送】{b} {work} 拼圖 {pcs}片「{theme}」{m}"
        if len(name) > 60:
            name = f"【日本直送】{b} {work} 拼圖 {pcs}片 {m}"
        extra = '（日本製・附拼圖膠與刮板）' if b in ('TENYO', 'EPOCH') and not m.startswith('DS') else ''
        desc = (f"日本 {b} 正版拼圖{extra}。\n・主題：{work}「{theme}」\n・型號：{m}\n・片數：{pcs}片\n"
                f"・完成尺寸：{size_of(b, m, pcs)}\n" + TAIL)
        big = pcs >= 950 and not m.startswith(('M8', '1000M', '31-', '32-'))
        out.append(dict(asin=it['asin'], brand=b, name=name[:60], model=m, price=r[4], kg=0.7 if big else 0.5,
                        size=[38, 27, 6] if big else [27, 19, 5], imgs=[p], desc=desc))
    inner = open(PW + 'add_brand_inner.js').read()
    for k in range(0, len(out), 7):
        s = ("async (page) => {\n const one = async (page, it) => {" + inner + "};\n const items = " +
             json.dumps(out[k:k + 7], ensure_ascii=False) +
             ";\n const res=[];\n for (const it of items) { let ok=false; for (let a=0;a<2&&!ok;a++) { try { res.push(it.model+(a?' (retry)':'')+' :: '+await one(page,it)); ok=true; } catch(e) { if (a) res.push('ERR '+it.model+' '+String(e.message).slice(0,120)); else await page.waitForTimeout(5000); } } await page.waitForTimeout(150000); }\n return res.join('\\n');\n}\n")
        open(PW + f'{prefix}_{k // 7}.js', 'w').write(s)
    for o in out:
        print(len(o['name']), o['name'], o['price'])
    print('scripts', (len(out) + 6) // 7)


if __name__ == '__main__':
    main()
