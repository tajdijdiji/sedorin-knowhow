# -*- coding: utf-8 -*-
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
I = './shopee-kit/images/'
urls = {'B0BK118X8W': 'https://m.media-amazon.com/images/I/81wIC9hZXoL._AC_SL1500_.jpg',
        'B0DBZCDGZN': 'https://m.media-amazon.com/images/I/81xDMix0QbL._AC_SL1500_.jpg',
        'B0FTFWDQ8X': 'https://m.media-amazon.com/images/I/61V59HfcjPL._AC_.jpg',
        'B0C9D1MZMH': 'https://m.media-amazon.com/images/I/81MBOjeVo9L._AC_SL1500_.jpg',
        'B076D3GJ7X': 'https://m.media-amazon.com/images/I/915aox2X9NL._AC_SL1500_.jpg',
        'B0B87V1KKX': 'https://m.media-amazon.com/images/I/91oUjzsKSiL._AC_SL1500_.jpg'}
for a, u in urls.items():
    subprocess.run(['curl', '-sSfL', '-A', 'Mozilla/5.0', '-o', I + f'p_{a}.jpg', u], check=True)
items = {i['model']: i for i in json.load(open('items.json'))}
ok = json.load(open('ok_title.json'))
b13 = {i['model']: i for i in json.load(open('../b13/items.json'))}
tc13 = json.load(open('../b13/tc.json'))
it = b13['1000-589']; it['work'], it['theme'] = tc13['1000-589']
items['1000-589'] = it
ok.append([0, '1000-589', 2173, 1040, 1039])
tail = "・商品從日本直接寄出，為日本國內正版商品（日文包裝）\n・本商品為預購商品，下單後約 7〜14 天送達\n・下單前如有疑問，歡迎聊聊詢問"
out = []
for r in ok:
    m = r[1]; it = items[m]
    size = '50×75cm' if m.startswith('1000-') else '51×73.5cm'
    name = f"【日本直送】ENSKY {it['work']} 拼圖 1000片「{it['theme']}」{m}"
    if len(name) > 60:
        name = f"【日本直送】ENSKY {it['work']} 拼圖 1000片 {m}"
    desc = f"日本 ENSKY 正版拼圖。\n・主題：{it['work']}「{it['theme']}」\n・型號：{m}\n・片數：1000片\n・完成尺寸：{size}\n" + tail
    out.append(dict(asin=it['asin'], brand='ENSKY', name=name[:60], model=m, price=r[4], kg=0.7, size=[38, 27, 6],
                    imgs=[I + f"p_{it['asin']}.jpg"], desc=desc))
json.dump(out, open('items_list2.json', 'w'), ensure_ascii=False, indent=1)
for o in out:
    print(len(o['name']), o['name'], o['price'])
inner = open('./.playwright-mcp/add_brand_inner.js').read()
s = ("async (page) => {\n const one = async (page, it) => {" + inner + "};\n const items = " + json.dumps(out, ensure_ascii=False) +
     ";\n const res=[];\n for (const it of items) { try { res.push(it.model+' :: '+await one(page,it)); } catch(e) { res.push('ERR '+it.model+' '+String(e.message).slice(0,120)); } await page.waitForTimeout(150000); }\n return res.join('\\n');\n}\n")
open('./.playwright-mcp/b12_add_2.js', 'w').write(s)
