#!/usr/bin/env python3
"""Draw the front page of THE THURSDAY GAZETTE for 3 December 2026.

Everything here is flat vector drawing with Pillow: no photos, no
external assets. The page is 724x1024, the judge's maximum size.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 724, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (164, 31, 31)
BLUE = (38, 68, 104)
GREY = (110, 108, 100)
LIGHT = (228, 222, 206)
SKY = (52, 74, 102)
SMOKE = (150, 148, 140)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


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


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, w, color=INK, px=2):
    draw.rectangle([x, y, x + w, y + px - 1], fill=color)


def skyline(draw, x, y, w, h):
    """Kyiv skyline at dusk with smoke plumes."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # moon
    draw.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], fill=(240, 232, 200))
    # buildings, back row
    import random
    rnd = random.Random(7)
    bx = x
    while bx < x + w - 18:
        bw = rnd.randint(26, 46)
        bh = rnd.randint(38, h - 26)
        draw.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(30, 44, 62))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(bx + 5, bx + bw - 6, 11):
                if rnd.random() < 0.5:
                    draw.rectangle([wx, wy, wx + 4, wy + 6], fill=(232, 196, 90))
        bx += bw + 4
    # smoke plumes
    for cx, cy, r in [(x + 90, y + 30, 16), (x + 120, y + 14, 20), (x + 300, y + 22, 14),
                      (x + 330, y + 8, 18), (x + 520, y + 26, 15)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)
    # flames at a roofline
    for fx in (x + 200, x + 420):
        draw.polygon([(fx, y + h - 34), (fx + 10, y + h - 58), (fx + 20, y + h - 34)],
                     fill=(214, 90, 32))
    # caption bar
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(0, 0, 0))
    draw.text((x + 8, y + h - 19), "KYIV UNDER FIRE  •  EMBASSY FACADE DAMAGED",
              font=font(SANS_B, 11), fill=(255, 255, 255))


def thermometer(draw, x, y, w, h):
    """A globe warming past 2 degrees."""
    cx, cy, r = x + w // 2 - 10, y + h // 2, 52
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(96, 140, 178))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    # landmasses (schematic)
    draw.polygon([(cx - 34, cy - 26), (cx - 6, cy - 30), (cx + 2, cy - 8),
                  (cx - 18, cy - 2), (cx - 40, cy - 12)], fill=(74, 138, 74))
    draw.polygon([(cx + 8, cy + 6), (cx + 34, cy + 2), (cx + 30, cy + 26),
                  (cx + 4, cy + 30)], fill=(74, 138, 74))
    draw.polygon([(cx - 40, cy + 18), (cx - 22, cy + 12), (cx - 16, cy + 30),
                  (cx - 38, cy + 34)], fill=(74, 138, 74))
    # red mercury rising past the top
    draw.rectangle([cx + r + 8, cy - r - 6, cx + r + 20, cy + r], outline=INK, width=2)
    draw.rectangle([cx + r + 10, cy - r + 18, cx + r + 18, cy + r - 2], fill=RED)
    draw.text((cx, cy + r + 4), "+2.05°C", font=font(SANS_B, 14), fill=RED, anchor="ma")


def train_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 205, 182))
    # rails
    draw.rectangle([x, y + h - 26, x + w, y + h - 20], fill=INK)
    draw.rectangle([x, y + h - 12, x + w, y + h - 6], fill=INK)
    # train body
    draw.rectangle([x + 12, y + 22, x + w - 12, y + h - 30], fill=(34, 84, 44))
    draw.rectangle([x + 12, y + 22, x + w - 12, y + 34], fill=(200, 40, 40))
    for i in range(5):
        wx = x + 26 + i * 52
        draw.rectangle([wx, y + 40, wx + 34, y + 62], fill=(250, 244, 220))
    # wheels
    for wx in (x + 40, x + 110, x + 180, x + 250):
        draw.ellipse([wx, y + h - 38, wx + 18, y + h - 20], fill=INK)


