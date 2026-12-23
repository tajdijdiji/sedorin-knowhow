#!/usr/bin/env python3
"""Build the two brand-approval (出品許可) files, following the massu method
adapted to our rules (see ../ungate_playbook.md).

Usage:
  python3 make_ungate_docs.py config.json

config.json example:
{
  "brand": "Iris Ohyama",              # exactly as Seller Central shows it
  "store": "ヨドバシ",                  # shop name for the file name
  "asin": "B01MXYWWZA",
  "jan": "4905009777327",
  "product": "アイリスオーヤマ 保冷剤 ソフト CKF-150 【10個セット】",
  "qty_amount": "10個 ／ 合計 ¥880（税込） ご注文番号 [番号]（2026/11/14）",
  "shop_url": "https://www.yodobashi.com/",
  "shop_company": "株式会社ヨドバシカメラ（東京都新宿区新宿5-3-1）",
  "shop_company_url": "https://www.yodobashi.com/ec/sitepolicy/businessdeal/index.html",
  "receipt_pdfs": ["/abs/receipt.pdf", "/abs/order_detail.pdf"],   # unaltered originals
  "photos": ["/abs/front.jpg", "/abs/back.jpg", "/abs/barcode.jpg"],
  "amazon_screenshot": "/abs/amazon_ASIN.png",
  "out_dir": "/abs/submit_<brand>"
}
Outputs:
  <out_dir>/<brand> 領収書 <store>.pdf      (receipts -> photos)
  <out_dir>/<brand> 領収書 補助書類.html    (print to PDF with Playwright page.pdf)
"""
import base64, io, json, os, sys
from PIL import Image, ImageOps
from pypdf import PdfReader, PdfWriter

OWNER = {
    "name": "[オーナー名]（[オーナー名]）",
    "store_name": "[ショップ名]",
    "address": "[郵便番号] 岡山県[登録住所]",  # Seller Central registered address
}


def img_pdf(path, maxw=1600):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)))
    b = io.BytesIO()
    im.save(b, "PDF", resolution=150, quality=85)
    b.seek(0)
    return PdfReader(b)


def main(cfg_path):
    c = json.load(open(cfg_path))
    os.makedirs(c["out_dir"], exist_ok=True)
    w = PdfWriter()
    for f in c["receipt_pdfs"]:
        for p in PdfReader(f).pages:
            w.add_page(p)
    for f in c["photos"]:
        for p in img_pdf(f).pages:
            w.add_page(p)
    receipt_out = os.path.join(c["out_dir"], f'{c["brand"]} 領収書 {c["store"]}.pdf')
    w.write(receipt_out)

    img = base64.b64encode(open(c["amazon_screenshot"], "rb").read()).decode()
    rows = [
        ("申請者氏名", OWNER["name"]),
        ("ストア名", OWNER["store_name"]),
        ("郵便番号・住所", OWNER["address"]),
        ("申請商品", c["product"]),
        ("ASIN", c["asin"]),
        ("JANコード", f'{c["jan"]}（領収書・商品のバーコードと同じ）'),
        ("Amazon商品ページ", f'https://www.amazon.co.jp/dp/{c["asin"]}'),
        ("購入数量・金額", c["qty_amount"]),
        ("購入店舗（公式サイト）", f'{c["store"]}　{c["shop_url"]}'),
        ("店舗の運営会社", f'{c["shop_company"]}<br>{c["shop_company_url"]}'),
    ]
    tr = "\n".join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in rows)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{font-family:'Hiragino Sans','Hiragino Kaku Gothic ProN',sans-serif;font-size:12pt;margin:0}}
h1{{font-size:17pt;margin:0 0 10px}} table{{border-collapse:collapse;width:100%;margin:8px 0}}
td{{border:1px solid #444;padding:5px 8px;vertical-align:top}} td.k{{width:32%;background:#f0f0f0;font-weight:bold}}
img{{width:100%;border:1px solid #888;margin-top:6px}}</style></head><body>
<h1>出品許可申請 補助書類（ブランド: {c["brand"]}）</h1>
<table>{tr}</table>
<div><b>Amazon商品ページ（スクリーンショット）</b></div>
<img src="data:image/png;base64,{img}">
</body></html>"""
    html_out = os.path.join(c["out_dir"], f'{c["brand"]} 領収書 補助書類.html')
    open(html_out, "w").write(html)
    print(receipt_out)
    print(html_out)
    print("Next: page.pdf() the HTML to the same name with .pdf (A4, 15mm margins).")


if __name__ == "__main__":
    main(sys.argv[1])
