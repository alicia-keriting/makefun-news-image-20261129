#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news summary image -> entry.png"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
f = lambda p, s: ImageFont.truetype(p, s)

img = Image.new("RGB", (W, H), "#0b1220")
d = ImageDraw.Draw(img)

INK = "#e8eefc"; SUB = "#93a4c4"; ACC = "#ffb454"; LINE = "#24314f"
CARD = "#131c31"; HOT = "#ff6b6b"

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

# ---- header ----
d.text((48, 40), "SUNDAY 29 NOVEMBER 2026", font=f(BOLD, 34), fill=ACC)
d.text((48, 88), "THE WORLD IN ONE IMAGE", font=f(BOLD, 58), fill=INK)
d.text((48, 156), "Eight stories that shaped the day, from the Red Sea to the ISS",
       font=f(REG, 24), fill=SUB)
d.line((48, 200, W-48, 200), fill=LINE, width=2)

stories = [
    ("MIDDLE EAST", HOT,
     "Pakistan deploys troops to Saudi Arabia",
     "First troops under the Mecca defence pact; coalition strikes Ras Isa port, Houthis vow to hit Jeddah."),
    ("UKRAINE", "#74b9ff",
     "Zelenskyy offers ceasefire on the front line",
     "Kyiv ready to stop where it is; Kremlin says Europe's troop talk hinders peace, new US-brokered talks planned."),
    ("GAZA", "#55efc4",
     "Israel approves force to disarm Hamas",
     "Cabinet backs an International Stabilisation Force entering Gaza; reconstruction only after disarmament."),
    ("SOUTH ASIA / SPACE", "#a29bfe",
     "Pakistan's first astronaut comes home",
     "Shenzhou-23 lands in Inner Mongolia with Muhammad Zeeshan Ali after five days aboard Tiangong."),
    ("US / TECH", "#fdcb6e",
     "White House plays down Nvidia chip risk",
     "Huang heads to Capitol Hill as advisers warn over leaked chips; prosecutors charge $974M in diverted chips."),
    ("SPORT", "#e17055",
     "Antonelli wins Qatar GP; Italy take Davis Cup",
     "Antonelli takes his 10th win; Italy beat Alcaraz's Spain 2-1 for a fourth straight Davis Cup; Arsenal 2-2 City."),
    ("WEATHER / US", "#00cec9",
     "Strongest Southern California quake since 2014",
     "Magnitude 5 shakes the Los Angeles area, toppling bottles and triggering dozens of aftershocks."),
    ("BUSINESS", "#fd79a8",
     "SpaceX-Tesla all-stock merger reported",
     "WSJ reports the two Musk companies are near an all-stock deal; FCC approves SpaceX plan for 1M orbital satellites."),
]

# ---- 2 x 4 card grid ----
x0, y0 = 48, 218
cw, ch, gx, gy = 460, 178, 16, 10
ft = f(BOLD, 24); fs = f(BOLD, 17); fb = f(REG, 16)

for i, (tag, col, head, body) in enumerate(stories):
    cx = x0 + (i % 2) * (cw + gx)
    cy = y0 + (i // 2) * (ch + gy)
    d.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=12, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle((cx, cy, cx + cw, cy + 34), radius=12, fill=col)
    d.rectangle((cx, cy + 20, cx + cw, cy + 34), fill=col)
    d.text((cx + 14, cy + 7), tag, font=fs, fill="#0b1220")
    ty = cy + 46
    for ln in wrap(head, ft, cw - 28):
        d.text((cx + 14, ty), ln, font=ft, fill=INK); ty += 30
    ty += 4
    for ln in wrap(body, fb, cw - 28):
        d.text((cx + 14, ty), ln, font=fb, fill=SUB); ty += 21
    assert ty <= cy + ch, (i, tag, ty - cy, ch)

d.text((48, H - 44), "Compiled from the day's reporting  ·  make.fun news-image-20261129",
       font=f(REG, 18), fill=SUB)

img.save("entry.png", optimize=True)
print("entry.png", img.size)
