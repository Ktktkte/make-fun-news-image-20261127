#!/usr/bin/env python3
"""Draw news-image-20261127 v3: 'THE WORLD TODAY' broadsheet for Saturday 28 Nov 2026.

Fresh design for v3 (not a restyle of v1/v2): crimson masthead, full-width
lead banner with a drawn Black Friday bar chart, a 2x2 story grid, a three-card
row, a chess strip and an 'ALSO TODAY' ticker. Nine stories, none from v2's
set, every fact verified live on 28 November 2026 (Reuters / AP / Xinhua /
FT / Adobe Analytics / The Hindu).
Output: entry.png, 1024x1024, well under 1 MiB.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
CRIMSON = (158, 32, 40)
CRIMSON_DARK = (118, 22, 30)
GOLD = (201, 162, 39)
NAVY = (20, 38, 74)
NAVY_DARK = (13, 26, 52)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 192, 172)
CREAM = (255, 248, 220)

DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DJSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, color, max_w, lh):
    lines = wrap(draw, text, font, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=color)
        y += lh
    return y


def kicker(draw, x, y, text, color=CRIMSON, size=14):
    draw.text((x, y), text, font=f(DJB, size), fill=color)
    return y + size + 5


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 104], fill=CRIMSON)
d.rectangle([0, 104, W, 108], fill=GOLD)
d.text((24, 14), "THE WORLD TODAY", font=f(DJSB, 50), fill=(255, 255, 255))
d.text((24, 74), "ONE DAY  ·  NINE STORIES  ·  VERIFIED LIVE", font=f(DJB, 14), fill=GOLD)
d.text((W - 24, 14), "SATURDAY", font=f(DJB, 19), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 40), "28 NOVEMBER", font=f(DJB, 32), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 80), "2026", font=f(DJB, 20), fill=GOLD, anchor="ra")

# ---------------------------------------------------------------- lead (full width)
LX, LY, LW, LH = 24, 120, 976, 210
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=10, fill=CARD, outline=LINE, width=2)
d.rectangle([LX, LY + 10, LX + 8, LY + LH - 10], fill=CRIMSON)
kicker(d, LX + 24, LY + 14, "LEAD  ·  SHOPPING")
d.text((LX + 24, LY + 40), "BLACK FRIDAY BY THE NUMBERS", font=f(DJB, 33), fill=INK)
para(d, LX + 24, LY + 88,
     "Thanksgiving online sales hit a record $7.1bn, up 10.4%. Adobe tips Black Friday "
     "at $12.9bn and Cyber Monday at $15.1bn — with AI traffic up 162% on last year.",
     f(DJ, 17), INK, 560, 23)
d.text((LX + 24, LY + 172), "RECORD THANKSGIVING  ·  BIGGEST CYBER WEEK YET", font=f(DJB, 13), fill=MUTED)

# drawn bar chart: Thanksgiving 7.1 / Black Friday 12.9 / Cyber Monday 15.1
cx0, cy0 = LX + 620, LY + 34
d.text((cx0, cy0 - 22), "US ONLINE SALES, $BN", font=f(DJB, 12), fill=MUTED)
bars = [("THANKSGIVING", 7.1, NAVY), ("BLACK FRIDAY", 12.9, CRIMSON), ("CYBER MON.", 15.1, GOLD)]
bx = cx0
for label, val, col in bars:
    bh = int(val * 8.2)  # 15.1 -> ~124px
    d.rectangle([bx, cy0 + 128 - bh, bx + 76, cy0 + 128], fill=col)
    d.text((bx + 38, cy0 + 128 - bh - 22), f"${val}bn", font=f(DJB, 15), fill=INK, anchor="ma")
    d.text((bx + 38, cy0 + 134), label, font=f(DJB, 10), fill=MUTED, anchor="ma")
    bx += 108

# ---------------------------------------------------------------- 2x2 grid
grid = [
    ("SPAIN", "Spain votes tomorrow",
     "Snap election on Sunday: the PP and Vox lead the polls at ~190 of 350 seats. "
     "Sanchez is chasing one more comeback.", "ballot"),
    ("EUROPE", "EU budget talks collapse",
     "Leaders leave the 26 Nov summit with no deal on the 1.78tn budget or the "
     "45bn Ukraine loan. Next try: 17-18 Dec.", "stars"),
    ("UKRAINE", "Trump: Putin wants a deal",
     "On a Thanksgiving call, Trump says Putin is ready to negotiate and urges him "
     "to pull back 'all military aggression'.", "dove"),
    ("TECH", "Nvidia freezes chip shipments",
     "Server shipments to Malaysia, Singapore, Thailand and Indonesia halted after "
     "new US curbs on remote AI access.", "chip"),
]
GW, GH, GG = 482, 146, 12
for i, (kick, head, deck, icon) in enumerate(grid):
    x = 24 + (i % 2) * (GW + GG)
    y = 342 + (i // 2) * (GH + GG)
    d.rounded_rectangle([x, y, x + GW, y + GH], radius=10, fill=CARD, outline=LINE, width=2)
    kicker(d, x + 14, y + 10, kick)
    d.text((x + 14, y + 32), head, font=f(DJB, 21), fill=INK)
    para(d, x + 14, y + 62, deck, f(DJ, 14), MUTED, GW - 96, 19)
    # pictograms, right edge
    ix, iy = x + GW - 72, y + GH - 58
    if icon == "ballot":
        d.rectangle([ix + 6, iy + 14, ix + 54, iy + 48], fill=NAVY)
        d.rectangle([ix + 22, iy + 6, ix + 38, iy + 16], fill=(255, 255, 255))
        d.line([ix + 14, iy + 34, ix + 24, iy + 42], fill=(255, 255, 255), width=4)
        d.line([ix + 24, iy + 42, ix + 46, iy + 20], fill=(255, 255, 255), width=4)
    elif icon == "stars":
        for j, (sx, sy) in enumerate([(ix + 12, iy + 8), (ix + 34, iy + 22), (ix + 14, iy + 36)]):
            r = 9 if j != 1 else 12
            d.regular_polygon((sx, sy, r), 5, fill=GOLD if j != 1 else NAVY)
    elif icon == "dove":
        d.ellipse([ix + 8, iy + 18, ix + 52, iy + 40], fill=(255, 255, 255), outline=NAVY, width=3)
        d.polygon([(ix + 40, iy + 22), (ix + 58, iy + 14), (ix + 52, iy + 32)], fill=NAVY)
        d.ellipse([ix + 44, iy + 20, ix + 50, iy + 26], fill=NAVY)
    elif icon == "chip":
        d.rectangle([ix + 10, iy + 10, ix + 44, iy + 44], fill=NAVY)
        d.rectangle([ix + 20, iy + 20, ix + 34, iy + 34], fill=GOLD)
        for k in range(3):
            d.line([ix + 16 + k * 11, iy + 2, ix + 16 + k * 11, iy + 10], fill=NAVY, width=3)
            d.line([ix + 16 + k * 11, iy + 44, ix + 16 + k * 11, iy + 52], fill=NAVY, width=3)

# ---------------------------------------------------------------- bottom row (3 cards)
BY, BH, BW = 658, 150, 320
bot = [
    ("NIGER", "13 soldiers killed",
     "Militants hit a National Guard post in Sanam; Islamic State claims it. "
     "Eleven more died in Diffa days earlier."),
    ("KUWAIT", "Drone strike kills two Italians",
     "Iranian drones hit a vital site in Kuwait; two Rheinmetall technicians "
     "dead. Iran denies any role."),
    ("INDIA", "Lok Sabha to grow by half",
     "Cabinet clears a 50% seat rise — 543 to about 815 — with state shares "
     "frozen to 2051. Women's quota tied in."),
]
for i, (kick, head, deck) in enumerate(bot):
    x = 24 + i * (BW + 16)
    d.rounded_rectangle([x, BY, x + BW, BY + BH], radius=10, fill=CARD, outline=LINE, width=2)
    kicker(d, x + 14, BY + 10, kick)
    yy = BY + 34
    for ln in wrap(d, head, f(DJB, 20), BW - 28):
        d.text((x + 14, yy), ln, font=f(DJB, 20), fill=INK)
        yy += 25
    para(d, x + 14, yy + 4, deck, f(DJ, 14), MUTED, BW - 28, 19)

# ---------------------------------------------------------------- chess strip
CY = 820
d.rounded_rectangle([24, CY, W - 24, CY + 56], radius=8, fill=CREAM, outline=LINE, width=2)
d.text((40, CY + 16), "CHESS", font=f(DJB, 15), fill=CRIMSON)
d.text((132, CY + 15), "Gukesh–Sindarov tied 1–1 after three draws; game four is played today.",
       font=f(DJB, 17), fill=INK)

# ---------------------------------------------------------------- ticker strip
TY = 888
d.rounded_rectangle([24, TY, W - 24, TY + 64], radius=8, fill=NAVY_DARK)
d.text((40, TY + 8), "ALSO TODAY:", font=f(DJB, 15), fill=GOLD)
para(d, 40, TY + 30, "Thanksgiving storm cancels 400 US flights; Macy's parade postponed for the first time in 100 years",
     f(DJ, 14), (255, 255, 255), W - 80, 17)
para(d, 40, TY + 47, "Files suggest CIA waterboarded more than admitted  ·  UK pensions dept cyber incident  ·  Rohit Sharma back as Mumbai captain",
     f(DJ, 14), (255, 255, 255), W - 80, 17)

# ---------------------------------------------------------------- footer
d.text((24, 964), "Sources: Reuters, AP, Xinhua, FT, Adobe Analytics, The Hindu  ·  All nine stories verified live on 28 November 2026",
       font=f(DJ, 12), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
