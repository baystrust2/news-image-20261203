#!/usr/bin/env python3
"""Render the news-image-20261203 poster: a newspaper front page summing
up Thursday 3 December 2026. Pure PIL drawing, no network, no photos.

Every story below was checked against reporting dated 3 December 2026:
each one happened, or was first reported, on 3 December 2026 in some
time zone. Nothing from 2 December or earlier is carried as the day's
news. 38 stories + a world map + a UTC timeline.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (16, 16, 16)
RED = (176, 32, 32)
BLUE = (24, 64, 122)
GOLD = (186, 138, 20)
GREEN = (34, 110, 60)
PURPLE = (96, 52, 130)
ORANGE = (196, 88, 16)
PINK = (168, 52, 96)
GREY = (94, 90, 82)
OCEAN = (196, 216, 232)
LAND = (232, 222, 196)

FDIR = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


def serif_b(s):
    return F("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return F("DejaVuSerif.ttf", s)


def sans_b(s):
    return F("DejaVuSans-Bold.ttf", s)


def sans(s):
    return F("DejaVuSans.ttf", s)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, width, text, fnt, fill=INK, leading=None, max_lines=None):
    """Draw wrapped text; return y below the last line drawn."""
    leading = leading or int(fnt.size * 1.28)
    lines = wrap(d, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(d, x0, y, x1, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---- story data: (region, headline) ------------------------------------
# All 38 verified against 3 December 2026 reporting.

GRID = [
    ("GAZA", "Winter storms flood 20,000 tents; US general says 500 troops could deploy within 60 days", RED),
    ("ISRAEL", "Eisenkot back on track to unseat Netanyahu as allied MPs break ranks on Arab-party coalition", BLUE),
    ("SAUDI ARABIA", "Houthi missile debris hits Riyadh office tower, 4 hurt; navy chief among 4 Syrians killed in strike on Saudi base", RED),
    ("VENEZUELA", "Opposition's Edmundo Gonzalez returns from exile after two years", BLUE),
    ("HAITI", "Forces snatch critical territory back from gangs as crowds celebrate", RED),
    ("DENMARK \u00b7 FRANCE", "Frederiksen and Macron sign nuclear-deterrence declaration as Europe re-arms", BLUE),
    ("GERMANY", "Berlin summons Russia's ambassador over damage to its Kyiv embassy in Wednesday's raid", BLUE),
    ("UKRAINE", "Kyiv says it struck the Taneco oil refinery in Tatarstan, 1,000 km from the front", RED),
    ("BLACK SEA", "Russia says it struck two cargo ships carrying weapons for Ukraine off Odesa", RED),
    ("NOBEL PRIZE", "Head of Nobel Peace Prize committee removed by Norway's Labour party in rare move", BLUE),
    ("CLIMATE", "El Nino now the strongest since records began in the 1950s, WMO confirms; to last into March", GREEN),
    ("CLIMATE", "November ran about 2.05\u00b0C above pre-industrial levels, early Copernicus data show", GREEN),
    ("INDIA", "Upper house passes bills to expand the legislature and redraw the electoral map, 177\u201365", BLUE),
    ("FOOD", "Global farm output rose 62% since 2000, yet 645 million still went hungry, FAO says", GREEN),
    ("BANGLADESH", "Hasina says her return could be delayed as Dhaka insists on extradition", BLUE),
    ("CHINA", "Kim Jong Un wraps up rare two-day state visit to Beijing", BLUE),
    ("VATICAN", "Vatican finds 'exploding' caseload of clergy abused by superiors in religious orders", PINK),
    ("EUROPE", "Ministers agree tougher visa curbs for Russians; Commission challenges Meta over scam ads", BLUE),
    ("EUROPE", "London and Paris reject alleged Macron\u2013Burnham call on Kaliningrad as fake", BLUE),
    ("FRANCE", "Le Pen says she would reverse recognition of Palestinian statehood if elected in 2027", BLUE),
    ("UNITED STATES", "Supreme Court signals it may strike down state bans on AR-15-style rifles", BLUE),
    ("UNITED STATES", "Trump lights the National Christmas Tree in Washington", BLUE),
    ("UNITED STATES", "Army readies firing-squad execution of Fort Hood gunman Nidal Hasan for Saturday", BLUE),
    ("UNITED STATES", "Nvidia chief Huang testifies to Senate on China chips after board reinstated him", PURPLE),
    ("TECH", "Eight tech giants back switch to post-quantum encryption; quantum stocks surge, Bitcoin \u221210%", PURPLE),
    ("MARKETS", "Salesforce sinks 10% on weak outlook; Snowflake jumps 8.5%; gold tops $3,700 an ounce", GOLD),
    ("MARKETS", "Dow snaps seven-day winning run; US layoff plans hit 75,321 in November, most since 2022", GOLD),
    ("BRITAIN", "Hospitals, schools and power firms to be banned from paying hacker ransoms", BLUE),
    ("CANADA", "Export-permit system taken offline after AI-driven cyberattack", PURPLE),
    ("UNITED STATES", "Ford recalls about 704,000 vehicles over carbon-monoxide hazard", GOLD),
    ("UNITED STATES", "John Wayne Airport loses its namesake after Orange County board vote", BLUE),
    ("SPORT", "Doncic's 45-point triple-double lifts Lakers past Pelicans 129\u2013123; 76ers top Nuggets", ORANGE),
    ("CULTURE", "Spotify Wrapped: Bad Bunny is the most-streamed artist a record fifth time", ORANGE),
    ("BRITAIN", "Prince Harry and Meghan denied extra police protection in the UK", PINK),
    ("UNITED STATES", "The Children's Place to close all stores after filing for bankruptcy", GOLD),
]

TIMELINE = [
    ("00:30", "Tanker hits mine east of Hormuz"),
    ("06:00", "Russian strike hits Kyiv mall"),
    ("09:00", "Nepal declares 3,915 flood missing dead"),
    ("12:00", "Denmark\u2013France sign nuclear pact"),
    ("15:00", "Huang testifies to US Senate"),
    ("22:30", "Trump lights Christmas tree"),
]

# (lon, lat, label, label dx, label dy) for the map dots
DOTS = [
    (57, 26, "HORMUZ", -8, 12), (30, 50, "KYIV", 4, -20),
    (34, 31, "GAZA", 10, 6), (84, 28, "NEPAL", 10, -4),
    (-67, 10, "CARACAS", 10, -4), (116, 40, "BEIJING", 10, -4),
    (2, 49, "PARIS", -34, -8), (-77, 39, "WASHINGTON", 10, -4),
]

# Rough continent outlines in (lon, lat)
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-65, 60), (-55, 52), (-60, 47), (-70, 42),
     (-75, 35), (-80, 26), (-85, 30), (-90, 21), (-97, 26), (-105, 20),
     (-110, 23), (-117, 33), (-125, 40), (-125, 49), (-135, 58),
     (-150, 60), (-165, 60)],
    # South America
    [(-78, 7), (-72, 11), (-62, 9), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41),
     (-70, -50), (-74, -54), (-73, -44), (-72, -30), (-70, -18),
     (-77, -12), (-80, -4), (-81, 1)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53), (8, 57),
     (10, 59), (5, 60), (10, 62), (18, 69), (25, 71), (31, 70),
     (30, 65), (28, 60), (24, 58), (21, 55), (19, 54), (14, 54),
     (12, 45), (18, 40), (23, 36), (26, 38), (30, 41), (28, 45),
     (23, 44), (19, 42), (15, 44), (8, 44), (3, 42), (0, 38), (-6, 36)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (38, 22),
     (43, 12), (51, 11), (51, 2), (46, -2), (40, -10), (36, -18),
     (33, -26), (27, -33), (19, -35), (16, -29), (12, -18), (9, -1),
     (9, 4), (-8, 5), (-13, 8), (-17, 15), (-17, 21), (-15, 27), (-10, 31)],
    # Asia
    [(32, 36), (36, 36), (42, 41), (48, 39), (50, 37), (54, 39),
     (58, 39), (62, 42), (66, 44), (70, 46), (80, 50), (90, 55),
     (100, 60), (110, 65), (120, 70), (130, 72), (140, 72), (150, 70),
     (160, 69), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (150, 59), (142, 54), (140, 46), (135, 43), (130, 38), (127, 35),
     (122, 31), (120, 25), (116, 23), (110, 20), (108, 12), (105, 9),
     (100, 7), (97, 10), (94, 16), (91, 22), (89, 22), (86, 20),
     (80, 15), (77, 8), (74, 20), (72, 23), (66, 25), (61, 25),
     (57, 26), (54, 27), (50, 29), (48, 30), (44, 29), (40, 31),
     (36, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33),
     (129, -32), (133, -32), (136, -35), (140, -38), (146, -39),
     (150, -37), (153, -32), (153, -27), (150, -23), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17),
     (117, -20)],
]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=OCEAN, outline=INK, width=2)
    d.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED", font=sans_b(13), fill=BLUE)

    def px(lon, lat):
        return (x0 + 6 + (lon + 170) / 360.0 * (w - 12),
                y0 + 22 + (75 - lat) / 130.0 * (h - 28))

    for cont in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in cont], fill=LAND,
                  outline=(150, 140, 115))
    for i, (lon, lat, label, dx, dy) in enumerate(DOTS, 1):
        cx, cy = px(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=2)
        d.text((cx, cy - 1), str(i), font=sans_b(10), fill=(255, 255, 255), anchor="mm")
        d.text((cx + dx, cy + dy), label, font=sans_b(9), fill=INK)


def draw_tanker(d, x, y, s):
    # tanker hull, bridge, mine blast on the water
    d.polygon([(x + 2, y + s * 0.55), (x + s - 2, y + s * 0.55),
               (x + s * 0.86, y + s * 0.82), (x + s * 0.14, y + s * 0.82)],
              fill=(52, 52, 52), outline=INK, width=2)
    d.rectangle([x + s * 0.60, y + s * 0.28, x + s * 0.78, y + s * 0.55],
                fill=(255, 255, 255), outline=INK, width=2)
    d.line([(x, y + s * 0.90), (x + s, y + s * 0.90)], fill=BLUE, width=3)
    d.line([(x + s * 0.10, y + s * 0.97), (x + s * 0.90, y + s * 0.97)],
           fill=BLUE, width=3)
    cx, cy = x + s * 0.22, y + s * 0.30
    pts = []
    import math
    for i in range(12):
        r = s * 0.16 if i % 2 == 0 else s * 0.07
        a = math.pi * i / 6 - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 120, 30), outline=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- masthead ------------------------------------------------------
    d.text((W // 2, 22), "THE WORLD TODAY", font=serif_b(54), fill=INK, anchor="ma")
    rule(d, 28, 92, W - 28, width=4)
    d.text((W // 2, 100), "THURSDAY  3  DECEMBER  2026",
           font=sans_b(23), fill=RED, anchor="ma")
    d.text((W // 2, 128), "One day's world news, in one page  \u2014  38 stories, a map and a timeline",
           font=serif(16), fill=GREY, anchor="ma")
    rule(d, 28, 152, W - 28, width=2)

    # ---- lead band -----------------------------------------------------
    ly, lh = 162, 168
    d.rectangle([28, ly, 668, ly + lh], outline=INK, width=2)
    draw_tanker(d, 668 - 128, ly + 34, 110)
    d.text((44, ly + 10), "MIDDLE EAST  \u2022  STRAIT OF HORMUZ  \u2014  LEAD STORY",
           font=sans_b(14), fill=RED)
    y = text_block(d, 44, ly + 30, 500,
                   "TANKER HIT BY MINE IN THE STRAIT OF HORMUZ",
                   serif_b(30), leading=35)
    text_block(d, 44, y + 6, 500,
               "Iran's Revolutionary Guard navy says an oil tanker exploded "
               "and caught fire after striking a sea mine while leaving the "
               "strait by its southern route, under US air cover.",
               sans(14), leading=18)
    # right column: Kyiv + Nepal stacked
    d.rectangle([680, ly, 996, ly + 82], outline=INK, width=2)
    d.text((694, ly + 8), "UKRAINE  \u2022  KYIV", font=sans_b(13), fill=RED)
    text_block(d, 694, ly + 28, 288,
               "Russian strike hits Kyiv mall; at least 4 killed in Obolon",
               sans_b(16), leading=19, max_lines=2)
    d.text((694, ly + 64), "Klitschko: the roof was hit this morning.",
           font=sans(12), fill=GREY)
    d.rectangle([680, ly + 94, 996, ly + lh], outline=INK, width=2)
    d.text((694, ly + 102), "ASIA  \u2022  NEPAL", font=sans_b(13), fill=RED)
    text_block(d, 694, ly + 122, 288,
               "3,915 missing in August floods declared dead; toll 5,366",
               sans_b(16), leading=19, max_lines=2)

    # ---- map + timeline band -------------------------------------------
    my, mh = 340, 128
    draw_map(d, 28, my, 640, mh)
    d.rectangle([680, my, 996, my + mh], outline=INK, width=2)
    d.text((694, my + 6), "THE DAY IN UTC  \u2014  times approximate",
           font=sans_b(13), fill=BLUE)
    ty = my + 26
    for t, ev in TIMELINE:
        d.text((694, ty), t, font=sans_b(12), fill=RED)
        d.text((748, ty), ev, font=sans(12), fill=INK)
        ty += 17

    # ---- story grid: 3 columns -----------------------------------------
    gy = 478
    col_w = (968 - 24) // 3
    cols = [GRID[0:12], GRID[12:24], GRID[24:]]
    item_h = 42
    for ci, col in enumerate(cols):
        cx = 28 + ci * (col_w + 12)
        for ii, (region, head, color) in enumerate(col):
            y = gy + ii * item_h
            d.text((cx, y), region, font=sans_b(11), fill=color)
            y += 14
            y = text_block(d, cx, y, col_w, head, sans_b(12), leading=14,
                           max_lines=2)
            rule(d, cx, y + 2, cx + col_w, width=1, fill=(190, 184, 170))
        # separator between columns
        if ci < 2:
            d.line([(cx + col_w + 6, gy), (cx + col_w + 6, 988)],
                   fill=(190, 184, 170), width=1)

    # ---- footer ---------------------------------------------------------
    rule(d, 28, 992, W - 28, width=2)
    d.text((W // 2, 998),
           "All 38 stories happened, or were first reported, on Thursday 3 December 2026.",
           font=serif(13), fill=GREY, anchor="ma")

    out = "/home/hatch/workspace/makefun/work/news-image-20261203/entry.png"
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
