# -*- coding: utf-8 -*-
import json, glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
seen = set()
for f in glob.glob('*/items*.json') + glob.glob('*.json'):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if isinstance(d, dict):
        d = d.get('rows', [])
    for x in d if isinstance(d, list) else []:
        if isinstance(x, dict) and x.get('model'):
            seen.add(x['model'])
# model, asin, cost, brand, pcs, 作品名(繁体字), テーマ
raw = [
 ["12-710s","B0H6HKK36F",3504,"EPOCH",1000,"名偵探柯南","書架 Bookshelf"],
 ["12-709s","B0GXHJLCP7",2733,"EPOCH",1000,"史努比 PEANUTS","遊樂園"],
 ["12-711s","B0HF3GLM42",3155,"EPOCH",1000,"史努比 PEANUTS","史努比在瑞士"],
 ["12-617s","B0G2WZBW9X",2973,"EPOCH",1000,"葬送的芙莉蓮","悠久的魔法使"],
 ["12-615s","B0D9PXHPBK",2873,"EPOCH",1000,"葬送的芙莉蓮","角色場景"],
 ["12-707s","B0GFM6223J",3100,"EPOCH",1000,"藥師少女的獨語","角色場景"],
 ["13-400s","B0DDSRFR58",2738,"EPOCH",1000,"名偵探柯南","角色場景"],
 ["12-605s","B0CTJGMM9D",2509,"EPOCH",1000,"史努比 PEANUTS","史努比在日本"],
 ["12-601s","B0BZH1J9T6",3535,"EPOCH",1000,"史努比 PEANUTS","水族館"],
 ["12-701s","B0D1K4TZQD",2345,"EPOCH",1000,"名偵探柯南","黃昏時的對峙"],
 ["12-525s","B0BV9PHNW7",3600,"EPOCH",1000,"超級瑪利歐","蘑菇王國"],
 ["97-713s","B0H6HF1D2J",3636,"EPOCH",1000,"迪士尼 小熊維尼","月光蜂蜜 拼貼裝飾"],
 ["12-603s","B0CTJG2FPR",3427,"EPOCH",1000,"名偵探柯南","古董房間"],
 ["12-612s","B0CTB7582W",3302,"EPOCH",1000,"彼得兔","花園野餐"],
 ["12-523s","B0BRRD1MWK",5980,"EPOCH",1000,"侏羅紀世界","歡迎來到侏羅紀公園"],
 ["54-901s","B0HF3XMD8V",2491,"EPOCH",2000,"鬼滅之刃","大集合 超小片"],
 ["1000-112","B0FR1N24H1",3960,"BEVERLY",1000,"拉拉熊 動畫","迎接"],
 ["1000-125","B0FNLZS7SS",2897,"BEVERLY",1000,"三麗鷗","閃亮點心時間"],
 ["1000-024","B0C148CYFR",3800,"BEVERLY",1000,"機動戰士鋼彈 水星的魔女","Season2 前導視覺"],
 ["31-532","B09KPNHXXY",2500,"BEVERLY",1000,"魯邦三世 PART6","那個事件背後另有隱情"],
 ["1000-007","B0BJD5111D",1998,"BEVERLY",1000,"東京卍復仇者","聖夜決戰篇"],
 ["M81-731","B08QVJWVNL",1700,"BEVERLY",1000,"威利在哪裡","深海潛水員 超小片"],
 ["M81-726","B0877657C5",1609,"BEVERLY",1000,"威利在哪裡","假日遊樂園 超小片"],
]
rows = []
for m, a, c, b, p, w, t in raw:
    if m in seen:
        continue
    rows.append(dict(model=m, asin=a, cost=c, brand=b, pcs=p, work=w, theme=t))
json.dump(rows, open('b14/items.json', 'w'), ensure_ascii=False, indent=0)
print(len(rows), 'new of', len(raw))
