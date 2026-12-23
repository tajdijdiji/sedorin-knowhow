import json,urllib.request,urllib.parse,statistics,csv,sys,time
Q={1:"吉伊卡哇 Play Charm 玩偶",2:"美樂蒂 玩偶 S 三麗鷗 日本",3:"美樂蒂 玩偶 M 三麗鷗 日本",4:"酷洛米 玩偶 まっくろ",5:"傑尼龜 ALL STAR 玩偶 S",6:"卡比 Mocchi 玩偶 S",7:"哆啦A夢 玩偶 Sekiguchi",8:"SPY×FAMILY 彭德 玩偶 Preciality",
9:"吉伊卡哇 透視 壓克力立牌 全5種",10:"咒術迴戰 懷玉 玉折 壓克力立牌 五條 夏油",11:"排球少年 カラパレ 徽章 盒玩",12:"吉伊卡哇 收納包 CK-127",13:"三麗鷗 雙拉鍊 筆袋",
14:"THEORAMA SOUL 索隆",15:"Luminasta 鬼滅之刃 蝴蝶忍",16:"黏土人 栗子饅頭 吉伊卡哇",17:"HGUC 老虎改 B3",18:"HG 鋼彈ZERO XARX",19:"RG RX-78-2 Ver.2.0",20:"RG 夏亞專用薩克",21:"30MM 澤諾瓦爾特",
22:"TOMICA PREMIUM unlimited 10 Celica XX",23:"TOMICA PREMIUM Racing GR GT3",24:"PLARAIL 金太郎",25:"森林家族 S-73",26:"莉卡娃娃 LD-01",27:"戰鬥陀螺X UX-03",28:"戰鬥陀螺X UX-19",29:"Moncolle 御三家 豐緣 30周年",30:"怪獸系列 哥吉拉 2026",
31:"寶可夢 卡盒 超級甲賀忍蛙",32:"寶可夢 卡套 皮卡丘與雷",33:"魔女宅急便 拼圖 1000片 1000C-205",34:"MSXE510005",35:"JJ15-10C",36:"M5KH1P 酷特鉛筆",37:"LFBK230EF10L",38:"mt 紙膠帶 10色 MT10P003R",39:"ほぼ日 2027 weeks",
40:"曲木便當盒 漆 みよし",41:"有田燒 飯碗 5入 清秀窯",42:"今治毛巾 3入 Bloom",43:"かまわぬ 手拭",44:"風呂敷 綿 100cm",45:"若狹塗 筷子 夫妻",46:"親子口金包 和柄",47:"關孫六 指甲刀 Type102",48:"貝印 熊野筆 眼影刷 3支",49:"岩鑄 鐵瓶 急須 3型新アラレ"}
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'});return json.load(urllib.request.urlopen(req,timeout=20))
rows=list(csv.reader(open('shopee_tw_candidates_20261022.csv',encoding='utf-8')))
hdr,body=rows[0],rows[1:]
out=[]
for r in body:
    n=int(r[0]);q=Q[n]
    try:
        s=get("https://rtapi.ruten.com.tw/api/search/v3/index.php/core/prod?"+urllib.parse.urlencode({'q':q,'type':'direct','sort':'rnk/dc','limit':15,'offset':1}))
        ids=[x['Id'] for x in s.get('Rows',[])]
        prices=[];sold=0;names=[]
        if ids:
            d=get("https://rtapi.ruten.com.tw/api/prod/v2/index.php/prod?id="+",".join(ids))
            for x in d:
                pr=x.get('PriceRange') or [None];p=pr[0]
                if p and p>0: prices.append(p);sold+=x.get('SoldQty') or 0;names.append((p,x.get('SoldQty'),x.get('ProdName','')[:40]))
        med=statistics.median(prices) if prices else None
        out.append(r+[s.get('TotalRows',0),med,min(prices) if prices else None,sold,names[0][2] if names else ''])
    except Exception as e:
        out.append(r+['ERR',None,None,0,str(e)[:40]])
    time.sleep(0.4)
json.dump(out,open('ruten_out.json','w'),ensure_ascii=False)
for o in out: print(o[0],o[2][:22],'| need',o[9],'| ruten med',o[16],'min',o[17],'hits',o[15],'sold',o[18])
