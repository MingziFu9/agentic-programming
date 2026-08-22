# -*- coding: utf-8 -*-
"""Generate docs/img/cover.png — book cover for 智能体编程 Agentic Programming.

1200x630 (og:image standard). Indigo gradient + learning-graph node motif + title.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1200, 630
random.seed(42)

# ---- background: diagonal indigo gradient ----
img = Image.new("RGB", (W, H))
px = img.load()
c0 = (26, 34, 84)    # deep indigo
c1 = (63, 81, 181)   # material indigo
c2 = (13, 20, 55)    # darker corner
for y in range(H):
    for x in range(0, W, 4):
        t = (x / W * 0.6 + y / H * 0.4)
        r = int(c0[0] + (c1[0] - c0[0]) * t)
        g = int(c0[1] + (c1[1] - c0[1]) * t)
        b = int(c0[2] + (c1[2] - c0[2]) * t)
        # darken bottom-left corner slightly
        v = 1 - 0.25 * max(0.0, (1 - x / W) * (y / H))
        for dx in range(4):
            px[min(x + dx, W - 1), y] = (int(r * v), int(g * v), int(b * v))

# ---- node-network motif (learning graph echo) ----
net = Image.new("RGBA", (W, H), (0, 0, 0, 0))
nd = ImageDraw.Draw(net)
nodes = []
for _i in range(46):
    nx = random.randint(60, W - 60)
    ny = random.randint(50, H - 50)
    nodes.append((nx, ny))
# connect near neighbours
for i, (x1, y1) in enumerate(nodes):
    dists = sorted(((math.hypot(x1 - x2, y1 - y2), j) for j, (x2, y2) in enumerate(nodes) if j != i))
    for d, j in dists[:2]:
        if d < 240:
            x2, y2 = nodes[j]
            nd.line([(x1, y1), (x2, y2)], fill=(255, 255, 255, 26), width=2)
for x, y in nodes:
    r = random.choice([4, 5, 6, 8])
    col = random.choice([(255, 255, 255, 90), (255, 152, 0, 120), (255, 213, 79, 110)])
    nd.ellipse([x - r, y - r, x + r, y + r], fill=col)
net = net.filter(ImageFilter.GaussianBlur(0.6))
img = Image.alpha_composite(img.convert("RGBA"), net)

# ---- text ----
d = ImageDraw.Draw(img)
F_TITLE = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 150)
F_EN = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 64)
F_SUB = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 40)
F_BADGE = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 30)

def text_w(font, s):
    return d.textlength(s, font=font)

# soft glow behind title
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.text(((W - text_w(F_TITLE, "智能体编程")) / 2, 170), "智能体编程", font=F_TITLE, fill=(63, 81, 181, 160))
glow = glow.filter(ImageFilter.GaussianBlur(28))
img = Image.alpha_composite(img, glow)
d = ImageDraw.Draw(img)

d.text(((W - text_w(F_TITLE, "智能体编程")) / 2, 170), "智能体编程", font=F_TITLE, fill=(255, 255, 255))
d.text(((W - text_w(F_EN, "Agentic Programming")) / 2, 345), "Agentic Programming",
       font=F_EN, fill=(255, 213, 79))
d.text(((W - text_w(F_SUB, "从提示词工程到多智能体系统实战")) / 2, 455), "从提示词工程到多智能体系统实战",
       font=F_SUB, fill=(220, 226, 245))

badge = "13 章 · 200 概念 · 34 交互模拟 · 195 测验"
bw = text_w(F_BADGE, badge)
d.rounded_rectangle([(W - bw) / 2 - 26, 530, (W + bw) / 2 + 26, 586], radius=28,
                    outline=(255, 255, 255, 140), width=2)
d.text(((W - bw) / 2, 540), badge, font=F_BADGE, fill=(255, 255, 255, 220))

img.convert("RGB").save("docs/img/cover.png", "PNG")
print("cover.png written")
