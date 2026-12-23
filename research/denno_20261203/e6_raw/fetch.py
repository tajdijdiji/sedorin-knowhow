import sys, json, re, time, urllib.request, urllib.parse, statistics, html
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
OUT=sys.argv[1]
def get(url):
    time.sleep(3.5)
    r=urllib.request.Request(url,headers={"User-Agent":UA,"Accept-Language":"ja"})
    return urllib.request.urlopen(r,timeout=30).read().decode("utf-8","replace")
def yahoo(q):
    s=get("https://auctions.yahoo.co.jp/closedsearch/closedsearch?n=100&p="+urllib.parse.quote(q))
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',s,re.S)
    items=[]
    def walk(o):
        if isinstance(o,dict):
            if "auctionId" in o and "price" in o and "title" in o:
                items.append({k:o.get(k) for k in ("auctionId","title","price","bidCount","endTime")})
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    if m: walk(json.loads(m.group(1)))
    seen=set(); res=[]
    for i in items:
        if i["auctionId"] in seen: continue
        seen.add(i["auctionId"]); res.append(i)
    tot=re.search(r'約?([0-9,]+)件',s)
    return {"q":q,"total_text":tot.group(0) if tot else None,"items":res}
def netmall(q):
    s=get("https://netmall.hardoff.co.jp/search/?s=1&q="+urllib.parse.quote(q))
    res=[]
    for p in s.split('itemcolmn_item')[1:]:
        u=re.search(r'href="(/product/\d+/?)"',p)
        txt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',p[:3000]))).strip()
        pr=re.search(r'([0-9,]+)\s*円',txt)
        res.append({"url":"https://netmall.hardoff.co.jp"+u.group(1) if u else None,"text":txt[:120],"price":int(pr.group(1).replace(",","")) if pr else None})
    return {"q":q,"items":res}
data={}
for line in sys.stdin:
    kind,q=line.rstrip("\n").split("\t")
    try:
        data[kind+":"+q]=yahoo(q) if kind=="y" else netmall(q)
    except Exception as e:
        data[kind+":"+q]={"error":str(e)}
    print(kind,q,len(data[kind+":"+q].get("items",[])),file=sys.stderr)
json.dump(data,open(OUT,"w"),ensure_ascii=False,indent=1)
