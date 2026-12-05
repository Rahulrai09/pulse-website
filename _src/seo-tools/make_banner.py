from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

F = '/usr/share/fonts/truetype/google-fonts/'
NAVY = (11, 42, 107)
BLUE = (46, 140, 230)
ORANGE = (240, 124, 42)
W, H = 1456, 1082


def font(name, size):
    return ImageFont.truetype(F + name, size)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def make(out_png, category, title, topics, subtitle, product_path):
    img = Image.new('RGB', (W, H), (255, 255, 255))
    # soft blue gradient on the right side
    grad = Image.new('RGB', (W, H))
    gd = ImageDraw.Draw(grad)
    for x in range(W):
        t = x / W
        c = tuple(int(255 * (1 - t * 0.18) + v * t * 0.18) for v in (190, 220, 248))
        gd.line([(x, 0), (x, H)], fill=c)
    img.paste(grad)
    d = ImageDraw.Draw(img)
    # decorative waves
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([-500, -560, 760, 210], fill=(120, 190, 245, 170))
    ld.ellipse([-560, -620, 640, 140], fill=(225, 240, 253, 255))
    ld.ellipse([-300, 960, 1100, 1400], fill=(150, 205, 248, 160))
    ld.ellipse([600, 1010, 1900, 1500], fill=(205, 230, 252, 200))
    layer = layer.filter(ImageFilter.GaussianBlur(2))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)

    # product in a white circle on the right
    cx, cy, r = 1080, 560, 330
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40], fill=(46, 140, 230, 40))
    halo = halo.filter(ImageFilter.GaussianBlur(25))
    img.paste(halo, (0, 0), halo)
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=(150, 200, 245), width=8)
    p = Image.open(product_path).convert('RGBA')
    box = int(r * 1.55)
    p.thumbnail((box, box), Image.LANCZOS)
    # make near-white transparent so it sits on the circle cleanly
    px = p.load()
    for y in range(p.size[1]):
        for x in range(p.size[0]):
            rr, gg, bb, aa = px[x, y]
            if rr > 246 and gg > 246 and bb > 246:
                px[x, y] = (255, 255, 255, 0)
    img.paste(p, (cx - p.size[0] // 2, cy - p.size[1] // 2), p)
    d = ImageDraw.Draw(img)

    x0, maxw = 70, 650
    # category pill
    cf = font('Poppins-Bold.ttf', 40)
    label = ' '.join(category.upper())
    tw = d.textlength(label, font=cf)
    y = 200
    d.rounded_rectangle([x0, y, x0 + tw + 90, y + 74], radius=37, outline=NAVY, width=4, fill=(255, 255, 255))
    d.text((x0 + 45, y + 12), label, font=cf, fill=NAVY)
    y += 120
    # title
    size = 118
    while True:
        tf = font('Poppins-Bold.ttf', size)
        lines = wrap(d, title.upper(), tf, maxw)
        if (len(lines) <= 3 and all(d.textlength(x, font=tf) <= maxw for x in lines)) or size <= 60:
            break
        size -= 6
    for ln in lines:
        d.text((x0, y), ln, font=tf, fill=NAVY)
        y += int(size * 1.08)
    y += 20
    # topics pill
    pf = font('Poppins-Medium.ttf', 38)
    txt = '  •  '.join(t.upper() for t in topics)
    while d.textlength(txt, font=pf) > maxw + 10:
        pf = font('Poppins-Medium.ttf', pf.size - 2)
    pw = d.textlength(txt, font=pf)
    d.rounded_rectangle([x0, y, x0 + pw + 60, y + 78], radius=20, fill=NAVY)
    d.text((x0 + 30, y + 14), txt, font=pf, fill=(255, 255, 255))
    y += 120
    d.rectangle([x0, y, x0 + 290, y + 9], fill=ORANGE)
    y += 40
    sf = font('Poppins-Regular.ttf', 46)
    for ln in wrap(d, subtitle, sf, maxw):
        d.text((x0, y), ln, font=sf, fill=NAVY)
        y += 60
    img.save(out_png)
    return out_png
