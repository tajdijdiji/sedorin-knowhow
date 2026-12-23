import re,html,json,sys,time,subprocess,urllib.parse,datetime
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
BAD=['中古','訳あり','箱傷','箱イタミ','減額','未使用品','展示','ジャンク','アウトレット','海外','並行','保証書印','開封','傷あり','キズ','難あり','リファービッシュ','整備済','レンタル','ケース','カバー','フィルム','保護','スタンド','充電器','ソフト単品']
def get(url):
    r=subprocess.run(['curl','-sL','-m','40','-A',UA,url],capture_output=True)
    return r.stdout.decode('utf-8','ignore')
def rakuten(q):
    s=get('https://search.rakuten.co.jp/search/mall/'+urllib.parse.quote(q)+'/?s=2&used=0&nitem='+urllib.parse.quote('中古 訳あり ジャンク'))
    out=[]
    for c in s.split('class="dui-card searchresultitem')[1:]:
        t=re.search(r'class="title--2KRhr[^"]*"[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',c,re.S)
        if not t: continue
        title=html.unescape(re.sub(r'<[^>]+>','',t.group(2))).strip()
        p=re.search(r'class="price--[^"]*"[^>]*>(.*?)</div>',c,re.S)
        price=re.sub(r'\D','',re.sub(r'<[^>]+>','',p.group(1)).split('円')[0]) if p else ''
        pt=re.search(r'\(\s*(\d+)\s*倍\s*\)',re.sub(r'<[^>]+>',' ',c))
        ship='送料無料' in c
        out.append(dict(src='楽天',title=title,price=int(price) if price else None,mult=int(pt.group(1)) if pt else None,free=ship,url=t.group(1).split('?')[0]))
    return out
def yahoo(q):
    s=get('https://shopping.yahoo.co.jp/search?p='+urllib.parse.quote(q)+'&X=2&used=2')
    out=[]
    for m in re.finditer(r'"@type":"Product","name":"(.*?)","url":"(.*?)".*?"price":(\d+)',s):
        out.append(dict(src='Yahoo',title=m.group(1),price=int(m.group(3)),url=m.group(2)))
    return out
def ok(t,must):
    if any(b in t for b in BAD): return False
    return all(m.lower() in t.lower() for m in must)
items=json.load(open(sys.argv[1]))
res=[]
for it in items:
    row=dict(it); row['time']=datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    for name,fn in (('rk',rakuten),('yh',yahoo)):
        try: lst=fn(it['q'])
        except Exception as e: lst=[]
        good=[x for x in lst if x['price'] and x['price']>=0.6*it['buy'] and ok(x['title'],it.get('must',[]))]
        good.sort(key=lambda x:x['price'])
        row[name]=good[:3]; row[name+'_n']=len(lst)
        time.sleep(7)
    res.append(row)
    b=[x for x in row['rk']+row['yh']]
    b.sort(key=lambda x:x['price'])
    print(it['name'],it['buy'],'|',[(x['src'],x['price'],x.get('mult'),x['title'][:40]) for x in b[:3]],flush=True)
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
