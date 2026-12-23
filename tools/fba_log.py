#!/usr/bin/env python3
"""Amazon FBA の毎日の記録（仕入れ・売上・作業時間）。商品として売るときの実績の根拠。
置き場所は絶対パスで固定: ./records/
使い方:
  python3 fba_log.py buy  <ASIN> <商品名> <個数> <1個の仕入れ値> <仕入れ先> [見込み売値]
  python3 fba_log.py sell <ASIN> <個数> <1個の売値> <Amazon手数料合計> [FBA送料など]
  python3 fba_log.py time <分> <作業内容>
  python3 fba_log.py summary [YYYY-MM]
"""
import csv, sys, os
from datetime import datetime, timezone, timedelta

BASE = "./records"
JST = timezone(timedelta(hours=9))
FILES = {
    "buy":  ("purchases.csv", ["日時", "ASIN", "商品名", "個数", "単価", "合計", "仕入れ先", "見込み売値"]),
    "sell": ("sales.csv",     ["日時", "ASIN", "個数", "単価", "売上", "Amazon手数料", "その他経費", "入金見込み"]),
    "time": ("worktime.csv",  ["日時", "分", "作業内容"]),
}

def now():
    return datetime.now(JST).strftime("%Y-%m-%d %H:%M")

def append(kind, row):
    name, header = FILES[kind]
    path = os.path.join(BASE, name)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(header)
        w.writerow(row)
    print(f"記録しました: {path} → {row}")

def read(kind):
    path = os.path.join(BASE, FILES[kind][0])
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def summary(month=None):
    pick = lambda rows: [r for r in rows if not month or r["日時"].startswith(month)]
    buys, sells, times = pick(read("buy")), pick(read("sell")), pick(read("time"))
    cost = sum(int(r["合計"]) for r in buys)
    sales = sum(int(r["売上"]) for r in sells)
    payout = sum(int(r["入金見込み"]) for r in sells)
    # 売れた分の原価 = その ASIN の平均仕入れ単価 × 売れた個数（全期間の仕入れから）
    allbuys = read("buy")
    avg = {}
    for r in allbuys:
        q, t = avg.get(r["ASIN"], (0, 0))
        avg[r["ASIN"]] = (q + int(r["個数"]), t + int(r["合計"]))
    cogs = 0
    unknown = []
    for r in sells:
        q, t = avg.get(r["ASIN"], (0, 0))
        if q:
            cogs += round(t / q * int(r["個数"]))
        else:
            unknown.append(r["ASIN"])
    profit = payout - cogs
    minutes = sum(int(r["分"]) for r in times)
    print(f"=== 集計 {month or '全期間'}（{now()} JST 時点）===")
    print(f"仕入れ: {len(buys)}件 合計 {cost:,}円")
    print(f"売上:   {len(sells)}件 合計 {sales:,}円 / 入金見込み {payout:,}円")
    print(f"売れた分の原価: {cogs:,}円")
    print(f"利益（入金見込み − 売れた分の原価）: {profit:,}円")
    print(f"作業時間: {minutes}分（{minutes/60:.1f}時間）" + (f" / 時給換算 {profit/(minutes/60):,.0f}円" if minutes else ""))
    if unknown:
        print(f"注意: 仕入れ記録が無いASINの販売あり → {sorted(set(unknown))}")

def main(a):
    if not a:
        print(__doc__); return 1
    k = a[0]
    if k == "buy" and len(a) >= 6:
        asin, name, qty, unit, src = a[1], a[2], int(a[3]), int(a[4]), a[5]
        append("buy", [now(), asin, name, qty, unit, qty * unit, src, a[6] if len(a) > 6 else ""])
    elif k == "sell" and len(a) >= 5:
        asin, qty, unit, fee = a[1], int(a[2]), int(a[3]), int(a[4])
        other = int(a[5]) if len(a) > 5 else 0
        append("sell", [now(), asin, qty, unit, qty * unit, fee, other, qty * unit - fee - other])
    elif k == "time" and len(a) >= 3:
        append("time", [now(), int(a[1]), " ".join(a[2:])])
    elif k == "summary":
        summary(a[1] if len(a) > 1 else None)
    else:
        print(__doc__); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
