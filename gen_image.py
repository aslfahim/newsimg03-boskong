#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (@boskong).

Design: WORLD ATLAS SPREAD — a vintage atlas double-page. A large drawn
world map is the centrepiece, with numbered teal story pins; below it a
three-column gazetteer lists all 39 stories, grouped by region. Aged-paper
background, sepia ink, one teal accent. Deterministic: fixed seed, no
timestamps, no network. Run: python3 gen_image.py  ->  entry.png (1024x1024)
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---- palette: aged paper, sepia ink, one teal accent ----
PAPER = (239, 230, 207)
PANEL = (240, 231, 203)
INK = (58, 44, 28)
INK_SOFT = (96, 76, 52)
TEAL = (15, 118, 110)
TEAL_DARK = (11, 84, 78)
LAND = (222, 205, 158)
LAND_EDGE = (138, 109, 59)
GRID = (198, 180, 138)
GOLD = (176, 132, 52)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---- simplified continent outlines (lon, lat) ----
N_AMERICA = [(-168, 66), (-158, 71), (-140, 70), (-128, 71), (-115, 73),
             (-100, 74), (-92, 80), (-85, 74), (-78, 69), (-70, 62),
             (-64, 60), (-55, 52), (-60, 46), (-66, 44), (-70, 42),
             (-76, 36), (-80, 32), (-81, 26), (-84, 30), (-90, 21),
             (-87, 15), (-92, 14), (-97, 16), (-102, 18), (-106, 22),
             (-110, 24), (-114, 29), (-120, 34), (-124, 42), (-126, 50),
             (-132, 56), (-145, 60), (-155, 58), (-162, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-32, 68), (-22, 70),
             (-25, 76), (-40, 78), (-55, 76), (-60, 72), (-58, 64)]
S_AMERICA = [(-79, 9), (-72, 12), (-64, 11), (-57, 6), (-51, 4), (-50, 0),
             (-44, -3), (-38, -5), (-35, -9), (-38, -15), (-41, -22),
             (-48, -27), (-54, -34), (-58, -38), (-65, -41), (-66, -47),
             (-69, -52), (-71, -54), (-73, -50), (-73, -40), (-71, -30),
             (-70, -20), (-76, -14), (-81, -6), (-80, 0), (-79, 9)]
AFRICA = [(-17, 15), (-16, 21), (-10, 31), (-6, 35), (0, 36), (9, 37),
          (11, 34), (19, 32), (25, 32), (32, 31), (34, 28), (37, 22),
          (39, 18), (43, 12), (48, 11), (51, 12), (46, 5), (42, -2),
          (40, -10), (37, -18), (35, -24), (33, -28), (28, -33), (20, -35),
          (17, -32), (14, -27), (12, -18), (13, -12), (12, -6), (9, 4),
          (4, 6), (-8, 5), (-13, 8), (-16, 12), (-17, 15)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-2, 48), (1, 51), (4, 53),
           (7, 54), (8, 57), (10, 59), (12, 56), (18, 56), (21, 55),
           (24, 58), (26, 60), (30, 62), (35, 66), (45, 68), (55, 69),
           (65, 69), (75, 72), (85, 74), (95, 76), (105, 77), (115, 73),
           (125, 72), (135, 72), (145, 72), (155, 70), (162, 68),
           (170, 66), (178, 65), (178, 62), (170, 60), (162, 58),
           (158, 52), (150, 59), (145, 59), (142, 54), (140, 48),
           (138, 44), (135, 42), (132, 38), (129, 35), (127, 34),
           (126, 38), (122, 39), (120, 34), (121, 28), (118, 25),
           (112, 22), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10),
           (97, 16), (94, 17), (92, 21), (89, 22), (86, 20), (82, 17),
           (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25),
           (62, 25), (58, 26), (56, 27), (54, 26), (52, 25), (50, 29),
           (48, 30), (44, 29), (39, 21), (35, 28), (36, 36), (30, 36),
           (27, 37), (26, 40), (23, 40), (19, 42), (14, 45), (12, 44),
           (8, 44), (3, 42), (0, 40), (-2, 37), (-6, 36), (-9, 37)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
      (-1, 51), (-3, 50), (-5, 50)]
AUSTRALIA = [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -11), (141, -13), (136, -12), (135, -15),
             (132, -11), (130, -13), (126, -14), (122, -17), (118, -20),
             (113, -22)]
NEW_ZEALAND = [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
               (174, -41), (172, -43), (168, -46), (167, -45)]
