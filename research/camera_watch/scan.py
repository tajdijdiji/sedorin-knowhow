import sys, json, re, time, urllib.request, urllib.parse
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
def get(url):
    time.sleep(5)
    r=urllib.request.Request(url,headers={"User-Agent":UA,"Accept-Language":"ja"})
    return urllib.request.urlopen(r,timeout=30).read().decode("utf-8","replace")
def search(q):
    s=get("https://auctions.yahoo.co.jp/search/search?n=100&p="+urllib.parse.quote(q))
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',s,re.S)
    items=[]
    def walk(o):
        if isinstance(o,dict):
            if "auctionId" in o and "price" in o and "title" in o:
                items.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    if m: walk(json.loads(m.group(1)))
    seen=set(); res=[]
    for i in items:
        if i["auctionId"] in seen: continue
        seen.add(i["auctionId"]); res.append(i)
    return res, bool(m)
out={}
for q in sys.argv[2:]:
    res,ok=search(q); out[q]=res
    print(q,ok,len(res),file=sys.stderr)
json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False,indent=1,default=str)
