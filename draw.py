#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Layout: cream paper, dark-red masthead naming the day, full-width lead panel
on the Thanksgiving storm, 2x3 grid of six stories, bottom ALSO TODAY strip.
All facts verified live on 27 November 2026 (Reuters/CNN/AP/news search).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 231)
INK = (26, 26, 26)
RED = (139, 26, 26)
NAVY = (31, 42, 68)
GOLD = (197, 160, 90)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 190, 170)

FD = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_lines(draw, text, fnt_name, start_size, max_w, max_lines, min_size=12):
    size = start_size
    while size > min_size:
        fnt = font(fnt_name, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    fnt = font(fnt_name, min_size)
    return fnt, wrap(draw, text, fnt, max_w)[:max_lines]

def draw_text_block(draw, x, y, max_w, text, fnt_name, start_size, max_lines,
                    color=INK, leading=1.18):
    fnt, lines = fit_lines(draw, text, fnt_name, start_size, max_w, max_lines)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += int(fnt.size * leading)
    return y

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=RED)
d.rectangle([0, 118, W, 122], fill=GOLD)
d.text((32, 16), "THE WORLD IN ONE DAY", font=font("DejaVuSans-Bold.ttf", 30),
       fill=(255, 255, 255))
d.text((32, 56), "FRIDAY  27  NOVEMBER  2026", font=font("DejaVuSans-Bold.ttf", 44),
       fill=(255, 255, 255))
d.text((W - 32, 22), "9 STORIES", font=font("DejaVuSans-Bold.ttf", 22),
       fill=(255, 220, 180), anchor="ra")
d.text((W - 32, 56), "ONE IMAGE", font=font("DejaVuSans-Bold.ttf", 22),
       fill=(255, 220, 180), anchor="ra")

# ---- Lead panel: Thanksgiving storm ----
d.rectangle([32, 140, W - 32, 360], fill=NAVY)
d.rectangle([32, 140, W - 32, 360], outline=GOLD, width=2)
# rain streaks on the right side
for i in range(14):
    x0 = 830 + (i % 5) * 26
    y0 = 165 + (i // 5) * 42
    d.line([(x0, y0), (x0 - 14, y0 + 30)], fill=(120, 140, 180), width=3)
d.text((56, 158), "LEAD  ·  UNITED STATES", font=font("DejaVuSans-Bold.ttf", 22),
       fill=GOLD)
y = draw_text_block(d, 56, 190, 700, "Thanksgiving storm batters the East Coast",
                    "DejaVuSans-Bold.ttf", 44, 2, color=(255, 255, 255))
draw_text_block(d, 56, y + 8, 700,
                "56-mph gusts at LaGuardia ground flights on Thanksgiving Day — "
                "Macy's 100th parade already moved to Saturday.",
                "DejaVuSans.ttf", 22, 2, color=(225, 228, 238))
d.text((860, 306), "56 mph", font=font("DejaVuSans-Bold.ttf", 40),
       fill=(255, 255, 255), anchor="mm")
d.text((860, 336), "GUSTS AT LAGUARDIA", font=font("DejaVuSans-Bold.ttf", 15),
       fill=(200, 208, 224), anchor="mm")

# ---- Grid: 6 stories, 2 cols x 3 rows ----
stories = [
    ("UKRAINE", "Zelenskyy: Russia may hit the power grid again",
     "President warns of another major attack on power and essential services."),
    ("EUROPE", "EU split over €45bn loan for Ukraine",
     "Leaders divided on financing Kyiv next year as the budget talks drag on."),
    ("TRADE", "Vietnam races to close a US deal",
     "Tariffs of up to 35% threaten clothing and footwear exports."),
    ("GAZA", "Drone strike kills three in Gaza City",
     "Kushner urges Israel to drop the “permanent war” mindset."),
    ("NORTH KOREA", "Kim halts military aid to Russia",
     "Pyongyang vows “uncontrollable” nuclear arms as tensions rise."),
    ("GULF", "Houthi rocket hits Saudi refinery",
     "One killed; two Iranian tankers strike sea mines off Oman."),
]
gx, gy = 32, 376
cw, ch, gap = 472, 158, 16
for i, (kick, head, deck) in enumerate(stories):
    cx = gx + (i % 2) * (cw + gap)
    cy = gy + (i // 2) * (ch + gap)
    d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=2)
    d.rectangle([cx, cy, cx + 6, cy + ch], fill=RED)
    d.text((cx + 22, cy + 12), kick, font=font("DejaVuSans-Bold.ttf", 18), fill=RED)
    y2 = draw_text_block(d, cx + 22, cy + 40, cw - 44, head,
                         "DejaVuSans-Bold.ttf", 25, 2, color=INK)
    draw_text_block(d, cx + 22, y2 + 4, cw - 44, deck,
                    "DejaVuSans.ttf", 19, 2, color=(70, 70, 70))

# ---- ALSO TODAY strip ----
sy = 376 + 3 * ch + 2 * gap + 16  # 898
d.rectangle([32, sy, W - 32, sy + 102], fill=(38, 38, 38))
d.text((56, sy + 12), "ALSO TODAY", font=font("DejaVuSans-Bold.ttf", 20), fill=GOLD)
strip = [
    ("F-16 SALE", "US approves a $622m jet deal for Ukraine."),
    ("SERBIA", "Presidential vote set for 27 December."),
    ("KARACHI", "Tower collapse: 4 dead, 17 missing."),
    ("BLACK FRIDAY", "Discounts run deeper than last year."),
]
col_w = (W - 64 - 48) // 4
for i, (kick, txt) in enumerate(strip):
    x = 56 + i * col_w
    d.text((x, sy + 40), kick, font=font("DejaVuSans-Bold.ttf", 16), fill=(255, 255, 255))
    draw_text_block(d, x, sy + 64, col_w - 16, txt,
                    "DejaVuSans.ttf", 16, 2, color=(210, 210, 210))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
