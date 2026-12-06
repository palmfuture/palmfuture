#!/usr/bin/env python3
"""Render the GitHub profile banner (assets/banner.png).

Design: indigo gradient with soft teal/amber glows, a stacked GPU-rack motif on
the right, typography block on the left. Re-run after editing to regenerate.
"""
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1500, 500
OUT = "/Users/palmfuture/workspaces/palmfuture/assets/banner.png"

img = Image.new("RGB", (W, H))
px = img.load()
c0 = (11, 15, 28)
c1 = (16, 24, 43)
for y in range(H):
    for x in range(W):
        t = (x / W * 0.6 + y / H * 0.4)
        px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))

# Soft glows
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([1230 - 260, 160 - 260, 1230 + 260, 160 + 260], fill=(45, 212, 191, 46))
gd.ellipse([1350 - 200, 360 - 200, 1350 + 200, 360 + 200], fill=(224, 160, 47, 38))
gd.ellipse([240 - 300, 430 - 300, 240 + 300, 430 + 300], fill=(88, 106, 255, 26))
glow = glow.filter(ImageFilter.GaussianBlur(90))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

teal = (45, 212, 191)
amber = (224, 160, 47)

# Stacked rack units, right side
rx, rw, rh = 1040, 380, 70
for u, y in enumerate((120, 210, 300)):
    d.rounded_rectangle([rx, y, rx + rw, y + rh], radius=12, fill=(26, 35, 56), outline=(42, 53, 80), width=2)
    leds = [teal, teal, amber, teal, teal, teal]
    for i, color in enumerate(leds):
        cx = rx + 24 + i * 26
        cy = y + rh // 2
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
    for v in range(3):
        vx = rx + 220
        vy = y + 22 + v * 13
        d.rectangle([vx, vy, vx + 130, vy + 3], fill=(42, 53, 80))

# Typography block, left
def font(size, bold=False):
    fallback = None
    for idx in range(4):
        try:
            f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size, index=idx)
        except Exception:
            continue
        style = f.getname()[1] if len(f.getname()) > 1 else ""
        if bold and "Bold" in style:
            return f
        if not bold and "Bold" not in style and "Oblique" not in style and "Italic" not in style:
            fallback = fallback or f
    return fallback or ImageFont.load_default()

d.rectangle([92, 112, 162, 118], fill=teal)
d.text((90, 130), "Wisit Srimala", font=font(84, bold=True), fill=(230, 237, 243))
d.text((92, 250), "Tinkerer · Self-hoster · Local-AI enthusiast", font=font(30), fill=(139, 148, 158))
d.text((92, 305), "Bangkok, Thailand  ·  2× DGX Spark  ·  4× RTX 3060  ·  ~2M HF downloads", font=font(22), fill=(110, 120, 135))

# Faint star dots
random.seed(11)
for _ in range(18):
    x = random.randint(0, W)
    y = random.randint(0, H)
    r = random.choice([1, 1, 2])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(139, 148, 158, random.randint(20, 50)))

img.save(OUT)
print("saved", OUT, img.size)