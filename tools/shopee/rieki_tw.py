#!/usr/bin/env python3
"""Shopee 台湾 1件の利益（円）

  python3 rieki_tw.py --twd 1200 --jpy 3000 --g 400
  python3 rieki_tw.py --twd 1200 --jpy 3000 --g 400 --daiko 400 --json

式
  売上_円   = 売値(台湾ドル) × 為替
  手数料    = 売上 × 15.25%（販売12.75%＋決済2.5%・2026-06-01改定の参考表。キャンペーン参加の追加手数料は含まない）
  SLS送料   = (70 + 10gを超える分 10gごと1.3) 台湾ドル × 為替（売り手負担分。買い手は別に45台湾ドル）
  出荷代行  = ShopeeKing の目安（封筒200／40サイズ280／60サイズ400／80サイズ600円・SLS倉庫までの送料込み）
  Payoneer  = 売上 × 2%（仮置き・未確認）
  利益      = 売上 − 手数料 − SLS送料 − 出荷代行 − Payoneer − 仕入れ
為替は open.er-api.com の当日値（取れなければ止まる）
台湾側: 完税価格2,000台湾ドル超は買い手に関税＋営業税5% → 高額品は売れにくい（利益には入れない・印を付ける）
"""
import sys, json, argparse, urllib.request

FEE = 0.1525
PAYONEER = 0.02
PREORDER_FEE = 0.02  # 越境セラーの予約販売注文に追加される手数料（2025-01-01〜、research/coupang_deep_20261102.md）


def fx():
    with urllib.request.urlopen("https://open.er-api.com/v6/latest/TWD", timeout=15) as r:
        d = json.load(r)
    if d.get("result") != "success":
        raise RuntimeError("為替が取れない")
    return d["rates"]["JPY"], d.get("time_last_update_utc")


def sls_twd(g):
    return 70 + max(0, -(-(g - 10) // 10)) * 1.3   # 10gを超える分は10g単位で切り上げ


def calc(twd, jpy, g, daiko=400, rate=None, preorder=True):
    if rate is None:
        rate, _ = fx()
    sale = twd * rate
    fee = sale * (FEE + (PREORDER_FEE if preorder else 0))
    sls = sls_twd(g) * rate
    pay = sale * PAYONEER
    profit = sale - fee - sls - daiko - pay - jpy
    return {"売値_台湾ドル": twd, "売上_円": round(sale), "手数料_円": round(fee), "SLS送料_円": round(sls),
            "出荷代行_円": daiko, "Payoneer_円": round(pay), "仕入れ_円": jpy, "利益_円": round(profit),
            "利益率": round(profit / sale, 3) if sale else None, "台湾の関税ライン超え": twd > 2000,
            "為替_1台湾ドル円": rate}


def selftest():
    r = calc(1200, 3000, 400, 400, rate=4.976, preorder=False)
    # 10/06 の手計算: 売上5,971・手数料911・SLS約601・Payoneer119 → 約940円
    ok = abs(r["利益_円"] - 940) <= 5 and r["SLS送料_円"] == round((70 + 39 * 1.3) * 4.976)
    print("selftest", "OK" if ok else "NG", r)
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    ap.add_argument("--twd", type=float, required=True)
    ap.add_argument("--jpy", type=float, required=True)
    ap.add_argument("--g", type=float, required=True)
    ap.add_argument("--daiko", type=float, default=400)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = calc(a.twd, a.jpy, a.g, a.daiko)
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else "\n".join(f"{k:>14} {v}" for k, v in r.items()))
