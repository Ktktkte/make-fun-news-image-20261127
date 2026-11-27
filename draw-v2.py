#!/usr/bin/env python3
"""Draw news-image-20261127 v2: 'THE WORLD TODAY' broadsheet for Friday 27 Nov 2026.

Fresh design for v2 (not a restyle of v1): deep-navy masthead, a wide lead
column on the left with a drawn Black Friday scene, a right rail with two
stacked stories, a three-card middle row, a two-card bottom row, and an
'ALSO TODAY' ticker strip. Nine stories, every fact verified live on
27 November 2026 (Reuters / AP / CNN / BBC / Times / WSJ / ONS / BOK).
Output: entry.png, 1024x1024, well under 1 MiB.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 38, 74)
NAVY_DARK = (13, 26, 52)
GOLD = (201, 162, 39)
RED = (176, 42, 48)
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


def kicker(draw, x, y, text, color=RED, size=15):
    draw.text((x, y), text, font=f(DJB, size), fill=color)
    return y + size + 6


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 122], fill=GOLD)
d.text((24, 18), "THE WORLD TODAY", font=f(DJSB, 52), fill=(255, 255, 255))
d.text((24, 84), "ONE DAY  ·  NINE STORIES  ·  VERIFIED LIVE", font=f(DJB, 15), fill=GOLD)
d.text((W - 24, 20), "FRIDAY", font=f(DJB, 20), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 46), "27 NOVEMBER", font=f(DJB, 34), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 88), "2026", font=f(DJB, 22), fill=GOLD, anchor="ra")

# ---------------------------------------------------------------- lead (left)
LX, LY, LW, LH = 24, 138, 616, 408
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=10, fill=CARD, outline=LINE, width=2)
d.rounded_rectangle([LX, LY, LX + LW, LY + 44], radius=10, fill=RED)
d.rectangle([LX, LY + 30, LX + LW, LY + 44], fill=RED)  # square off the bottom of the band
d.text((LX + 16, LY + 11), "LEAD  ·  SHOPPING", font=f(DJB, 16), fill=(255, 255, 255))

# drawn scene: big red price tag + shopping bag, right side of the lead card
tag_x, tag_y = LX + 380, LY + 70
d.polygon([(tag_x, tag_y), (tag_x + 190, tag_y), (tag_x + 220, tag_y + 62),
           (tag_x + 190, tag_y + 124), (tag_x, tag_y + 124)], fill=RED)
d.ellipse([tag_x + 14, tag_y + 50, tag_x + 38, tag_y + 74], fill=PAPER)
d.text((tag_x + 48, tag_y + 22), "$149", font=f(DJB, 52), fill=(255, 255, 255))
d.text((tag_x + 50, tag_y + 84), "WAS $249", font=f(DJB, 20), fill=(255, 220, 220))
# shopping bag under the tag
bx, by = tag_x + 30, tag_y + 150
d.polygon([(bx, by), (bx + 130, by), (bx + 118, by + 110), (bx + 12, by + 110)], fill=NAVY)
d.arc([bx + 35, by - 34, bx + 95, by + 26], start=180, end=360, fill=NAVY, width=7)
d.text((bx + 18, by + 40), "SALE", font=f(DJB, 26), fill=(255, 255, 255))

d.text((LX + 16, LY + 58), "BLACK FRIDAY", font=f(DJB, 40), fill=INK)
d.text((LX + 16, LY + 108), "IS HERE", font=f(DJB, 40), fill=INK)
para(d, LX + 16, LY + 176, "Best Buy's main event is live today: AirPods Pro 3 at $149, $100 off; M5 MacBook Air up to $400 off. Amazon's Black Friday Week runs to 30 November.", f(DJ, 18), INK, 340, 24)
d.text((LX + 16, LY + 330), "DOORBUSTERS  ·  DEALS OF THE DAY", font=f(DJB, 14), fill=MUTED)
d.text((LX + 16, LY + 356), "Shoppers hunt the year's deepest cuts", font=f(DJ, 16), fill=MUTED)

# ---------------------------------------------------------------- right rail
RX, RW = 656, 344
# GAZA (top rail card)
RY, RH = 138, 196
d.rounded_rectangle([RX, RY, RX + RW, RY + RH], radius=10, fill=CARD, outline=LINE, width=2)
kicker(d, RX + 14, RY + 12, "GAZA")
d.text((RX + 14, RY + 36), "Katz: displace 1m", font=f(DJB, 24), fill=INK)
d.text((RX + 14, RY + 66), "Gazans unless", font=f(DJB, 24), fill=INK)
d.text((RX + 14, RY + 96), "Hamas disarms", font=f(DJB, 24), fill=INK)
para(d, RX + 14, RY + 132, "Israel's defence minister threatens a new offensive, 'Operation Gideon's Chariots II', moving a million people south.", f(DJ, 15), MUTED, RW - 28, 20)
# tents pictogram, top right of the card
tx, ty = RX + RW - 78, RY + 12
for i, off in enumerate((0, 26, 52)):
    d.polygon([(tx + off, ty + 34), (tx + off + 13, ty + 6), (tx + off + 26, ty + 34)], fill=NAVY if i != 1 else RED)
d.line([tx - 6, ty + 34, tx + 84, ty + 34], fill=NAVY, width=3)

# UKRAINE (bottom rail card)
RY2, RH2 = 350, 196
d.rounded_rectangle([RX, RY2, RX + RW, RY2 + RH2], radius=10, fill=CARD, outline=LINE, width=2)
kicker(d, RX + 14, RY2 + 12, "UKRAINE")
d.text((RX + 14, RY2 + 36), "Drones hit Russian", font=f(DJB, 24), fill=INK)
d.text((RX + 14, RY2 + 66), "refinery again", font=f(DJB, 24), fill=INK)
para(d, RX + 14, RY2 + 102, "Slavyansk-ECO in Krasnodar is burning again; its distillation unit was seriously damaged while shut for repairs since September.", f(DJ, 15), MUTED, RW - 28, 20)
# flame + tower pictogram
fx, fy = RX + RW - 62, RY2 + 22
d.rectangle([fx, fy + 18, fx + 34, fy + 52], fill=NAVY)
d.polygon([(fx - 4, fy + 18), (fx + 17, fy - 6), (fx + 38, fy + 18)], fill=NAVY)
d.ellipse([fx + 40, fy + 2, fx + 58, fy + 20], fill=(230, 120, 30))
d.ellipse([fx + 45, fy + 8, fx + 55, fy + 18], fill=(245, 200, 40))

# ---------------------------------------------------------------- middle row (3 cards)
MY, MH, MW, GAP = 562, 214, 320, 16
mid = [
    ("EBOLA", "Congo passes\n12,000 cases",
     "Fastest-growing Ebola outbreak on record: 12,021 cases, 5,904 dead. Fighting forces responders to evacuate.", "virus"),
    ("BRITAIN", "Migration falls\nto 77,000",
     "UK net migration hits its lowest since 1997 outside Covid, down 62% in a year to June, ONS figures show.", "clock"),
    ("CAIRO", "Driver held over\ntanker fire",
     "A 21-year-old is detained after the Ring Road tanker crash that killed 31 and hurt 26; 27 vehicles burned.", "pyramid"),
]
for i, (kick, head, deck, icon) in enumerate(mid):
    x = 24 + i * (MW + GAP)
    d.rounded_rectangle([x, MY, x + MW, MY + MH], radius=10, fill=CARD, outline=LINE, width=2)
    kicker(d, x + 14, MY + 12, kick)
    yy = MY + 38
    for ln in head.split("\n"):
        d.text((x + 14, yy), ln, font=f(DJB, 23), fill=INK)
        yy += 28
    para(d, x + 14, MY + 104, deck, f(DJ, 15), MUTED, MW - 28, 20)
    # pictograms, bottom-right corner
    ix, iy = x + MW - 66, MY + MH - 56
    if icon == "virus":
        d.ellipse([ix + 10, iy + 10, ix + 40, iy + 40], fill=RED)
        for a in range(0, 360, 45):
            import math
            r1, r2 = 22, 30
            cx, cy = ix + 25, iy + 25
            d.line([cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)),
                    cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a))], fill=RED, width=3)
    elif icon == "clock":
        d.rectangle([ix + 16, iy + 6, ix + 34, iy + 46], fill=NAVY)
        d.polygon([(ix + 10, iy + 6), (ix + 25, iy - 8), (ix + 40, iy + 6)], fill=NAVY)
        d.ellipse([ix + 17, iy + 12, ix + 33, iy + 28], fill=(255, 255, 255))
        d.line([ix + 25, iy + 20, ix + 25, iy + 14], fill=NAVY, width=2)
        d.line([ix + 25, iy + 20, ix + 30, iy + 20], fill=NAVY, width=2)
    elif icon == "pyramid":
        d.polygon([(ix, iy + 44), (ix + 25, iy + 4), (ix + 50, iy + 44)], fill=GOLD)
        d.polygon([(ix + 25, iy + 4), (ix + 25, iy + 44), (ix + 50, iy + 44)], fill=(170, 130, 20))
        d.ellipse([ix + 44, iy - 2, ix + 56, iy + 10], fill=(245, 200, 40))

# ---------------------------------------------------------------- bottom row (2 cards)
BY, BH, BW = 792, 128, 488
bot = [
    ("SOUTH KOREA", "Bank of Korea lifts rates to 3.25%",
     "Third hike since July as the chip boom drives growth: 2027 forecast raised to 4.1% from 2.9%.", "chart"),
    ("NEW ZEALAND", "Luxon one seat short of a majority",
     "Final count: his coalition holds 65 of 130 seats and must win over the centrist Opportunity Party.", "ballot"),
]
for i, (kick, head, deck, icon) in enumerate(bot):
    x = 24 + i * (BW + GAP)
    d.rounded_rectangle([x, BY, x + BW, BY + BH], radius=10, fill=CARD, outline=LINE, width=2)
    kicker(d, x + 14, BY + 12, kick)
    d.text((x + 14, BY + 38), head, font=f(DJB, 22), fill=INK)
    para(d, x + 14, BY + 70, deck, f(DJ, 15), MUTED, BW - 100, 20)
    ix, iy = x + BW - 78, BY + BH - 62
    if icon == "chart":
        for j, hgt in enumerate((14, 26, 40)):
            d.rectangle([ix + j * 18, iy + 48 - hgt, ix + j * 18 + 12, iy + 48], fill=NAVY if j < 2 else RED)
        d.line([ix, iy + 6, ix + 54, iy + 2], fill=RED, width=3)
        d.polygon([(ix + 46, iy - 4), (ix + 58, iy + 2), (ix + 46, iy + 8)], fill=RED)
    elif icon == "ballot":
        d.rectangle([ix + 6, iy + 14, ix + 54, iy + 48], fill=NAVY)
        d.rectangle([ix + 22, iy + 6, ix + 38, iy + 16], fill=(255, 255, 255))
        d.line([ix + 14, iy + 34, ix + 24, iy + 42], fill=(255, 255, 255), width=4)
        d.line([ix + 24, iy + 42, ix + 46, iy + 20], fill=(255, 255, 255), width=4)

# ---------------------------------------------------------------- ticker strip
TY = 932
d.rounded_rectangle([24, TY, W - 24, TY + 64], radius=8, fill=NAVY_DARK)
d.text((40, TY + 8), "ALSO TODAY:", font=f(DJB, 15), fill=GOLD)
para(d, 40, TY + 30, "FedEx jet off Miami runway, FAA ground stop, no injuries  ·  Depardieu ordered to stand trial",
     f(DJ, 14), (255, 255, 255), W - 80, 17)
para(d, 40, TY + 47, "Judge: FCC infringed ABC's free speech  ·  Brazil names Bradesco chief Trabuco finance minister",
     f(DJ, 14), (255, 255, 255), W - 80, 17)

# ---------------------------------------------------------------- footer
d.text((24, 1004), "Sources: Reuters, AP, CNN, BBC, The Times, WSJ, ONS, Bank of Korea  ·  All nine stories verified live on 27 November 2026",
       font=f(DJ, 12), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
