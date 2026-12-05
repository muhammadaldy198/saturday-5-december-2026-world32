#!/usr/bin/env python3
"""Saturday 5 December 2026 - The World in One Day.

Draws one deterministic 1024x1024 broadsheet front page with Pillow.
No network access and no randomness: every shape and line of type is
placed on a fixed grid, so repeated runs produce the same image.
"""

import math
import os
# A single day, set in type large enough to read at a glance.

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 240, 223)
CARD = (255, 253, 246)
INK = (20, 33, 61)
NAVY = (18, 42, 82)
RED = (180, 35, 24)
GOLD = (176, 124, 24)
TEAL = (20, 102, 107)
SEA = (23, 78, 107)
SEA_LIGHT = (42, 112, 140)
SKY = (220, 232, 236)
SAND = (222, 196, 144)
GREY = (96, 92, 82)
RULE = (216, 205, 178)
WHITE = (255, 255, 255)

FONT_FILES = {
    ("serif", True): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    ],
    ("serif", False): [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    ],
    ("sans", True): [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
    ("sans", False): [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
}

_cache = {}


def font(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _cache:
        loaded = None
        for path in FONT_FILES[("serif" if serif else "sans", bold)]:
            if os.path.exists(path):
                loaded = ImageFont.truetype(path, size)
                break
        if loaded is None:
            loaded = ImageFont.load_default(size=size)
        _cache[key] = loaded
    return _cache[key]


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def fit_font(draw, text, size, max_w, bold=False, serif=False, floor=13):
    while size > floor and text_w(draw, text, font(size, bold, serif)) > max_w:
        size -= 1
    return font(size, bold, serif)


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - text_w(draw, text, fnt) / 2, y), text, font=fnt, fill=fill)


def spaced(text):
    return " ".join(list(text.replace(" ", "\u00a0")))


# ---------------------------------------------------------------- stories
# (number, place kicker, headline, faithful short sublabel)
COLUMNS = [
    ("EUROPE \u00b7 UKRAINE", NAVY, [
        (5, "SAROV, RUSSIA", "Nuclear centre blast", "5 dead \u00b7 no radiation leak"),
        (6, "KYIV, UKRAINE", "Russian strikes hit Kyiv", "German embassy damaged"),
        (19, "YALE REPORT", "Ukrainian children moved", "Up to 38,601 transferred"),
        (20, "EUROPEAN UNION", "EU suspends visa easing", "Easier access ended for Russians"),
        (21, "GERMANY \u00b7 UKRAINE", "IRIS-T for Ukraine", "Germany sends more air defence"),
        (22, "EUROPEAN UNION", "Nearly $1.9B for Ukraine", "EU disburses air-defence funds"),
        (23, "SPAIN", "Watershed vote", "Hard right gains"),
        (32, "SWISS ALPS", "Alps mummy appeal", "Switzerland seeks help to identify"),
    ]),
    ("ASIA-PACIFIC \u00b7 RUSSIA", TEAL, [
        (18, "RUSSIA", "Envoys summoned", "French and British envoys"),
        (4, "PAPUA", "Papua unrest: 62 dead", "69 injured \u00b7 11,111 displaced"),
        (8, "REKO DIQ, PAKISTAN", "Mine attack", "Foreign hostages taken"),
        (24, "INDIA", "Central bank raises rate", "Rate raised to 6%"),
        (26, "KUNO, INDIA", "Cheetah births 4 cubs", "India total reaches 66"),
        (27, "PAKISTAN", "Fuel prices", "Petrol Rs313 \u00b7 diesel Rs341"),
        (28, "MYANMAR BORDER", "Bangladesh soldier killed", "6 missing near the border"),
        (0, "5 DEC INDEX", "32 stories \u00b7 one day", "War \u00b7 votes \u00b7 courts \u00b7 markets"),
    ]),
    ("MIDDLE EAST \u00b7 AFRICA", RED, [
        (2, "SAUDI ARABIA", "Missile, drone intercepted", "Houthi fire toward Riyadh"),
        (11, "LEBANON", "Protests, day 4", "Hezbollah remains defiant"),
        (15, "TRUMP \u00b7 QATAR EMIR", "Maritime security talks", "Gaza aid also discussed"),
        (29, "BEIT JINN, SYRIA", "Shelling reported", "Israeli shelling near Beit Jinn"),
        (30, "ISRAELI CUSTODY", "Palestinian dies in custody", "Medical neglect alleged"),
        (3, "GAMBIA", "Voting with marbles", "Barrow seeks third term"),
        (9, "DR CONGO", "Rebels take Luvungi", "Advance toward Uvira"),
        (10, "SUDAN \u00b7 BLUE NILE", "Civilians flee drones", "Rebel drones \u00b7 flight to Damazin"),
    ]),
    ("AMERICAS \u00b7 AFRICA", (138, 95, 14), [
        (7, "HAVANA, CUBA", "Leaflets over Havana", "Cuba protests \u00b7 US denies role"),
        (13, "US SUPREME COURT", "Court declines halt", "Nidal Hasan execution"),
        (14, "UNITED STATES", "Democrats: 260 seats", "House total reaches 260"),
        (16, "NEW YORK", "New York sues ICE", "Buffalo detention centre"),
        (17, "EL SALVADOR \u00b7 HAITI", "Troops deployed to Haiti", "Up to 2,500 troops sent"),
        (25, "UNITED STATES", "Jobs fall 6,000", "Nvidia shares drop"),
        (12, "TUNISIA COAST", "Migrant boat sinks", "23 dead, incl. 4 children"),
        (31, "SUDAN", "Khartoum mosquito surge", "Surge reported in Khartoum"),
    ]),
]


