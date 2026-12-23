import json,urllib.request,urllib.parse,statistics,time,sys
sys.path.insert(0,'../../../shopee-kit')
import rieki_tw as R
rate,ts=R.fx()
# (名前, ASIN, 仕入れ円, 重さg, 台湾検索語)
items=[
("紅の豚 サボイア空へ 1000P","B09KV36QD1",2581,700,"紅豬 拼圖 1000"),
("トトロとおひるね 1000P","B0002YMZSY",2173,700,"龍貓 拼圖 1000 午睡"),
("千と千尋 油屋 1000P","B0002YN010",3022,700,"神隱少女 拼圖 1000 油屋"),
("ハウル 洗濯完了 1000P","B003UTGIUE",2236,700,"霍爾 拼圖 1000 洗衣"),
("魔女の宅急便 コリコの町 1000P","B0002YN1D2",2318,700,"魔女宅急便 拼圖 1000"),
("もののけ姫 ポスター 1000P","B0B77662Z4",2522,600,"魔法公主 拼圖 1000"),
("ドラえもん ぬいぐるみS","B0BNZY67KM",2197,200,"哆啦A夢 Sekiguchi 玩偶"),
("モンチッチ プレミアムスタンダードS","B0F1SBT5ZQ",2366,150,"Monchhichi 夢奇奇 S"),
("ほぼ日手帳 2027 オリジナル","B0H1L3VM3Z",2889,350,"Hobonichi 2027"),
("MDノート A5 無罫","B0G5NCXWRR",1205,300,"MIDORI MD notebook A5"),
("呉竹 万年毛筆 写経用","B01BF3Q3I8",682,40,"吳竹 萬年毛筆"),
("山形工房 けん玉 大空","B077GNMXJM",2100,200,"大空 劍玉"),
("中川政七 花ふきん","B0BT19KJ42",1120,60,"中川政七 花布巾"),
("HGUC NT-1 アレックス","B07XH9FDHC",1880,300,"HGUC NT-1 亞雷克斯"),
("HG ガンダムエアリアル","B0B71XBLQZ",1382,300,"HG 風靈鋼彈"),
("30MM エグザビークル 水中探索","B0GMMN3LMK",1580,250,"30MM 載具 水中"),
("ナノブロック ピカチュウDX","B07GQDZ6G4",2009,250,"nanoblock 皮卡丘 DX"),
]
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
def ag(g): return 200 if g<=100 else 280 if g<=250 else 400 if g<=500 else 600 if g<=900 else 800
out=[]
for n,asin,cost,g,q in items:
    try:
        s=get("https://rtapi.ruten.com.tw/api/search/v3/index.php/core/prod?"+urllib.parse.urlencode({'q':q,'type':'direct','sort':'rnk/dc','limit':20,'offset':1}))
        ids=[x['Id'] for x in s.get('Rows',[])]
        ps=[];sold=0;ex=[]
        if ids:
            for x in get("https://rtapi.ruten.com.tw/api/prod/v2/index.php/prod?id="+",".join(ids)):
                p=(x.get('PriceRange') or [None])[0]
                if p and p>0: ps.append(p); sold+=x.get('SoldQty') or 0; ex.append(f"{p}:{x.get('SoldQty')}:{x.get('ProdName','')[:30]}")
        # 部品・小物の安値を除くため、仕入れ値の台湾ドル換算の半分未満は捨てる
        floor=cost/rate*0.5
        ps2=[p for p in ps if p>=floor]
        med=statistics.median(ps2) if ps2 else None
        c=R.calc(round(med*0.95),cost,g,ag(g),rate=rate) if med else None
        out.append(dict(name=n,asin=asin,cost=cost,g=g,hits=s.get('TotalRows',0),n=len(ps2),med=med,sold=sold,price=round(med*0.95) if med else None,profit=c['利益_円'] if c else None,margin=c['利益率'] if c else None,ex=ex[:3]))
    except Exception as e:
        out.append(dict(name=n,err=str(e)[:60]))
    time.sleep(0.5)
json.dump(dict(rate=rate,ts=ts,rows=out),open('out.json','w'),ensure_ascii=False,indent=1)
for o in sorted(out,key=lambda o:-(o.get('profit') or -9e9)):
    print(f"{str(o.get('profit')):>6}円 {str(o.get('margin')):>6} | {o['name'][:24]:<24} | 仕入{o.get('cost')} | 台湾中央{o.get('med')} n{o.get('n')} 売{o.get('sold')} | 例 {o.get('ex',[''])[:1]}")
print('rate',rate,ts)