JAPAN = [(130, 31), (131, 33), (134, 34), (136, 35), (139, 36), (140, 38),
         (141, 40), (141, 42), (143, 43), (145, 44), (143, 42), (141, 39),
         (139, 37), (137, 35), (134, 33), (131, 31)]
INDONESIA = [(95, 5), (97, 4), (100, 0), (102, -3), (105, -6), (108, -7),
             (111, -7), (114, -8), (117, -9), (120, -10), (123, -10),
             (126, -9), (129, -8), (131, -4), (134, -3), (137, -2),
             (140, -4), (141, -8), (138, -8), (134, -7), (130, -5),
             (127, -3), (124, 0), (121, 1), (118, 0), (115, -1),
             (112, -3), (109, -6), (106, -6), (103, -2), (100, 0),
             (97, 3), (95, 5)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24),
              (44, -25), (43, -21), (44, -16)]
CONTINENTS = [N_AMERICA, GREENLAND, S_AMERICA, AFRICA, EURASIA, UK,
              AUSTRALIA, NEW_ZEALAND, JAPAN, INDONESIA, MADAGASCAR]

# ---- map projection: equirectangular over the map panel ----
MAP_X0, MAP_X1 = 30, 994
MAP_Y0, MAP_Y1 = 138, 536
LON0, LON1 = -170, 190
LAT0, LAT1 = 78, -58


def project(lon, lat):
    x = MAP_X0 + (lon - LON0) / (LON1 - LON0) * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (LAT0 - lat) / (LAT0 - LAT1) * (MAP_Y1 - MAP_Y0)
    return x, y


# ---- stories: (number, lon, lat, dx, dy, region-column, headline) ----
# dx/dy nudge pins apart where stories cluster (Washington, the Levant,
# London/Paris/Berlin). Headlines are kept short so each fits two lines in
# the gazetteer. All 39 stories are dated Thursday 3 December 2026.
STORIES = [
    (1, -96, 41, 0, 0, 0, "Warren Buffett dies at 96 \u2014 Berkshire announces the Oracle of Omaha's death"),
    (2, 116, 40, 0, 0, 0, "Kim Jong Un arrives in Beijing \u2014 first state visit to China in 15 years"),
    (3, -4, 40, 0, 0, 0, "Spain swings right \u2014 PP and Vox lead polls; S\u00e1nchez quits as PSOE leader"),
    (4, 56, 26, 0, 0, 0, "Fourth tanker mined in the Strait of Hormuz; Brent crude tops $96 a barrel"),
    (5, -77, 39, 0, 0, 0, "Nvidia's Huang returns to Capitol Hill; top lawyer grilled on AI chips in China"),
    (6, 13, 52, -8, -8, 0, "Germany plans a \u20ac6.7bn space-defence package for its armed forces"),
    (7, 25, 55, 8, -10, 0, "Lithuania sends extra troops to its border with Russia's Kaliningrad exclave"),
    (8, 21, 52, 8, 10, 0, "Poland ready to aid the Baltics without waiting for NATO Article 5"),
    (9, 2, 49, -10, 8, 0, "France's PM Lecornu moves to pass the 2027 budget without a vote"),
    (10, 0, 51, 10, -8, 0, "UK sanctions 16 Russian entities, incl. Bureau 1440, a \u2018Starlink equivalent\u2019 builder"),
    (11, 33, 35, -30, -6, 0, "EU approves Greek Cyprus joining the Schengen area"),
    (12, -77, 39, 20, -14, 0, "Rubio warns the Russia\u2013Ukraine war could spill over with \u2018unimaginable\u2019 dangers"),
    (13, -1, 52, -14, -10, 0, "Michael Caine dies at 93 \u2014 acclaimed British actor, two-time Oscar winner"),
    (14, 35, 32, -26, 8, 1, "Israel demolishes six settler outposts in the West Bank in a rare crackdown"),
    (15, 35, 34, -14, -16, 1, "UN report says Israel committed war crimes in Lebanon"),
    (16, 34, 31, -14, 26, 1, "Two MSF staff killed in an Israeli strike on a Gaza clinic"),
    (17, 36, 33, 18, -12, 1, "Trump clears Syria to receive US military assistance"),
    (18, 32, 15, 0, 8, 1, "UAE pulls out of the Sudan peace mediation group as the war drags on"),
    (19, 104, 38, 0, 0, 1, "Pentagon confirms China tested an anti-satellite weapon in orbit"),
    (20, 96, 21, 0, 0, 1, "Myanmar bus crash kills at least 24, including students and staff"),
    (21, 107, -6, 0, 0, 1, "Indonesia's Prabowo accuses an ex-police chief of an assassination plot"),
    (22, 16, 48, 12, 10, 1, "OPEC+ ends its meeting with no 2027 targets; Iraq weighs freezing membership"),
    (23, 77, 28, 0, 0, 1, "India passes delimitation and women's reservation bills \u2014 33% quota"),
    (24, 72, 19, -10, 10, 1, "Tata Sons approves a \u20b911,500-crore infusion for Air India"),
    (25, 35, 31, 20, 14, 1, "Jerusalem bread wins UNESCO recognition as heritage of Palestine"),
    (26, 8, 50, 10, 12, 1, "Gaia telescope releases 4th dataset: 1.5 trillion observations of 2.8bn stars"),
    (27, -70, 15, 0, 0, 2, "US strikes a suspected drug boat in the Caribbean Sea, killing six"),
    (28, -99, 19, 0, 0, 2, "Magnitude 6.8 quake rattles southern Mexico; Pemex shuts a refinery"),
    (29, -168, 52, 0, 0, 2, "Tsunami warning after a magnitude 7.5 quake near Alaska's Aleutians"),
    (30, -118, 34, 0, 0, 2, "Los Angeles warns of life-threatening flash floods as a storm approaches"),
    (31, -77, 39, -20, 14, 2, "US House votes 419\u20134 to force disclosure of more Epstein documents"),
    (32, -77, 39, 20, 16, 2, "Schumer survives a leadership challenge, re-elected Senate majority leader"),
    (33, -75, 45, -10, -12, 2, "Canada: government networks hit by suspected AI-enabled cyberattacks"),
    (34, -67, 10, 0, 0, 2, "Venezuela's Machado unveils her government programme; elections in 2027"),
    (35, -58, -35, 0, 0, 2, "Argentina says a Falklands government aircraft violated its airspace"),
    (36, -16, 18, -8, -12, 2, "Mauritania boat wreck kills at least 100 migrants bound for the Canaries"),
    (37, -17, 15, -6, 14, 2, "Senegal asks TikTok to remove migrant-boat content amid deaths at sea"),
    (38, 28, -26, 0, 0, 2, "South Africa's economy returns to growth in Q3 after shrinking in Q2"),
    (39, -74, 41, 12, -10, 2, "Markets: S&P 500 flat, Nasdaq \u22120.45%, Dow +0.63%; dollar at 19-month high"),
]

