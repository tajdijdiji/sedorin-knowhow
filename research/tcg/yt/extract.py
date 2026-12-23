import sys, re, json, os, glob
KW = re.compile(r"([0-9０-９一二三四五六七八九十百千]+\s*(万|億|円|ドル|%|パーセント|割|倍|件|枚|個|BOX|ボックス)|利益率|月利|月商|年商|赤字|古物|偽物|関税|手数料|仕入れ先|販路|\$\d|profit|margin|ROI)"); KW0 = re.compile(r"(万|億|円|ドル|\$|利益|仕入|売上|月利|月商|年商|利益率|手数料|関税|PSA|鑑定|eBay|メルカリ|スニダン|買取|抽選|BOX|ボックス|パック|古物|赤字|失敗|リスク|偽物|profit|margin|\bfee|grade|PSA|cost|sold|bought|ROI|%|percent|tariff|duty|shipping)", re.I)
for f in sorted(glob.glob("tx/*.txt")):
    vid = os.path.basename(f)[:-4]
    try:
        d = json.load(open(f"info/{vid}.info.json")); head = f"{d['title']} | {d['channel']} | {d.get('upload_date')} | views {d.get('view_count')} | {int(d.get('duration',0)//60)}min"
    except Exception:
        head = vid
    lines = open(f).read().splitlines()
    keep = set()
    for i, l in enumerate(lines):
        if KW.search(l):
            keep.update([i-1, i, i+1])
    out = [lines[i] for i in sorted(k for k in keep if 0 <= k < len(lines))]
    with open(f"ex/{vid}.txt", "w") as o:
        o.write(f"# {vid} {head}\n" + "\n".join(out))
    print(vid, len(lines), "->", len(out))
