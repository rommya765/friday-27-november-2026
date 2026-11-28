#!/usr/bin/env python3
"""Render the Friday 27 November 2026 front page (news-image-20261127, v1).

Draws a one-page newspaper front in Pillow: 31 verified stories from
Friday 27 November 2026 (27 from make.fun's official edition of the day
plus 4 independently verified the same day), 3 large illustrated heroes,
10 smaller illustrated cards, an ALSO list, a dotted world map, a UTC
strip, a numbers box and a date check. Output: entry.png, 1024x1024.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (247, 242, 231)
PAPER = (252, 250, 244)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (158, 27, 31)
GOLD = (198, 148, 32)
INK = (24, 24, 24)
GREY = (96, 96, 96)
LINE = (180, 172, 150)
GREEN = (28, 110, 66)
ORANGE = (214, 110, 20)
SKY = (178, 214, 235)

FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"


def font(path, size):
    return ImageFont.truetype(path, size)


def serif_b(s):
    return font(f"{FD}/DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font(f"{FD}/DejaVuSerif.ttf", s)


def serif_i(s):
    return font("/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", s)


def sans(s):
    return font(f"{FL}/LiberationSans-Regular.ttf", s)


def sans_b(s):
    return font(f"{FL}/LiberationSans-Bold.ttf", s)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text(d, x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def para(d, x, y, s, f, maxw, fill=INK, lh=None, max_lines=None):
    lines = wrap(d, s, f, maxw)
    if max_lines:
        lines = lines[:max_lines]
    lh = lh or int(f.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def sky(d, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def badge(d, x, y, s, fill, fg=(255, 255, 255), f=None):
    f = f or sans_b(11)
    tw = d.textlength(s, font=f) + 12
    d.rounded_rectangle([x, y, x + tw, y + 18], radius=3, fill=fill)
    d.text((x + 6, y + 3), s, font=f, fill=fg)
    return tw


def num_circle(d, x, y, n):
    d.ellipse([x, y, x + 24, y + 24], fill=NAVY, outline=(255, 255, 255), width=2)
    d.text((x + 12, y + 4), str(n), font=sans_b(14), fill=(255, 255, 255), anchor="ma")


def tag(d, x, y, kind):
    fill = {"REPORTED": GREEN, "CLAIM": ORANGE, "ONGOING": NAVY2}.get(kind, GREEN)
    return badge(d, x, y, kind, fill)


def chip(d, x, y, s, fill):
    f = sans_b(10)
    tw = d.textlength(s, font=f) + 10
    d.rounded_rectangle([x, y, x + tw, y + 16], radius=3, fill=fill)
    d.text((x + 5, y + 3), s, font=f, fill=(255, 255, 255))
    return tw


# ---------------------------------------------------------------- scenes
def scene_nz(d, x, y, w, h):
    sky(d, x, y, w, h, (168, 208, 232), (226, 238, 226))
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=(250, 224, 130))
    d.polygon([(x, y + h), (x, y + h - 26), (x + w, y + h - 34), (x + w, y + h)],
              fill=(120, 168, 96))
    # parliament block + beehive tower
    d.rectangle([x + 12, y + h - 62, x + 92, y + h - 26], fill=(214, 208, 196))
    for i in range(5):
        d.rectangle([x + 20 + i * 15, y + h - 56, x + 28 + i * 15, y + h - 30],
                    fill=(150, 144, 130))
    for i, ww in enumerate((40, 34, 28, 20)):
        d.rectangle([x + 132 - ww // 2, y + h - 34 - (3 - i) * 13,
                     x + 132 + ww // 2, y + h - 24 - (3 - i) * 13],
                    fill=(196, 188, 172))
    # stacked seat bar: GOV 65 / LEFT 58 / TOP 7 of 130
    bx, by, bw = x + 12, y + h - 20, w - 24
    d.rectangle([bx, by, bx + bw, by + 10], fill=(200, 200, 200))
    d.rectangle([bx, by, bx + bw * 65 // 130, by + 10], fill=NAVY2)
    d.rectangle([bx + bw * 65 // 130, by, bx + bw * 123 // 130, by + 10], fill=RED)
    d.rectangle([bx + bw * 123 // 130, by, bx + bw, by + 10], fill=(120, 120, 120))
    d.text((x + w - 12, y + h - 34), "65 / 130", font=sans_b(11),
           fill=NAVY, anchor="ra")


def scene_wallst(d, x, y, w, h):
    sky(d, x, y, w, h, (150, 190, 225), (240, 236, 220))
    for bx, bw, bh in ((8, 34, 78), (48, 26, 100), (80, 40, 64), (126, 30, 92),
                       (162, 36, 70), (204, 28, 84)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(38, 54, 84))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            for wx in range(x + bx + 5, x + bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 4, wy + 6], fill=(250, 220, 110))
    pts = [(x + 6, y + h - 34), (x + 60, y + h - 52), (x + 110, y + h - 40),
           (x + 160, y + h - 66), (x + 210, y + h - 78), (x + w - 6, y + h - 92)]
    d.line(pts, fill=(24, 140, 70), width=4)
    d.polygon(pts + [(x + w - 6, y + h), (x + 6, y + h)], fill=(205, 235, 210))
    # small US flag
    fx, fy = x + w - 52, y + 10
    for i in range(7):
        d.rectangle([fx, fy + i * 4, fx + 34, fy + i * 4 + 4],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 15, fy + 16], fill=NAVY2)


def scene_hormuz(d, x, y, w, h):
    sky(d, x, y, w, h * 2 // 5, (190, 215, 230), (235, 225, 200))
    d.rectangle([x, y + h * 2 // 5, x + w, y + h], fill=(42, 96, 140))
    for i in range(5):
        d.arc([x + 10 + i * 44, y + h - 26, x + 54 + i * 44, y + h - 6],
              200, 340, fill=(200, 225, 240), width=2)
    # tanker
    d.rectangle([x + 30, y + h - 62, x + w - 40, y + h - 34], fill=(150, 40, 36))
    d.rectangle([x + w - 78, y + h - 88, x + w - 44, y + h - 60],
                fill=(235, 232, 225))
    d.rectangle([x + 44, y + h - 88, x + 52, y + h - 62], fill=(90, 40, 36))
    # fire + smoke on the tanker deck
    for ox, oy, r, c in ((x + 78, y + h - 72, 11, ORANGE), (x + 96, y + h - 80, 8, GOLD),
                         (x + 66, y + h - 82, 7, RED)):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=c)
    for ox, oy, r in ((x + 88, y + h - 96, 9), (x + 102, y + h - 108, 11),
                      (x + 116, y + h - 96, 8)):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(70, 70, 70))
    # map inset, bottom-right over the sea
    ix, iy, iw, ih = x + w - 66, y + h - 46, 58, 38
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(240, 232, 208),
                outline=NAVY, width=1)
    d.polygon([(ix + 4, iy + 6), (ix + 30, iy + 4), (ix + 54, iy + 12),
               (ix + 50, iy + 30), (ix + 20, iy + 36), (ix + 6, iy + 26)],
              fill=(190, 200, 150))
    d.line([(ix + 8, iy + 30), (ix + 46, iy + 14)], fill=(42, 96, 140), width=3)
    d.text((ix + 4, iy + ih - 11), "HORMUZ", font=sans_b(7), fill=NAVY)


def scene_belgrade(d, x, y, w, h):
    sky(d, x, y, w, h, (190, 210, 225), (238, 236, 224))
    d.rectangle([x + 10, y + h - 40, x + 70, y + h - 8], fill=(150, 146, 138))
    d.polygon([(x + 6, y + h - 40), (x + 40, y + h - 58), (x + 74, y + h - 40)],
              fill=(120, 40, 40))
    # ballot box + paper
    d.rectangle([x + 96, y + h - 44, x + 150, y + h - 10], fill=NAVY2)
    d.rectangle([x + 92, y + h - 50, x + 154, y + h - 42], fill=(30, 60, 110))
    d.rectangle([x + 118, y + h - 66, x + 128, y + h - 50], fill=(255, 255, 255),
                outline=RED, width=1)
    # flask
    d.polygon([(x + 168, y + h - 62), (x + 176, y + h - 62), (x + 176, y + h - 44),
               (x + 186, y + h - 18), (x + 158, y + h - 18), (x + 168, y + h - 44)],
              outline=INK, width=2)
    d.polygon([(x + 164, y + h - 30), (x + 180, y + h - 30), (x + 186, y + h - 18),
               (x + 158, y + h - 18)], fill=(60, 180, 110))


def scene_tokyo(d, x, y, w, h):
    sky(d, x, y, w, h, (200, 220, 235), (245, 240, 225))
    bars = [26, 34, 30, 44, 40, 56, 62]
    for i, bh in enumerate(bars):
        bx = x + 12 + i * 15
        d.rectangle([bx, y + h - 12 - bh, bx + 10, y + h - 12],
                    fill=GREEN if i in (3, 5, 6) else RED)
    # Tokyo tower
    tx = x + w - 52
    d.polygon([(tx, y + 6), (tx + 34, y + 6), (tx + 44, y + h - 12),
               (tx - 10, y + h - 12)], outline=(200, 90, 40), width=3)
    d.line([(tx + 17, y + 6), (tx + 17, y + h - 12)], fill=(200, 90, 40), width=2)
    d.line([(tx - 2, y + h - 40), (tx + 36, y + h - 40)], fill=(200, 90, 40), width=2)


def scene_melbourne(d, x, y, w, h):
    sky(d, x, y, w, h, (150, 180, 210), (210, 225, 235))
    d.ellipse([x + 6, y + h - 46, x + w - 6, y + h - 4], fill=(56, 140, 70))
    d.ellipse([x + 26, y + h - 38, x + w - 26, y + h - 12], outline=(255, 255, 255),
              width=2)
    d.line([(x + w // 2, y + h - 38), (x + w // 2, y + h - 12)],
           fill=(255, 255, 255), width=2)
    # football
    d.ellipse([x + w // 2 - 16, y + h - 66, x + w // 2 + 16, y + h - 46],
              fill=(150, 80, 40))
    d.line([(x + w // 2 - 10, y + h - 56), (x + w // 2 + 10, y + h - 56)],
           fill=(255, 255, 255), width=2)
    # rain
    for rx in range(x + 14, x + w - 8, 18):
        d.line([(rx, y + 8), (rx - 4, y + 20)], fill=(180, 200, 220), width=2)
    # stands
    d.rectangle([x + 8, y + 8, x + w - 8, y + 22], fill=(60, 60, 90))
    for cx in range(x + 14, x + w - 10, 10):
        d.ellipse([cx, y + 12, cx + 5, y + 17], fill=(220, 220, 220))

def scene_marseille(d, x, y, w, h):
    sky(d, x, y, w, h, (90, 90, 120), (170, 170, 190))
    d.rectangle([x + 8, y + h - 34, x + w - 8, y + h - 8], fill=(46, 130, 64))
    for row in range(3):
        for cx in range(x + 14, x + w - 10, 11):
            d.ellipse([cx, y + 26 + row * 10, cx + 6, y + 32 + row * 10],
                      fill=(220, 220, 220) if (cx + row) % 22 else RED)
    for fx in (x + 30, x + w - 46):
        d.line([(fx, y + 12), (fx, y + 34)], fill=(200, 200, 200), width=3)
        d.ellipse([fx - 8, y + 4, fx + 8, y + 16], fill=(250, 230, 120))
    for ox, oy, r in ((x + 60, y + h - 44, 12), (x + 84, y + h - 56, 9),
                      (x + 108, y + h - 42, 10)):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(215, 70, 50))


def scene_darfur(d, x, y, w, h):
    sky(d, x, y, w, h, (235, 180, 110), (245, 220, 170))
    d.ellipse([x + w - 44, y + 8, x + w - 16, y + 36], fill=(250, 200, 90))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(170, 130, 80))
    # acacia
    d.line([(x + 34, y + h - 18), (x + 34, y + h - 52)], fill=(90, 60, 30), width=4)
    d.ellipse([x + 12, y + h - 62, x + 58, y + h - 48], fill=(70, 110, 50))
    # huts
    for hx in (70, 112, 150):
        d.polygon([(hx, y + h - 44), (hx + 16, y + h - 58), (hx + 32, y + h - 44)],
                  fill=(150, 100, 50))
        d.rectangle([hx + 4, y + h - 44, hx + 28, y + h - 18], fill=(190, 150, 100))
    # smoke
    for ox, oy, r in ((x + 128, y + h - 66, 7), (x + 134, y + h - 76, 9),
                      (x + 140, y + h - 86, 6)):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(110, 110, 110))


def scene_drones(d, x, y, w, h):
    sky(d, x, y, w, h, (18, 28, 58), (60, 70, 110))
    for sx, sy in ((x + 20, y + 10), (x + 90, y + 22), (x + 160, y + 8),
                   (x + 60, y + 34), (x + 130, y + 40)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    for bx, bw, bh in ((6, 30, 34), (42, 22, 48), (70, 36, 28), (112, 26, 42),
                       (144, 32, 30), (182, 22, 38)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(12, 16, 34))
    # drones: small crosses with rotor dots
    for dx, dy in ((x + 44, y + 26), (x + 104, y + 16), (x + 158, y + 30),
                   (x + 76, y + 44)):
        d.line([(dx - 8, dy), (dx + 8, dy)], fill=(220, 220, 220), width=2)
        d.line([(dx, dy - 5), (dx, dy + 5)], fill=(220, 220, 220), width=2)
        d.ellipse([dx - 11, dy - 2, dx - 7, dy + 2], fill=(220, 220, 220))
        d.ellipse([dx + 7, dy - 2, dx + 11, dy + 2], fill=(220, 220, 220))
    # explosions
    for ex, ey, r, c in ((x + 56, y + h - 52, 9, ORANGE), (x + 128, y + h - 46, 11, GOLD),
                         (x + 170, y + h - 56, 7, RED)):
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)


def scene_seoul(d, x, y, w, h):
    sky(d, x, y, w, h, (170, 205, 230), (235, 240, 238))
    d.rectangle([x, y + h * 3 // 5, x + w, y + h], fill=(52, 110, 150))
    for i in range(4):
        d.arc([x + 8 + i * 46, y + h - 24, x + 52 + i * 46, y + h - 4],
              200, 340, fill=(200, 225, 240), width=2)
    # boat
    d.polygon([(x + 40, y + h - 52), (x + 150, y + h - 52), (x + 138, y + h - 30),
               (x + 52, y + h - 30)], fill=(120, 80, 40))
    d.line([(x + 95, y + h - 86), (x + 95, y + h - 52)], fill=(90, 60, 30), width=3)
    d.polygon([(x + 95, y + h - 86), (x + 122, y + h - 66), (x + 95, y + h - 66)],
              fill=(240, 235, 220))
    for fx in range(6):
        px = x + 56 + fx * 15
        d.ellipse([px, y + h - 66, px + 8, y + h - 58], fill=(230, 200, 160))
        d.rectangle([px - 1, y + h - 58, px + 9, y + h - 52], fill=NAVY2)


def scene_madurai(d, x, y, w, h):
    sky(d, x, y, w, h, (245, 210, 150), (250, 235, 200))
    # gopuram tiers
    cx = x + w // 2
    for i, ww in enumerate((96, 80, 64, 48, 32)):
        yy = y + h - 22 - i * 11
        d.rectangle([cx - ww // 2, yy - 9, cx + ww // 2, yy + 2],
                    fill=[(180, 60, 50), (200, 120, 40), (60, 130, 90),
                          (40, 90, 160), (150, 60, 120)][i])
    d.polygon([(cx - 6, y + h - 80), (cx + 6, y + h - 80), (cx, y + h - 92)],
              fill=GOLD)
    # lamp flame
    d.ellipse([x + 16, y + h - 30, x + 34, y + h - 12], fill=(120, 80, 30))
    d.ellipse([x + 21, y + h - 44, x + 31, y + h - 28], fill=ORANGE)
    d.ellipse([x + 24, y + h - 38, x + 30, y + h - 28], fill=GOLD)


def scene_spain(d, x, y, w, h):
    sky(d, x, y, w, h, (200, 215, 235), (242, 238, 226))
    # bar chart PP vs PSOE
    d.rectangle([x + 22, y + h - 50, x + 62, y + h - 14], fill=(40, 90, 170))
    d.rectangle([x + 76, y + h - 45, x + 116, y + h - 14], fill=RED)
    d.text((x + 42, y + h - 64), "29.5", font=sans_b(12), fill=NAVY, anchor="ma")
    d.text((x + 96, y + h - 59), "27.2", font=sans_b(12), fill=NAVY, anchor="ma")
    d.text((x + 42, y + h - 12), "PP", font=sans_b(10), fill=NAVY, anchor="ma")
    d.text((x + 96, y + h - 12), "PSOE", font=sans_b(10), fill=NAVY, anchor="ma")
    # ballot box
    d.rectangle([x + 132, y + h - 44, x + 180, y + h - 12], fill=NAVY2)
    d.rectangle([x + 128, y + h - 50, x + 184, y + h - 42], fill=(30, 60, 110))
    d.rectangle([x + 152, y + h - 64, x + 162, y + h - 50], fill=(255, 255, 255),
                outline=RED, width=1)


def scene_china(d, x, y, w, h):
    sky(d, x, y, w, h, (235, 200, 180), (250, 235, 210))
    # Shanghai tower
    tx = x + w - 58
    d.polygon([(tx, y + 8), (tx + 26, y + 8), (tx + 20, y + h - 10),
               (tx + 6, y + h - 10)], fill=(90, 90, 110))
    d.line([(tx + 13, y + 8), (tx + 13, y - 2)], fill=(90, 90, 110), width=3)
    for by, bh in ((y + h - 44, 34), (y + h - 30, 20)):
        d.rectangle([x + 14, by, x + 34, by + bh], fill=(120, 120, 130))
    pts = [(x + 8, y + h - 30), (x + 50, y + h - 44), (x + 90, y + h - 36),
           (x + 130, y + h - 58), (x + 165, y + h - 70), (x + w - 8, y + h - 84)]
    d.line(pts, fill=RED, width=4)
    for px, py in pts[1:]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)


SCENES = {1: scene_nz, 2: scene_wallst, 3: scene_hormuz, 4: scene_belgrade,
          5: scene_tokyo, 6: scene_melbourne, 7: scene_marseille,
          8: scene_darfur, 9: scene_drones, 10: scene_seoul,
          11: scene_madurai, 12: scene_spain, 13: scene_china}

# ---------------------------------------------------------------- data
# (num, region, kicker, headline, body, source, tag, badge, city)
HEROES = [
    (1, "OCEANIA · ELECTION", "WELLINGTON",
     "NZ coalition falls one seat short in final count",
     "Special votes leave the coalition on 65 of 130 seats; 7 MPs hold the balance.",
     "Electoral Commission · ABC · Reuters", "REPORTED", "65 NEEDED"),
    (2, "AMERICAS · MARKETS", "NEW YORK",
     "Wall St rally caps its best week in 19 months",
     "S&P 500 +1.60% to 7,297.49; Nasdaq +2.31% in a half-day session, tech leading.",
     "NYSE close · CNBC · Quartz", "REPORTED", "S&P +1.60%"),
    (3, "MIDDLE EAST · IRAN WAR", "STRAIT OF HORMUZ",
     "Iran says a tanker hit its mines in Hormuz",
     "IRGC navy: a ship on an 'unauthorised' route exploded and burned. Unconfirmed.",
     "IRGC statement · AP · The Hill", "CLAIM", "IRAN CLAIM"),
]

SMALL = [
    (4, "EUROPE · POLITICS", "BELGRADE",
     "Students pick chemist Šaćir for president",
     "Academician and newcomer to run in the 27 December vote.",
     "Al Jazeera · Morning Star", "REPORTED", "27 DEC"),
    (5, "ASIA · ECONOMY", "TOKYO",
     "Tokyo inflation 2.9%; Nikkei jumps 2.11%",
     "Core prices back to December BOJ hike; index nears 58,712.",
     "Japan Times · Investing.com", "REPORTED", "NIKKEI +2.11%"),
    (6, "OCEANIA · AFLW", "MELBOURNE",
     "North Melbourne win a third straight flag",
     "Beat Melbourne 44–18 in the rain; the first AFLW three-peat.",
     "ABC · AFL", "REPORTED", "44–18"),
    (7, "EUROPE · FOOTBALL", "MARSEILLE",
     "Fan violence: UEFA and police open inquiries",
     "Five in hospital after Levski Sofia and Marseille fans clash.",
     "France 24 · AFP", "ONGOING", "5 IN HOSPITAL"),
    (8, "AFRICA · WAR", "EAST DARFUR",
     "RSF raids kill 14 in Darfur and Kordofan",
     "Rights group says villages were attacked over three days.",
     "Sudan rights group · MEMO", "REPORTED", "14 KILLED"),
    (9, "EUROPE · WAR", "KYIV",
     "Russia fires 155 drones at Ukraine overnight",
     "Air defences shoot down 110; strikes hit energy and rail in nine regions.",
     "Ukrinform · Euronews", "REPORTED", "155 DRONES"),
    (10, "ASIA · KOREAS", "OFF KOREA",
     "Seoul returns six North Koreans found adrift",
     "Fishermen on a drifting boat chose to go home, Seoul says.",
     "Japan Times · Yonhap", "REPORTED", "6 RETURNED"),
    (11, "ASIA · COURTS", "MADURAI",
     "Top court orders lamp lit on disputed hill",
     "Temple trust suspended; Modi praises Thiruparankundram order.",
     "Punjab Kesari · Vartha Bharati", "REPORTED", None),
    (12, "EUROPE · ELECTION", "MADRID",
     "Spain's campaign ends before Sunday's vote",
     "Sánchez vows to defy polls; PP 29.5%, Socialists 27.2%.",
     "Reuters · POLITICO poll", "ONGOING", "29 NOV VOTE"),
    (13, "ASIA · MARKETS", "SHANGHAI",
     "China stocks surge most in two years",
     "CSI 300 +4.2% as Beijing vows a bigger role for state-backed buyers.",
     "Reuters · Xinhua", "REPORTED", "CSI 300 +4.2%"),
]

# (num, code, headline, source)
ALSO = [
    (14, "US", "Gold lifts off a 15-month low", "New York · about $3,591/oz · CNBC"),
    (15, "US", "US 10-year yield near 4.91%", "New York · jobs data next week · CNBC"),
    (16, "US", "SpaceX shares jump over 4%", "New York · valuation $1.4tn · Reuters"),
    (17, "BR", "Brazil keeps ex-BR chief jailed", "Brasília · probe extended 60 days · STF"),
    (18, "BR", "Lula: no cuts to benefits for poor", "Niterói · speech to students · Rio Times"),
    (19, "GB", "FTSE 100 closes up 0.77%", "London · Investing.com"),
    (20, "IT", "Meloni: EU 'far' from budget deal", "Rome · €1.6tn plan · Reuters"),
    (21, "UA", "Zelenskyy rebukes 'my friend' jibe", "Kyiv · Trump on Putin · Reuters"),
    (22, "TR", "Turkey summons Georgia's envoy", "Ankara · drone attack · Anadolu"),
    (23, "FR", "1.5 million in France short of water", "Paris · 89,000 under curbs · France 24"),
    (24, "IL", "Eisenkot aims for a cabinet in 8 days", "Jerusalem · mandate to form · ToI"),
    (25, "PK", "Islamabad hosts defence-pact talks", "Makkah alliance · Red Zone shift · Dawn"),
    (26, "AU", "ACCC warns on AI sale deals", "Sydney · Black Friday fakes · ABC"),
    (27, "AU", "Hunter rail strike called off", "Newcastle · pay deal struck · ABC"),
    (28, "DE", "SAP weighs 10,000+ job cuts", "Walldorf · restructure · Bloomberg"),
    (29, "QA", "Antonelli fastest in Qatar GP", "Lusail · 1:23.077, Russell +0.127 · Pirelli"),
    (30, "PK", "Pakistan checks Libya boat", "Tripoli · capsizing unverified · Dawn"),
    (31, "QA", "F2 pole to debutant Ugochukwu", "Lusail · 1:35.818 on debut · Formula 1"),
]

NUMBERS = [
    ("65/130", "NZ seats: 66 needed"),
    ("+1.60%", "S&P 500 close: 7,297.49"),
    ("2.9%", "Tokyo inflation, Nov"),
    ("44–18", "AFLW final win"),
    ("155", "Drones fired overnight"),
    ("+4.2%", "CSI 300 gain in 2 years"),
]

UTC_STRIP = [("01:00", "NZ count"), ("06:30", "Nikkei +2.11%"),
             ("09:00", "155 drones"), ("11:15", "AFLW three-peat"),
             ("16:30", "FTSE +0.77%"), ("18:00", "S&P +1.60%")]

DATE_CHECK = ("Left out because they happened on an earlier day: "
              "Macy's 100th parade postponed Thu 26 Nov · "
              "Mumbai marks 18 years since 26/11 Thu 26 Nov · "
              "Ebola in Congo, 12,021 cases Thu 26 Nov · "
              "Bank of Korea holds rate at 3.25% Thu 26 Nov · "
              "Bangkok refinery blast Thu 26 Nov")

# dots map: coarse land grid (lon -170..190 step 10, lat 75..-55 step 10)
LAND = {
    (-160, 65), (-150, 65), (-140, 65), (-130, 60), (-120, 60), (-110, 60),
    (-100, 60), (-90, 60), (-80, 55), (-70, 55), (-60, 55), (-160, 55),
    (-150, 55), (-140, 55), (-130, 50), (-120, 50), (-110, 45), (-100, 45),
    (-90, 45), (-80, 40), (-70, 40), (-120, 35), (-110, 35), (-100, 35),
    (-90, 35), (-80, 35), (-100, 30), (-90, 30), (-80, 30), (-100, 25),
    (-90, 25), (-80, 25), (-100, 20), (-90, 15), (-80, 10), (-70, 10),
    (-60, 10), (-80, 5), (-70, 0), (-60, -5), (-70, -10), (-60, -15),
    (-50, -10), (-40, -5), (-60, -25), (-50, -20), (-40, -15), (-50, -30),
    (-40, -25), (-60, -35), (-50, -35), (-10, 65), (0, 65), (10, 65),
    (20, 65), (30, 65), (0, 60), (10, 60), (20, 60), (30, 60), (40, 60),
    (-10, 55), (0, 55), (10, 55), (20, 55), (30, 55), (40, 55), (50, 60),
    (60, 60), (70, 65), (80, 65), (90, 65), (100, 65), (110, 65), (120, 65),
    (130, 65), (140, 65), (150, 65), (160, 65), (170, 65), (-10, 50),
    (0, 50), (10, 50), (20, 50), (30, 50), (40, 50), (50, 50), (60, 50),
    (70, 50), (80, 50), (90, 50), (100, 50), (110, 50), (120, 50),
    (130, 50), (140, 50), (0, 45), (10, 45), (20, 45), (30, 45), (40, 45),
    (90, 45), (100, 45), (110, 45), (120, 45), (130, 45), (140, 40),
    (0, 40), (10, 40), (20, 40), (30, 40), (40, 40), (100, 40), (110, 40),
    (120, 40), (130, 35), (140, 35), (0, 35), (10, 35), (20, 35), (30, 35),
    (40, 35), (100, 35), (110, 35), (120, 35), (130, 30), (100, 30),
    (110, 30), (120, 30), (100, 25), (110, 25), (120, 25), (100, 20),
    (110, 20), (100, 15), (110, 15), (100, 10), (110, 10), (120, 10),
    (100, 5), (110, 5), (120, 5), (130, 0), (140, 0), (150, -5), (140, -10),
    (150, -15), (140, -20), (150, -25), (140, -30), (150, -35), (140, -40),
    (10, 30), (20, 30), (30, 25), (40, 25), (30, 20), (40, 20), (20, 15),
    (30, 15), (40, 15), (20, 10), (30, 10), (40, 10), (10, 5), (20, 5),
    (30, 5), (40, 5), (10, 0), (20, 0), (30, 0), (40, 0), (10, -5),
    (20, -5), (30, -5), (40, -5), (10, -10), (20, -10), (30, -10),
    (40, -10), (10, -15), (20, -15), (30, -15), (20, -20), (30, -20),
    (20, -25), (30, -25), (20, -30), (30, -30),
}
PINS = {1: (-41, 175), 2: (-74, 41), 3: (56, 26), 5: (139, 36), 6: (145, -38),
        9: (31, 50), 13: (121, 31), 8: (25, 13), 12: (-4, 40), 31: (51, 25)}

# ---------------------------------------------------------------- layout
def draw_hero(d, x, y, w, h, st):
    num, kicker, city, head, body, src, tagk, bdg = st
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    ih = 112
    SCENES[num](d, x + 1, y + 1, w - 2, ih)
    num_circle(d, x + 8, y + 8, num)
    if bdg:
        bw = d.textlength(bdg, font=sans_b(11)) + 12
        badge(d, x + w - bw - 8, y + 8, bdg, NAVY)
    ty = y + ih + 8
    text(d, x + 8, ty, city, sans_b(12), fill=NAVY)
    tag(d, x + w - 92, ty - 1, tagk)
    ty += 18
    text(d, x + 8, ty, kicker, sans_b(11), fill=RED)
    ty += 15
    ty = para(d, x + 8, ty, head, serif_b(19), w - 16, lh=21, max_lines=3)
    ty += 4
    ty = para(d, x + 8, ty, body, sans(11), w - 16, lh=13, max_lines=2,
              fill=(60, 60, 60))
    text(d, x + 8, y + h - 15, src, sans(10), fill=GREY)


def draw_small(d, x, y, w, h, st):
    num, kicker, city, head, body, src, tagk, bdg = st
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    ih = 70
    SCENES[num](d, x + 1, y + 1, w - 2, ih)
    num_circle(d, x + 6, y + 6, num)
    if bdg:
        bw = d.textlength(bdg, font=sans_b(10)) + 10
        badge(d, x + w - bw - 6, y + 6, bdg, NAVY, f=sans_b(10))
    ty = y + ih + 6
    text(d, x + 7, ty, city, sans_b(11), fill=NAVY)
    tag(d, x + w - 78, ty - 1, tagk)
    ty += 16
    text(d, x + 7, ty, kicker, sans_b(10), fill=RED)
    ty += 13
    ty = para(d, x + 7, ty, head, serif_b(15), w - 14, lh=16, max_lines=3)
    ty += 3
    para(d, x + 7, ty, body, sans(11), w - 14, lh=12, max_lines=2,
         fill=(60, 60, 60))
    text(d, x + 7, y + h - 13, src, sans(9), fill=GREY)


def draw_numbers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY, outline=NAVY)
    text(d, x + 10, y + 8, "THE DAY IN NUMBERS", sans_b(13), fill=(255, 255, 255))
    d.line([(x + 10, y + 28), (x + w - 10, y + 28)], fill=GOLD, width=2)
    yy = y + 36
    for big, lab in NUMBERS:
        text(d, x + 10, yy, big, serif_b(22), fill=GOLD)
        para(d, x + 102, yy + 4, lab, sans(11), w - 112, fill=(225, 225, 225),
             lh=13, max_lines=2)
        yy += 38


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 230), outline=LINE, width=1)
    text(d, x + 8, y + 5, "WHERE IT HAPPENED", sans_b(11), fill=NAVY)
    text(d, x + w - 8, y + 5, "pins = stories", sans(9), fill=GREY, anchor="ra")
    mx, my = x + 6, y + 22
    mw, mh = w - 12, h - 28
    for lon, lat in LAND:
        px = mx + (lon + 170) / 360 * mw
        py = my + (75 - lat) / 130 * mh
        d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(150, 175, 120))
    for num, (lon, lat) in PINS.items():
        px = mx + (lon + 170) / 360 * mw
        py = my + (75 - lat) / 130 * mh
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255),
                  width=1)
        d.text((px, py - 5), str(num), font=sans_b(7), fill=(255, 255, 255),
               anchor="ma")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # top bar
    text(d, 12, 3, "THE WORLD IN ONE DAY", sans_b(13), fill=NAVY)
    text(d, W - 12, 3, "31 STORIES · 6 REGIONS · ALL FROM THIS ONE DAY",
         sans_b(13), fill=RED, anchor="ra")
    d.line([(12, 22), (W - 12, 22)], fill=NAVY, width=2)
    # masthead (shrink to fit)
    size = 68
    while d.textlength("Friday 27 November 2026", font=serif_b(size)) > W - 24 and size > 40:
        size -= 2
    text(d, W // 2, 26, "Friday 27 November 2026", serif_b(size), fill=NAVY,
         anchor="ma")
    # deck
    deck = ("NZ coalition loses its majority in final count · "
            "Wall St caps best week in 19 months · "
            "Iran says Hormuz tanker hit its mines")
    text(d, W // 2, 104, deck, serif_i(18), fill=RED, anchor="ma")
    # region pills
    regions = [("EUROPE 9", NAVY2), ("MIDDLE EAST 5", (120, 60, 20)),
               ("AFRICA 1", (150, 90, 20)), ("ASIA 6", GREEN),
               ("AMERICAS 6", (120, 40, 90)), ("OCEANIA 4", (20, 90, 120))]
    total = sum(d.textlength(s, font=sans_b(12)) + 18 for s, _ in regions) + 5 * 8
    rx = (W - total) // 2
    for s, c in regions:
        rx += badge(d, rx, 130, s, c) + 8
    # UTC strip
    d.rectangle([12, 154, W - 12, 176], fill=NAVY)
    text(d, 20, 159, "UTC", sans_b(12), fill=GOLD)
    ux = 62
    for t, lab in UTC_STRIP:
        text(d, ux, 159, t, sans_b(12), fill=GOLD)
        ux += d.textlength(t, font=sans_b(12)) + 6
        text(d, ux, 159, lab, sans(12), fill=(255, 255, 255))
        ux += d.textlength(lab, font=sans(12)) + 18
    # heroes + numbers
    hy, hh = 182, 272
    hw = 244
    for i, st in enumerate(HEROES):
        draw_hero(d, 12 + i * (hw + 8), hy, hw, hh, st)
    draw_numbers(d, 12 + 3 * (hw + 8), hy, hw, hh)
    # small rows
    sw = 194
    for row, items in enumerate((SMALL[:5], SMALL[5:])):
        yy = 460 + row * 202
        for i, st in enumerate(items):
            draw_small(d, 12 + i * (sw + 7), yy, sw, 196, st)
    # ALSO + map
    ay = 866
    text(d, 12, ay, "ALSO ON FRIDAY 27 NOVEMBER", sans_b(13), fill=NAVY)
    d.line([(12, ay + 18), (756, ay + 18)], fill=RED, width=2)
    colw = 248
    for ci in range(3):
        cx = 12 + ci * colw
        for ri in range(6):
            it = ALSO[ci * 6 + ri]
            num, code, head, src = it
            yy = ay + 24 + ri * 13
            d.text((cx, yy), f"{num}", font=sans_b(10), fill=RED)
            chip(d, cx + 22, yy, code, NAVY2)
            text(d, cx + 52, yy, head, sans_b(10), fill=INK)
    draw_map(d, 768, ay, W - 12 - 768, 98)
    # date check
    dy = 966
    d.rectangle([12, dy, W - 12, dy + 42], outline=RED, width=2, fill=(255, 244, 240))
    text(d, 20, dy + 3, "DATE CHECK", sans_b(12), fill=RED)
    para(d, 20, dy + 18, DATE_CHECK, sans(10), W - 40, lh=12, max_lines=2)
    text(d, W // 2, 1012, "HOW SURE: REPORTED = carried by the day's wires or officials · "
         "CLAIM = one side's account, labelled as such · ONGOING = still unfolding. "
         "Scenes are drawn illustrations, not photographs.",
         sans(9), fill=GREY, anchor="ma")
    img.save(OUT, "PNG", optimize=True)
    print(f"{OUT}: {os.path.getsize(OUT)} bytes, {img.size}")


if __name__ == "__main__":
    main()