COLUMNS = [
    ("LEAD  &  EUROPE", [s for s in STORIES if s[5] == 0]),
    ("MIDDLE EAST  &  ASIA", [s for s in STORIES if s[5] == 1]),
    ("AMERICAS,  AFRICA  &  MARKETS", [s for s in STORIES if s[5] == 2]),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap by measured pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_compass(draw, cx, cy, r):
    """Eight-point compass rose in sepia + teal."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK_SOFT, width=1)
    draw.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4],
                 outline=INK_SOFT, width=1)
    for k in range(8):
        ang = math.radians(k * 45 - 90)
        long_r = r - 2 if k % 2 == 0 else r * 0.55
        x2, y2 = cx + long_r * math.cos(ang), cy + long_r * math.sin(ang)
        col = TEAL if k == 0 else INK_SOFT
        draw.line([cx, cy, x2, y2], fill=col, width=2 if k % 2 == 0 else 1)
        if k % 2 == 0:
            a1, a2 = math.radians(k * 45 - 90 - 12), math.radians(k * 45 - 90 + 12)
            draw.polygon([(x2, y2),
                          (cx + (r * 0.42) * math.cos(a1), cy + (r * 0.42) * math.sin(a1)),
                          (cx + (r * 0.42) * math.cos(a2), cy + (r * 0.42) * math.sin(a2))],
                         fill=col)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=TEAL)
    f = font(SANS_B, 11)
    draw.text((cx - 4, cy - r - 16), "N", font=f, fill=INK)


def main():
    rng = random.Random(20261203)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- aged-paper speckle + edge darkening (deterministic) ----
    for _ in range(2600):
        x, y = rng.randrange(W), rng.randrange(H)
        a = rng.randrange(6, 20)
        d.point((x, y), fill=(120, 95, 55, a))
    for i in range(26):
        d.rectangle([i, i, W - 1 - i, H - 1 - i],
                    outline=(120, 95, 55, max(0, 26 - i)))

    # ---- double border frame ----
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=GOLD, width=1)

    # ---- header ----
    f_title = font(SERIF_B, 46)
    f_sub = font(SANS_B, 19)
    f_meta = font(SANS, 12)
    title = "ATLAS OF A DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 24), title,
           font=f_title, fill=INK)
    d.line([90, 78, W - 90, 78], fill=GOLD, width=2)
    sub = "THE WORLD IN ONE PAGE  \u2014  THURSDAY 3 DECEMBER 2026"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 84), sub,
           font=f_sub, fill=TEAL_DARK)
    meta = "39 stories  \u00b7  6 regions  \u00b7  Plate I  \u00b7  Drawn from the day's verified reports"
    d.text(((W - d.textlength(meta, font=f_meta)) / 2, 108), meta,
           font=f_meta, fill=INK_SOFT)

    # ---- map panel ----
    d.rectangle([MAP_X0 - 8, MAP_Y0 - 8, MAP_X1 + 8, MAP_Y1 + 8],
                fill=PANEL, outline=INK_SOFT, width=1)
    # graticule
    for lon in range(-150, 181, 30):
        x, _ = project(lon, 0)
        d.line([x, MAP_Y0, x, MAP_Y1], fill=GRID, width=1)
    for lat in range(-60, 79, 30):
        _, y = project(0, lat)
        d.line([MAP_X0, y, MAP_X1, y], fill=GRID, width=1)
    # equator, slightly stronger
    _, y_eq = project(0, 0)
    d.line([MAP_X0, y_eq, MAP_X1, y_eq], fill=(170, 148, 100), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE, width=1)
    # continent margin labels
    f_lab = font(SANS_B, 11)
    for label, lon, lat in [("NORTH AMERICA", -105, 58),
                            ("SOUTH AMERICA", -62, -18),
                            ("EUROPE", 34, 66),
                            ("AFRICA", 18, 2),
                            ("ASIA", 92, 58),
                            ("AUSTRALIA", 134, -27)]:
        x, y = project(lon, lat)
        d.text((x - d.textlength(label, font=f_lab) / 2, y), label,
               font=f_lab, fill=(122, 96, 58))
    # compass rose in the open South Atlantic
    cx, cy = project(-28, -28)
    draw_compass(d, cx, cy, 30)
    # numbered pins
    f_pin = font(SANS_B, 10)
    for num, lon, lat, dx, dy, _col, _txt in STORIES:
        x, y = project(lon, lat)
        x, y = x + dx, y + dy
        r = 10
        d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1],
                  fill=(255, 252, 240), outline=INK, width=1)
        d.ellipse([x - r, y - r, x + r, y + r], fill=TEAL)
        t = str(num)
        d.text((x - d.textlength(t, font=f_pin) / 2, y - 7), t,
               font=f_pin, fill=(255, 255, 255))
    # map caption
    f_cap = font(SERIF, 13)
    cap = "Fig. 1 \u2014 The world on 3 December 2026.  Numbered pins mark the day's stories; the gazetteer below tells each one."
    d.text(((W - d.textlength(cap, font=f_cap)) / 2, MAP_Y1 + 12), cap,
           font=f_cap, fill=INK_SOFT)

    # ---- gazetteer: three columns ----
    f_head = font(SANS_B, 13)
    f_body = font(SANS, 11)
    f_num = font(SANS_B, 11)
    col_x = [30, 356, 682]
    col_w = 312
    y_top = 584
    for ci, (header, items) in enumerate(COLUMNS):
        x = col_x[ci]
        d.text((x, y_top), header, font=f_head, fill=TEAL_DARK)
        d.line([x, y_top + 20, x + col_w, y_top + 20], fill=GOLD, width=1)
        y = y_top + 28
        for num, _lon, _lat, _dx, _dy, _c, text in items:
            lines = wrap(d, text, f_body, col_w - 26)
            d.text((x, y), f"{num}.", font=f_num, fill=TEAL_DARK)
            for li, line in enumerate(lines):
                d.text((x + 26, y + li * 13), line, font=f_body, fill=INK)
            y += max(2, len(lines)) * 13 + 2

    # ---- footer ----
    d.line([30, 988, W - 30, 988], fill=GOLD, width=1)
    f_foot = font(SANS, 11)
    foot = "Every story above happened or was first reported on Thursday 3 December 2026.  Sources: wire reports of the day."
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, 996), foot,
           font=f_foot, fill=INK_SOFT)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
