"""見込み利益リスト画像（商品名ぼかし）
使い方: python3 make_list.py items.json out.png
items.json: {"checked": "...", "note": "...", "items": [{"name","buy","sell"}]}
利益 = 相場×0.9 − 送料800 − 仕入れ（送料込み）
"""
import json, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = '/System/Library/Fonts/ヒラギノ角ゴシック W{}.ttc'
def font(w, s): return ImageFont.truetype(F.format(w), s)
GREEN, ORANGE, INK, GRAY = (76, 170, 120), (230, 120, 50), (30, 35, 45), (110, 115, 125)

HIDE_PLATFORM = True  # 「メルカリ相場」の「メルカリ」をぼかす（オーナー 12/08）

def profit(it): return int(it['sell'] * 0.9 - 800 - it['buy'])

def main(src, out):
    d0 = json.load(open(src))
    items = sorted(d0['items'], key=profit, reverse=True)
    W, rowh, top = 1180, 115, 260
    H = top + rowh * len(items) + 60 + 150
    img = Image.new('RGB', (W, H), (246, 250, 246))
    d = ImageDraw.Draw(img)
    # summary cards
    total = sum(profit(i) for i in items)
    d.rounded_rectangle((52, 28, 432, 212), 22, fill='white', outline=GREEN, width=4)
    d.text((86, 58), '見つかった商品', font=font(6, 28), fill=GRAY)
    d.text((86, 100), str(len(items)), font=font(8, 92), fill=INK)
    tw = d.textlength(str(len(items)), font=font(8, 92))
    d.text((90 + tw, 150), '個', font=font(7, 38), fill=INK)
    d.rounded_rectangle((458, 28, 1126, 212), 22, fill='white', outline=ORANGE, width=4)
    d.text((492, 58), '見込み利益の合計', font=font(6, 28), fill=GRAY)
    t = f'+{total:,}'
    d.text((488, 100), t, font=font(8, 92), fill=ORANGE)
    d.text((498 + d.textlength(t, font=font(8, 92)), 150), '円', font=font(7, 38), fill=ORANGE)
    # list card
    d.rounded_rectangle((52, top - 20, 1126, top + rowh * len(items) + 20), 26, fill='white')
    medal = {0: (240, 205, 80), 1: (225, 228, 232), 2: (240, 160, 90)}
    for k, it in enumerate(items):
        y = top + k * rowh
        cx, cy = 110, y + rowh // 2
        d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), fill=medal.get(k, (236, 238, 241)))
        d.text((cx, cy), str(k + 1), font=font(6, 30), fill=INK, anchor='mm')
        # blurred name
        layer = Image.new('RGB', (620, 46), 'white')
        ImageDraw.Draw(layer).text((0, 4), it['name'], font=font(6, 30), fill=(90, 95, 105))
        img.paste(layer.filter(ImageFilter.GaussianBlur(6)), (160, y + 14))
        line = [('仕入れ ', font(5, 28), GRAY), (f"{it['buy']:,}", font(7, 30), INK), ('円  →  ', font(5, 26), GRAY),
                ('メルカリ相場 ', font(5, 28), GRAY), (f"{it['sell']:,}", font(7, 30), INK), ('円', font(5, 26), GRAY)]
        x = 160
        for s, f, c in line:
            if HIDE_PLATFORM and s.startswith('メルカリ'):
                w = int(d.textlength('メルカリ', font=f)) + 6
                patch = Image.new('RGB', (w, 44), 'white')
                ImageDraw.Draw(patch).text((2, 34), 'メルカリ', font=f, fill=c, anchor='ls')
                img.paste(patch.filter(ImageFilter.GaussianBlur(5)), (int(x), y + 48))
                x += w
                s = s[len('メルカリ'):]
            d.text((x, y + 82), s, font=f, fill=GREEN if s.strip() == '→' else c, anchor='ls')
            x += d.textlength(s, font=f)
        p = f'+{profit(it):,}円'
        d.rounded_rectangle((890, cy - 36, 1096, cy + 36), 36, fill=GREEN)
        d.text((993, cy), p, font=font(7, 36), fill='white', anchor='mm')
        if k < len(items) - 1:
            for xx in range(80, 1100, 14):
                d.line((xx, y + rowh, xx + 6, y + rowh), fill=(220, 235, 225), width=2)
    # footnote
    fy = top + rowh * len(items) + 50
    notes = [d0['checked'], *d0['note']]
    if HIDE_PLATFORM:
        notes = [n.replace('メルカリ売り切れ', '売れた値段').replace('メルカリ相場', '相場') for n in notes]
    for i, s in enumerate(notes):
        d.text((60, fy + i * 30), s, font=font(4, 21), fill=GRAY)
    img.save(out)
    print(out, total)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
