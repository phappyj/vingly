from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1200, 630
FONTS = '/workspace/fonts'
ink = (10, 12, 16)
green = (0, 179, 126)
white = (255, 255, 255)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


# ---- base + glows ----
img = Image.new('RGB', (W, H), ink)
glow = Image.new('RGB', (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-380, -420, 640, 420], fill=(6, 90, 68))        # green top-left
gd.ellipse([880, 220, 1560, 760], fill=(34, 26, 8))         # warm bottom-right
glow = glow.filter(ImageFilter.GaussianBlur(150))
img = Image.blend(img, glow, 0.85)
d = ImageDraw.Draw(img)


def tracked(draw, xy, text, font, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


# ---- logo ----
d.rounded_rectangle([72, 62, 136, 126], radius=17, fill=green)
d.line([93, 94, 104, 105, 121, 86], fill=ink, width=6, joint='curve')
for cx, cy in ((93, 94), (121, 86)):
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=ink)
d.text((152, 78), 'Vingly', font=F('InterTight-800.ttf', 42), fill=white)

# ---- eyebrow ----
tracked(d, (74, 178), 'KOREAN BRANDS  ×  MICRO-CREATORS   ·   US / UK / EU',
        F('Inter-700.ttf', 17), (0, 210, 148), tracking=1.6)

# ---- headline ----
hf = F('InterTight-800.ttf', 62)
d.text((70, 236), 'Your products are already', font=hf, fill=white)
d.text((70, 310), 'selling abroad.', font=hf, fill=green)
d.text((70, 384), 'Put them in the right hands.', font=hf, fill=white)

# ---- rule + sub ----
d.rectangle([72, 486, 1128, 487], fill=(32, 36, 44))
d.text((72, 512),
       '18% of traced sales    ·    no retainer    ·    no listing fee    ·    you keep your store',
       font=F('Inter-400.ttf', 25), fill=(150, 158, 170))
d.text((72, 574), 'vingly.kr', font=F('Inter-700.ttf', 22), fill=(110, 118, 130))

# ---- right decoration ----
d.ellipse([935, 215, 1175, 455], outline=(0, 179, 126), width=2)
d.ellipse([965, 245, 1145, 425], outline=(0, 179, 126), width=1)
d.text((1055, 316), '18%', font=F('InterTight-800.ttf', 46), fill=green, anchor='mm')
d.text((1055, 372), 'traced sales', font=F('Inter-400.ttf', 18), fill=(107, 168, 148), anchor='mm')

img.save('og-image.png', optimize=True)
print('saved', img.size)