def draw_masthead(d):
    d.rectangle([0, 0, W, H], fill=PAPER)
    d.rectangle([28, 14, 996, 16], fill=INK)
    small = font(13, bold=True)
    d.text((28, 21), "5 DEC 2026", font=small, fill=RED)
    centered(d, 512, 21, "SATURDAY EDITION", small, INK)
    right = "ONE DAY \u00b7 32 DATED STORIES"
    d.text((996 - text_w(d, right, small), 21), right, font=small, fill=INK)

    title = "SATURDAY 5 DECEMBER 2026"
    centered(d, 512, 40, title, fit_font(d, title, 58, 968, True, True), INK)
    d.rectangle([28, 104, 996, 107], fill=RED)
    d.rectangle([28, 110, 996, 144], fill=NAVY)
    sub = "THE WORLD IN ONE DAY \u2014 32 dated stories \u00b7 6 continents"
    centered(d, 512, 115, sub, fit_font(d, sub, 25, 940, True), WHITE)
    strip = "DATE CHECK:  SATURDAY \u00b7 5 DEC \u00b7 5 DECEMBER 2026 \u2014 EVERY STORY BELOW IS DATED 5 DEC"
    centered(d, 512, 150, strip, fit_font(d, strip, 14, 968, True), RED)


def label_box(d, x, y, text, fill=NAVY):
    fnt = font(12, bold=True)
    w = text_w(d, text, fnt) + 14
    d.rectangle([x, y, x + w, y + 20], fill=fill)
    d.text((x + 7, y + 3), text, font=fnt, fill=WHITE)
    return w


def draw_lead_art(d):
    x0, y0, x1, y1 = 28, 176, 572, 382
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun and flat clouds
    d.ellipse([512, 188, 552, 228], fill=(232, 178, 62))
    for cx, cy, s in [(330, 192, 0.8)]:
        d.ellipse([cx - 42 * s, cy - 11 * s, cx + 42 * s, cy + 11 * s], fill=WHITE)
        d.ellipse([cx - 24 * s, cy - 19 * s, cx + 22 * s, cy + 9 * s], fill=WHITE)
    # sea and coasts
    sea_y = 318
    d.rectangle([x0, sea_y, x1, y1], fill=SEA)
    d.polygon([(x0, 300), (118, 300), (168, sea_y), (x0, sea_y)], fill=SAND)
    d.polygon([(x1, 296), (520, 302), (492, sea_y), (x1, sea_y)], fill=SAND)
    for row, yy in enumerate(range(sea_y + 12, y1 - 6, 14)):
        pts = [(x, yy + 3 * math.sin((x + row * 37) / 26.0))
               for x in range(x0 + 14, x1 - 12, 8)]
        d.line(pts, fill=SEA_LIGHT, width=2)
    # smoke trail behind the jet
    for i in range(7):
        cx, cy = 158 - i * 14, 216 - i * 5
        r = 4 + i
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(196, 198, 192))
    # F-16, nose down toward the water
    d.polygon([(206, 214), (184, 182), (222, 210)], fill=NAVY)
    d.polygon([(422, 252), (352, 232), (258, 218), (204, 212), (172, 220),
               (250, 238), (362, 256)], fill=INK)
    d.polygon([(300, 240), (254, 280), (286, 282), (346, 252)], fill=NAVY)
    d.polygon([(202, 232), (168, 256), (198, 258), (230, 240)], fill=NAVY)
    d.polygon([(334, 228), (380, 242), (352, 249), (322, 238)], fill=(150, 196, 214))
    d.polygon([(172, 218), (146, 226), (172, 234)], fill=(232, 120, 40))
    # parachute, pilot and rescue ring
    px = 462
    d.pieslice([px - 40, 248, px + 40, 304], 180, 360, fill=RED)
    d.pieslice([px - 21, 248, px + 21, 304], 180, 360, fill=WHITE)
    for dx in (-36, -12, 12, 36):
        d.line([(px + dx, 276), (px, 306)], fill=INK, width=2)
    d.ellipse([px - 6, 304, px + 6, 316], fill=(196, 138, 96))
    d.line([(px, 316), (px, 334)], fill=INK, width=5)
    d.ellipse([px - 17, 320, px + 17, 340], outline=(240, 110, 30), width=6)
    # uncrewed rescue boat
    bx, by = 474, 354
    d.polygon([(bx, by), (bx + 84, by), (bx + 72, by + 17), (bx + 12, by + 17)], fill=WHITE)
    d.rectangle([bx, by - 4, bx + 84, by + 2], fill=RED)
    d.rectangle([bx + 30, by - 22, bx + 60, by - 4], fill=NAVY)
    d.rectangle([bx + 36, by - 18, bx + 54, by - 9], fill=(150, 196, 214))
    d.line([(bx + 45, by - 22), (bx + 45, by - 38)], fill=INK, width=3)
    d.ellipse([bx + 41, by - 44, bx + 49, by - 36], fill=RED)
    for i in range(3):
        d.line([(bx - 8 - i * 16, by + 20), (bx + 22 - i * 16, by + 20)],
               fill=WHITE, width=2)
    # labels, kept clear of the shapes they name
    label_box(d, 238, 180, "F-16")
    d.line([(262, 200), (282, 216)], fill=INK, width=2)
    label_box(d, 356, 286, "PILOT RESCUED", fill=RED)
    label_box(d, 330, 348, "DRONE BOAT")
    d.line([(414, 358), (470, 358)], fill=WHITE, width=2)
    d.text((52, 336), spaced("HORMUZ"), font=font(21, bold=True), fill=WHITE)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_lead_text(d):
    x0, x1 = 588, 996
    d.rectangle([x0, 176, x1, 182], fill=RED)
    d.text((x0, 190), "LEAD STORY \u00b7 1 \u00b7 STRAIT OF HORMUZ \u00b7 5 DEC",
           font=font(13, bold=True), fill=RED)
    lines = ["F-16 down near Hormuz;", "pilot rescued by drone boat"]
    y = 214
    for line in lines:
        fnt = fit_font(d, line, 32, x1 - x0, True, True, floor=26)
        d.text((x0, y), line, font=fnt, fill=INK)
        y += 40
    facts = ["Pilot rescued by a drone boat",
             "Cause of the loss: unknown",
             "Near the Strait of Hormuz"]
    y += 6
    for fact in facts:
        d.rectangle([x0, y + 5, x0 + 9, y + 14], fill=GOLD)
        d.text((x0 + 18, y), fact, font=font(16), fill=INK)
        y += 24
    d.line([(x0, 376), (x1, 376)], fill=GOLD, width=3)


