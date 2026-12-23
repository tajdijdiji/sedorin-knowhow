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
raw = [["B0BDLNWRHL",3480,"1000T-353","ウマ娘 ビジュアルアート(2)"],["B0CSYWCZSK",4283,"1000T-506","遊戯王 真紅眼の黒竜"],["B0B3MLWBVH",4700,"1000T-334","鬼滅の刃 遊郭編 コラージュ"],["B0B6ZQZ1B2",3180,"1000T-196","彼女、お借りします"],["B0BSQQ6TZH",3780,"1000T-364","ウマ娘 ビジュアルアート(3)"],["B09P556BHN",4900,"1000T-305","ウマ娘 キービジュアル"],["B0CSSGDJVG",3980,"1000T-501","藤子不二雄A 90周年"],["B09YRLMFMR",4000,"1000T-326","ドラゴンボール超 スーパーヒーロー"],["B07F3SPVKJ",4480,"1000T-107","ポケモン Akala Moonlight"],["B0C6TJYF8Z",3980,"1000T-378","ウマ娘 ビジュアルアート(7)"],["B0BWTN74XX",4200,"1000T-368","UniteUp!"],["B09QSH15LL",3980,"1000T-315","虹ヶ咲 vol.3"],["B099229739",3980,"1000T-185","虹ヶ咲 vol.2"],["B01HGJH6SQ",4480,"1000T-19","銀魂 信念の対決"],["B0BZPDW599",3640,"1000T-373","ウマ娘 ビジュアルアート(5)"],["B0B87V1KKX",2173,"1000-589","ONE PIECE FILM RED 麦わらの一味"],["B0F91466P6",1842,"500-705","ブルーロック 史上最もアツい戦い"],["B0HJC8JX8K",3075,"500-905","映画ちいかわ カレーを作ろう"],["B0DZCFPYW6",1700,"500-740","ドズル社 BBQ"],["B0G6SYK647",1842,"500-779","葬送のフリーレン(2)"],["B0C7KSTSJ6",1700,"500-548","ブルーロック 凪&玲王"],["B0CLZSN1YT",2222,"500-566","ゴジラ-1.0(2)"],["B0DHNYFRQ6",2272,"500-708","推しの子 絶対的エース"],["B0CKBD7BF8",1982,"500-561","葬送のフリーレン"],["B0FJY68RVF",2406,"500-758","チェンソーマン レゼ篇(2)"],["B0FFSN1ZTK",2317,"500-753","ポケモン メガ新しい冒険へ"],["B0CKVVDKWS",3260,"500-555","映画すみっコぐらし おしごと中"],["B0FHY1S2CP",2291,"500-759","葬送のフリーレン 一級魔法使い ホロ"],["B0FF1RQDRJ",2402,"500-751","メダリスト"],["B0CPSRRMRG",2900,"500-571","藤子F不二雄 90周年 ダンス"],["B09G9JB23L",2980,"500-392","転スラ 運命と共に"],["B0F9PDXVQS",2640,"500-744","ゴールデンカムイ 第七師団"],["B0921FPP4Y",2811,"500-378","ヒロアカ ライバルを超えろ"],["B0DXBF3G2D",2027,"500-730","ヒロアカ 決戦の時 ホロ"],["B0CQT7KSLP",2402,"500-569","ウマ娘 Season3"]]
rows = []
for a, c, m, t in raw:
    if m in seen:
        continue
    pcs = 1000 if m.startswith('1000') else 500
    rows.append(dict(model=m, asin=a, cost=c, brand='ENSKY', pcs=pcs, jp=t, prio=1 if pcs == 1000 else 2))
json.dump(rows, open('b13/items.json', 'w'), ensure_ascii=False, indent=0)
print(len(rows), 'new;', sum(r['prio'] == 1 for r in rows), 'with 1000 pieces')
