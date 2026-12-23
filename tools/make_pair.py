"""仕入れ画像と売れた画像を横に並べ、差額を下に書く
使い方: python3 make_pair.py buy.png sell.png out.png 左見出し 右見出し 1行目 2行目 利益文字 [buyの切り取り上下 y1,y2] [sellの y1,y2]"""
import sys
from PIL import Image, ImageDraw, ImageFont
F = '/System/Library/Fonts/ヒラギノ角ゴシック W{}.ttc'
def font(w, s): return ImageFont.truetype(F.format(w), s)
a = sys.argv
buy, sell = Image.open(a[1]).convert('RGB'), Image.open(a[2]).convert('RGB')
def crop(img, arg):
    if not arg: return img
    y1, y2 = map(int, arg.split(','))
    return img.crop((0, y1, img.width, min(y2, img.height)))
buy = crop(buy, a[9] if len(a) > 9 else '')
sell = crop(sell, a[10] if len(a) > 10 else '')
H = 640
def fit(img): return img.resize((int(img.width * H / img.height), H), Image.LANCZOS)
buy, sell = fit(buy), fit(sell)
W = max(1600, buy.width + sell.width + 300)
img = Image.new('RGB', (W, 1000), 'white'); d = ImageDraw.Draw(img)
d.rectangle((0, 0, W, 110), fill=(20, 20, 20))
d.text((W/2, 55), (a[11] if len(a) > 11 else '同じ商品で、この差。'), font=font(8, 58), fill='white', anchor='mm')
gap = 160; x0 = (W - buy.width - sell.width - gap) // 2; x1 = x0 + buy.width + gap
d.text((x0 + buy.width/2, 145), a[4], font=font(8, 36), fill=(200, 30, 30), anchor='mm')
d.text((x1 + sell.width/2, 145), a[5], font=font(8, 36), fill=(30, 130, 60), anchor='mm')
for im, x in ((buy, x0), (sell, x1)):
    img.paste(im, (x, 175)); d.rectangle((x-1, 174, x+im.width, 175+H), outline=(200, 200, 200), width=2)
ax = x0 + buy.width + 25; ay = 175 + H//2
d.polygon([(ax, ay-35), (ax+70, ay-35), (ax+70, ay-65), (ax+110, ay), (ax+70, ay+65), (ax+70, ay+35), (ax, ay+35)], fill=(255, 140, 0))
d.rounded_rectangle((40, 835, W-40, 985), 22, fill=(255, 248, 230), outline=(255, 140, 0), width=4)
d.text((80, 880), a[6], font=font(8, 38), fill=(30, 30, 30), anchor='lm')
d.text((80, 945), a[7], font=font(4, 22), fill=(90, 90, 90), anchor='lm')
d.text((W-80, 882), a[8], font=font(9, 64), fill=(210, 20, 20), anchor='rm')
img.save(a[3]); print('ok', a[3], img.size)