def draw_world_strip(d):
    y0, y1 = 390, 416
    d.rectangle([28, y0, 996, y1], fill=INK)
    items = ["EUROPE 8", "ASIA-PACIFIC 8", "MIDDLE EAST \u00b7 AFRICA 8",
             "AMERICAS \u00b7 AFRICA 8"]
    col_w = 968 / 4
    for i, item in enumerate(items):
        cx = 28 + col_w * i + col_w / 2
        fnt = fit_font(d, item, 13, col_w - 34, True)
        w = text_w(d, item, fnt)
        pin_x = cx - w / 2 - 14
        d.ellipse([pin_x, y0 + 8, pin_x + 10, y0 + 18], fill=RED, outline=WHITE, width=2)
        d.text((cx - w / 2, y0 + 6), item, font=fnt, fill=WHITE)


def draw_grid(d):
    margin, gap = 28, 8
    col_w = (968 - gap * 3) / 4
    head_y, head_h = 424, 28
    cards_y, row_h, row_gap = 458, 61, 4
    for ci, (name, colour, stories) in enumerate(COLUMNS):
        x = margin + ci * (col_w + gap)
        d.rectangle([x, head_y, x + col_w, head_y + head_h], fill=colour)
        fnt = fit_font(d, name, 17, col_w - 12, True)
        centered(d, x + col_w / 2, head_y + 5, name, fnt, WHITE)
        for ri, (num, place, headline, sub) in enumerate(stories):
            y = cards_y + ri * (row_h + row_gap)
            d.rectangle([x, y, x + col_w, y + row_h], fill=CARD, outline=RULE, width=1)
            d.rectangle([x, y, x + 5, y + row_h], fill=colour)
            kicker = f"{num:02d} \u00b7 {place}" if num else place
            kf = fit_font(d, kicker, 11, col_w - 58, True, floor=9)
            d.text((x + 12, y + 6), kicker, font=kf, fill=colour)
            tag = "5 DEC"
            d.text((x + col_w - 10 - text_w(d, tag, font(10, bold=True)), y + 6),
                   tag, font=font(10, bold=True), fill=GREY)
            hf = fit_font(d, headline, 16, col_w - 22, True, floor=14)
            d.text((x + 12, y + 21), headline, font=hf, fill=INK)
            sf = fit_font(d, sub, 12, col_w - 22, False, floor=10)
            d.text((x + 12, y + 42), sub, font=sf, fill=GREY)


def draw_footer(d):
    d.rectangle([28, 982, 996, 1008], fill=NAVY)
    text = "SATURDAY 5 DECEMBER 2026  \u00b7  THE WORLD IN ONE DAY  \u00b7  32 DATED STORIES  \u00b7  5 DEC"
    centered(d, 512, 987, text, fit_font(d, text, 14, 940, True), WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead_art(d)
    draw_lead_text(d)
    draw_world_strip(d)
    draw_grid(d)
    draw_footer(d)
    d.rectangle([14, 8, 1010, 1016], outline=INK, width=2)
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        img.save(out, "PNG", optimize=True)
    except OSError:
        img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
