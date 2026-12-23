"""利益画像を作る（商品名を隠す版）
使い方: python3 make.py  → out/sample_finepix.png
masks: (x1,y1,x2,y2,'box'|'blur') 元画像の座標
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os

F = '/System/Library/Fonts/ヒラギノ角ゴシック W{}.ttc'
def font(w, s): return ImageFont.truetype(F.format(w), s)

def mask(img, regions):
    # kind: 'box'=商品名の黒帯, 'plain'=文字なし黒帯（出品者名など）, 'blur'=ぼかし
    img = img.convert('RGB')
    d = ImageDraw.Draw(img)
    for x1, y1, x2, y2, kind in regions:
        if kind == 'blur':
            r = img.crop((x1, y1, x2, y2)).filter(ImageFilter.GaussianBlur(7))
            img.paste(r, (x1, y1))
        else:
            d.rounded_rectangle((x1, y1, x2, y2), 6, fill=(40, 40, 40))
            f = font(6, max(12, min(28, (y2 - y1) - 8)))
            t = '商品名は非公開'
            tw = d.textlength(t, font=f)
            if kind == 'box' and tw < (x2 - x1) - 10:
                d.text(((x1 + x2 - tw) / 2, (y1 + y2) / 2), t, font=f, fill=(255, 255, 255), anchor='lm')
    return img

def fit(img, h):
    return img.resize((int(img.width * h / img.height), h), Image.LANCZOS)

def build(buy_img, sell_img, buy_label, sell_label, buy_price, sell_price, profit, notes, out):
    W, H = 1600, 1000
    c = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(c)
    # header
    d.rectangle((0, 0, W, 110), fill=(20, 20, 20))
    d.text((W / 2, 55), '同じ商品で、この差。', font=font(8, 56), fill=(255, 255, 255), anchor='mm')
    # panels
    ph = 600
    a = fit(buy_img, ph); b = fit(sell_img, ph)
    gap = 120
    total = a.width + gap + b.width
    if total > W - 60:
        s = (W - 60 - gap) / (a.width + b.width)
        a = fit(buy_img, int(ph * s)); b = fit(sell_img, int(ph * s)); ph = a.height
        total = a.width + gap + b.width
    x0 = (W - total) // 2; y0 = 175
    d.text((x0 + a.width / 2, 145), buy_label, font=font(7, 34), fill=(200, 30, 30), anchor='mm')
    d.text((x0 + a.width + gap + b.width / 2, 145), sell_label, font=font(7, 34), fill=(20, 120, 40), anchor='mm')
    c.paste(a, (x0, y0)); c.paste(b, (x0 + a.width + gap, y0))
    d.rectangle((x0, y0, x0 + a.width, y0 + ph), outline=(200, 200, 200), width=2)
    d.rectangle((x0 + a.width + gap, y0, x0 + a.width + gap + b.width, y0 + ph), outline=(200, 200, 200), width=2)
    # arrow
    ax = x0 + a.width + gap / 2; ay = y0 + ph / 2
    d.polygon([(ax - 40, ay - 30), (ax + 10, ay - 30), (ax + 10, ay - 55), (ax + 50, ay), (ax + 10, ay + 55), (ax + 10, ay + 30), (ax - 40, ay + 30)], fill=(255, 140, 0))
    # bottom bar
    by = y0 + ph + 25
    d.rounded_rectangle((40, by, W - 40, H - 30), 18, fill=(255, 245, 220), outline=(255, 140, 0), width=4)
    d.text((80, by + 24), f'仕入れ {buy_price}　→　売れた値 {sell_price}', font=font(7, 36), fill=(30, 30, 30))
    d.text((80, by + 100), notes, font=font(4, 22), fill=(90, 90, 90), anchor='lm')
    d.text((W - 80, by + 100), profit, font=font(9, 66), fill=(220, 30, 30), anchor='rm')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    c.save(out)
    return out

if __name__ == '__main__':
    A = mask(Image.open('src/a.png'), [
        (60, 35, 420, 95, 'box'),        # 大きい商品名
        (50, 222, 115, 242, 'blur'),     # 本体ロゴ
        (80, 288, 205, 318, 'blur'),
        (395, 285, 470, 375, 'blur'),    # 電池・充電器のロゴ
        (14, 494, 76, 520, 'blur'),      # サムネの文字
        (12, 565, 470, 625, 'box'),      # タイトル
        (12, 632, 140, 658, 'plain'),      # ブランド
    ])
    B = mask(Image.open('src/b.png'), [
        (268, 28, 845, 78, 'box'),       # タイトル1
        (80, 86, 135, 104, 'blur'), (105, 132, 205, 158, 'blur'),
        (508, 124, 730, 146, 'plain'),     # 出品者名
        (268, 340, 845, 392, 'box'),     # タイトル2
        (65, 400, 115, 420, 'blur'), (85, 455, 170, 480, 'blur'),
        (508, 438, 730, 460, 'plain'),
    ])
    print(build(A, B, '日本のフリマ（仕入れ）', '海外eBay（売れた記録）',
                '6,880円', '17,552円＋送料3,190円',
                '利益 約7,100円',
                '手数料約15%・為替約2%・送料3,190円を引いた額（関税は買い手払いの場合）',
                'out/sample_finepix.png'))