def tanker_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(178, 198, 214))
    # sea
    draw.rectangle([x, y + h - 24, x + w, y + h], fill=(38, 68, 104))
    # tanker hull
    draw.polygon([(x + 14, y + 52), (x + w - 14, y + 52),
                  (x + w - 34, y + h - 24), (x + 34, y + h - 24)],
                 fill=(120, 40, 36))
    # bridge tower
    draw.rectangle([x + 40, y + 26, x + 78, y + 52], fill=(240, 240, 240))
    # cargo deck
    draw.rectangle([x + 96, y + 38, x + w - 60, y + 52], fill=(200, 196, 186))
    # smoke from a hit
    draw.ellipse([x + w - 90, y + 6, x + w - 58, y + 38], fill=SMOKE)
    draw.ellipse([x + w - 70, y - 2, x + w - 44, y + 22], fill=(120, 118, 110))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    CW = W - 2 * M

    # ---------- masthead ----------
    d.text((W // 2, 16), "THE THURSDAY GAZETTE", font=font(SERIF_B, 46),
           fill=INK, anchor="ma")
    rule(d, M, 74, CW, px=3)
    d.text((M, 84), "THURSDAY 3 DECEMBER 2026", font=font(SANS_B, 15), fill=INK)
    d.text((W - M, 84), "WORLD EDITION  •  No. 337", font=font(SANS_B, 15),
           fill=INK, anchor="ra")
    rule(d, M, 108, CW, px=1)

    y = 122
    # ---------- lead story ----------
    d.text((M, y), "WAR IN UKRAINE", font=font(SANS_B, 15), fill=RED)
    y += 22
    y = para(d, M, y, "RUSSIAN STRIKES KILL AT LEAST 25 ACROSS UKRAINE",
             font(SERIF_B, 37), CW, 42)
    y += 4
    y = para(d, M, y,
             "Drone and missile attacks leave 90 injured — 10 dead near Kyiv and six at a "
             "Kharkiv bus station. A drone damages the facade of the German embassy as "
             "Berlin accuses Moscow of duplicity.",
             font(SERIF, 16), CW, 21)
    y += 8
    skyline(d, M, y, CW, 120)
    y += 120 + 12
    rule(d, M, y, CW, px=2)
    y += 10

    # ---------- climate story ----------
    d.text((M + 150, y), "CLIMATE", font=font(SANS_B, 14), fill=RED)
    ty = y + 20
    y2 = para(d, M + 150, ty, "NOVEMBER: FIRST MONTH ABOVE 2°C",
              font(SERIF_B, 26), CW - 150, 30)
    y2 = para(d, M + 150, y2 + 2,
              "Copernicus says November 2026 averaged 2.05°C over pre-industrial levels — "
              "the first month on record past the Paris threshold.",
              font(SERIF, 14), CW - 150, 18)
    thermometer(d, M, y + 6, 140, 96)
    y = max(y2, y + 128)
    rule(d, M, y, CW, px=1)
    y += 10

    # ---------- two columns: Kim / Hormuz ----------
    col_w = (CW - 16) // 2
    d.text((M, y), "ASIA", font=font(SANS_B, 13), fill=RED)
    d.text((M + col_w + 16, y), "ENERGY", font=font(SANS_B, 13), fill=RED)
    y += 20
    hy = para(d, M, y, "KIM HEADS HOME AFTER XI TALKS",
              font(SERIF_B, 19), col_w, 23)
    hy2 = para(d, M + col_w + 16, y, "MINES HIT TWO TANKERS IN HORMUZ",
               font(SERIF_B, 19), col_w, 23)
    body_y = max(hy, hy2) + 2
    end1 = para(d, M, body_y,
                "Kim Jong Un leaves Beijing by train after a first state visit deepens "
                "ties with China.",
                font(SERIF, 13), col_w, 17)
    end2 = para(d, M + col_w + 16, body_y,
                "Iran's navy says mines struck two tankers in the strait, rattling oil "
                "markets.",
                font(SERIF, 13), col_w, 17)
    hy = max(end1, end2)
    train_scene(d, M, hy + 4, col_w, 78)
    tanker_scene(d, M + col_w + 16, hy + 4, col_w, 78)
    y = hy + 4 + 78 + 10
    rule(d, M, y, CW, px=1)
    y += 10

    # ---------- lower grid: four small stories ----------
    items = [
        ("MIDDLE EAST", "DEBRIS FROM HOUTHI MISSILE HITS RIYADH TOWER",
         "Four injured as an intercepted missile's wreckage falls on the Saudi capital."),
        ("GAZA", "STORM FLOODS 20,000 TENTS",
         "Winter storms swamp camps where 1.5 million people are displaced."),
        ("MIGRATION", "NEARLY 200 DEAD OR MISSING AT SEA",
         "Senegalese migrants feared lost after a boat capsizes on the Atlantic route."),
        ("SOUTH KOREA", "COURT UPHOLDS KIM KEON HEE TERM",
         "Supreme Court confirms five years for gifts taken for favours — nine in all."),
    ]
    gw = (CW - 16) // 2
    gy = y
    for i, (kick, head, body) in enumerate(items):
        cx = M + (i % 2) * (gw + 16)
        cy = gy + (i // 2) * 78
        d.text((cx, cy), kick, font=font(SANS_B, 11), fill=RED)
        cy = para(d, cx, cy + 15, head, font(SERIF_B, 15), gw, 18)
        para(d, cx, cy + 2, body, font(SERIF, 12), gw, 15)
    y = gy + 2 * 78 + 2
    rule(d, M, y, CW, px=2)
    y += 8

    # ---------- footer ticker ----------
    d.text((M, y), "ALSO TODAY", font=font(SANS_B, 12), fill=RED)
    y += 18
    y = para(d, M, y,
             "Warren Buffett dies at 96  •  Europa Clipper skims Earth tonight  •  "
             "UN famine warnings flash red",
             font(SANS, 12), CW, 16)
    y += 4
    rule(d, M, y, CW, px=1)
    d.text((W // 2, y + 6), "THE THURSDAY GAZETTE  •  THURSDAY 3 DECEMBER 2026",
           font=font(SANS, 11), fill=GREY, anchor="ma")
    # thin frame around the whole front page
    d.rectangle([5, 5, W - 6, H - 6], outline=INK, width=2)
    return img


if __name__ == "__main__":
    import os
    out = os.environ.get("OUT", "entry.png")
    page = build()
    page.save(out, "PNG", optimize=True)
    print(out, page.size)
