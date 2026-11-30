#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news summary image (entry.png).

Deterministic: PIL + DejaVu fonts only, no randomness, no network.
Output: entry.png beside this file, <= 1024x1024, <= 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"

BG = (247, 244, 238)
NAVY = (16, 35, 63)
CARD = (255, 255, 255)
EDGE = (214, 209, 199)
INK = (26, 26, 26)
MUTED = (90, 96, 105)
FOOT = (16, 35, 63)

STORIES = [
    dict(tag="EUROPE · MADRID", accent=(196, 60, 45),
         head="Spain's conservatives win election",
         body="Feijóo's PP took 132 seats and the far-right Vox 52 of 350 — the first far-right share of a Spanish government since Franco.",
         icon="ballot"),
    dict(tag="MIDDLE EAST · GAZA", accent=(44, 106, 146),
         head="Israel okays Gaza stabilization force",
         body="The Security Cabinet let an international force in to disarm Hamas; the UN decried a strike that killed two MSF workers.",
         icon="shield"),
    dict(tag="GULF · STRAIT OF HORMUZ", accent=(180, 120, 30),
         head="Iran masses troops at Hormuz",
         body="Tehran says it may break the U.S. blockade; Pakistan will send troops to Saudi Arabia against Houthi attacks.",
         icon="anchor"),
    dict(tag="EAST ASIA · BEIJING", accent=(170, 45, 70),
         head="Kim Jong Un to visit China",
         body="Beijing announced a state visit — the first of that rank since Kim took power in 2011.",
         icon="star"),
    dict(tag="UNITED STATES · WASHINGTON", accent=(60, 74, 120),
         head="Supreme Court to hear AR-15 case",
         body="The justices will decide whether state and local assault-weapons bans are constitutional.",
         icon="gavel"),
    dict(tag="SOUTH AMERICA · ANDES", accent=(38, 120, 90),
         head="El Niño floods hammer Peru, Ecuador",
         body="Deadly rains kill dozens in Ecuador, cut Peru's growth; a Peruvian army helicopter crash adds eight dead.",
         icon="rain"),
]


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, c):
    """Flat vector glyph inside an s x s box with top-left (x, y)."""
    if kind == "ballot":
        d.rounded_rectangle([x + 4, y + s // 2 - 4, x + s - 4, y + s - 4], 6, fill=c)
        d.rectangle([x + s // 2 - 10, y + s // 2 - 10, x + s // 2 + 10, y + s // 2 - 2], fill=(255, 255, 255))
        d.line([x + s // 2 - 6, y + s // 2 + 12, x + s // 2 - 1, y + s // 2 + 18, x + s // 2 + 9, y + s // 2 + 6],
               fill=(255, 255, 255), width=5)
        d.line([x + 10, y + 6, x + s - 10, y + 6], fill=c, width=5)
    elif kind == "shield":
        pts = [(x + s // 2, y + 2), (x + s - 4, y + 10), (x + s - 4, y + s // 2),
               (x + s // 2, y + s - 4), (x + 4, y + s // 2), (x + 4, y + 10)]
        d.polygon(pts, fill=c)
        d.line([x + s // 2 - 9, y + s // 2, x + s // 2 - 2, y + s // 2 + 8, x + s // 2 + 11, y + s // 2 - 9],
               fill=(255, 255, 255), width=5)
    elif kind == "anchor":
        cx = x + s // 2
        d.ellipse([cx - 7, y + 4, cx + 7, y + 18], outline=c, width=5)
        d.line([cx, y + 18, cx, y + s - 8], fill=c, width=5)
        d.line([cx - 16, y + 30, cx + 16, y + 30], fill=c, width=5)
        d.arc([cx - 18, y + 22, cx + 18, y + s - 2], 20, 160, fill=c, width=5)
    elif kind == "star":
        import math
        cx, cy = x + s // 2, y + s // 2
        pts = []
        for i in range(10):
            r = (s // 2 - 2) if i % 2 == 0 else (s // 5)
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(pts, fill=c)
    elif kind == "gavel":
        d.rounded_rectangle([x + 8, y + 6, x + s - 14, y + 24], 4, fill=c)
        d.line([x + s - 18, y + 14, x + s - 2, y + 40], fill=c, width=7)
        d.rounded_rectangle([x + 6, y + s - 18, x + s - 6, y + s - 8], 3, fill=c)
    elif kind == "rain":
        for cx in (x + 16, x + s // 2, x + s - 16):
            d.ellipse([cx - 14, y + 6, cx + 14, y + 34], fill=c)
        d.rectangle([x + 10, y + 18, x + s - 10, y + 34], fill=c)
        for i, sx in enumerate((x + 18, x + s // 2, x + s - 18)):
            d.line([sx, y + 42, sx - 6, y + s - 6], fill=c, width=5)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 158], fill=NAVY)
    f_small = font(BOLD, 22)
    f_date = font(BOLD, 58)
    d.text((36, 26), "WORLD NEWS  ·  SUNDAY", font=f_small, fill=(150, 176, 210))
    d.text((36, 56), "29 NOVEMBER 2026", font=f_date, fill=(255, 255, 255))
    f_right = font(REG, 21)
    right = "The day's top stories,\nacross six regions"
    d.multiline_text((W - 36, 44), right, font=f_right, fill=(198, 210, 228), anchor="ra", spacing=8)

    # Cards: 2 columns x 3 rows
    m, gap = 26, 20
    top, bottom = 176, 984
    cw = (W - 2 * m - gap) // 2
    ch = (bottom - top - 2 * gap) // 3

    f_tag = font(BOLD, 17)
    f_head = font(BOLD, 29)
    f_body = font(REG, 21)

    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = m + col * (cw + gap)
        y0 = top + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], 12, fill=CARD, outline=EDGE, width=2)
        d.rounded_rectangle([x0, y0, x0 + 8, y1], 4, fill=s["accent"])

        draw_icon(d, s["icon"], x0 + 24, y0 + 22, 54, s["accent"])
        d.text((x0 + 92, y0 + 34), s["tag"], font=f_tag, fill=s["accent"])

        hy = y0 + 94
        for line in wrap(d, s["head"], f_head, cw - 48):
            d.text((x0 + 24, hy), line, font=f_head, fill=INK)
            hy += 36
        hy += 6
        for line in wrap(d, s["body"], f_body, cw - 48):
            d.text((x0 + 24, hy), line, font=f_body, fill=MUTED)
            hy += 28

    # Footer
    d.rectangle([0, 1000, W, H], fill=FOOT)
    f_foot = font(REG, 19)
    d.text((W // 2, 1012),
           "One day, one picture  ·  reported by AP, Euronews, UN News, The Hindu, JPost",
           font=f_foot, fill=(198, 210, 228), anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes {img.size}")


if __name__ == "__main__":
    main()
