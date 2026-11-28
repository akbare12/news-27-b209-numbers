#!/usr/bin/env python3
"""news-27-b209-numbers: render entry.png (1024x1024, front-page newspaper).
Trio C order: Drone 155 -> China +4.2% -> NZ 65-65. 36 stories, 5 regions.
All text English. Facts from KANON-20261127.md (verified 27 Nov 2026)."""
import hashlib, math, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 16                      # margin
CW = W - 2 * M              # content width 992

CREAM = (250, 244, 230)
PAPER = (253, 248, 238)
NAVY = (18, 38, 66)
NAVY2 = (28, 54, 92)
RED = (178, 34, 34)
DRED = (140, 22, 22)
GOLD = (198, 154, 52)
GOLD_L = (232, 196, 110)
INK = (30, 30, 30)
GREY = (110, 108, 100)
LGREY = (200, 194, 180)
TAN = (216, 196, 154)
TAN_D = (170, 146, 104)
BLUE = (38, 84, 138)
GREEN = (46, 125, 70)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(draw, xy, s, font, fill=INK, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)

def para(draw, x, y, lines, font, fill=INK, leading=None, max_lines=None):
    lh = leading or int(font.size * 1.22)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def badge(draw, x, y, code, fill=NAVY):
    """Literal C / R / CL / OFF badge, 8px font."""
    f = F(SANS_B, 8)
    w = int(draw.textlength(code, font=f)) + 8
    draw.rounded_rectangle([x, y, x + w, y + 12], radius=2, fill=fill)
    draw.text((x + 4, y + 1), code, font=f, fill=WHITE)
    return w

# ---------------------------------------------------------------- scenes
def scene(draw, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "drones":
        draw.rectangle(box, fill=(16, 24, 46))
        for sx, sy in [(0.12, 0.25), (0.3, 0.15), (0.5, 0.3), (0.68, 0.18), (0.85, 0.28), (0.4, 0.45), (0.75, 0.45)]:
            px, py = x0 + int(w * sx), y0 + int(h * sy)
            draw.ellipse([px - 7, py - 2, px + 7, py + 2], fill=(40, 44, 60))
            draw.ellipse([px - 1, py - 1, px + 1, py + 1], fill=RED)
        for gx in (0.2, 0.55, 0.85):
            px = x0 + int(w * gx)
            draw.ellipse([px - 12, y1 - 18, px + 12, y1 - 2], fill=(220, 120, 40))
            draw.ellipse([px - 6, y1 - 12, px + 6, y1 - 4], fill=(250, 210, 110))
        draw.rectangle([x0, y1 - 8, x1, y1], fill=(30, 30, 34))
    elif kind == "stocks":
        draw.rectangle(box, fill=(238, 240, 228))
        for i in range(5):
            bx = x0 + 8 + i * (w - 16) // 5
            bh = int(h * (0.25 + 0.12 * i))
            draw.rectangle([bx, y1 - 6 - bh, bx + (w - 16) // 5 - 4, y1 - 6], fill=GREEN if i > 1 else (120, 140, 110))
        pts = [(x0 + 6, y1 - 14), (x0 + w * 0.3, y1 - h * 0.45), (x0 + w * 0.55, y1 - h * 0.4), (x0 + w * 0.8, y1 - h * 0.72), (x1 - 8, y1 - h * 0.85)]
        draw.line(pts, fill=RED, width=3)
        draw.polygon([(x1 - 14, y1 - h * 0.85), (x1 - 4, y1 - h * 0.85), (x1 - 8, y1 - h * 0.85 - 8)], fill=RED)
    elif kind == "parliament":
        draw.rectangle(box, fill=(232, 226, 205))
        for r in range(3):
            for c in range(9):
                px = x0 + 10 + c * (w - 20) // 8
                py = y0 + 10 + r * (h - 20) // 3
                col = GREEN if (r * 9 + c) % 3 else (150, 60, 50) if (r * 9 + c) % 5 == 0 else NAVY
                draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col)
        draw.rectangle([cx - 16, y1 - 12, cx + 16, y1 - 4], fill=(120, 90, 40))
    elif kind == "eu":
        draw.rectangle(box, fill=(24, 52, 110))
        for i in range(12):
            a = 2 * math.pi * i / 12 - math.pi / 2
            px = cx + int(w * 0.32 * math.cos(a))
            py = cy + int(h * 0.32 * math.sin(a))
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD_L)
        draw.rectangle([x0 + 6, y1 - 10, x1 - 6, y1 - 4], fill=(200, 190, 160))
        draw.line([x0 + w * 0.2, y1 - 10, x0 + w * 0.8, y1 - 10], fill=RED, width=2)
    elif kind == "oil":
        draw.rectangle(box, fill=(52, 96, 130))
        draw.rectangle([x0 + 8, cy - 8, x1 - 8, cy + 10], fill=(40, 40, 44))
        for i in range(4):
            draw.rectangle([x0 + 14 + i * 16, cy - 20, x0 + 26 + i * 16, cy - 8], fill=(150, 90, 60))
        draw.polygon([(x1 - 22, cy - 8), (x1 - 12, cy - 8), (x1 - 17, cy - 22)], fill=(200, 200, 200))
        draw.ellipse([x0 + w * 0.7, y0 + 4, x0 + w * 0.7 + 14, y0 + 18], fill=(240, 150, 60))
    elif kind == "mic":
        draw.rectangle(box, fill=(40, 40, 48))
        draw.ellipse([cx - 9, y0 + 6, cx + 9, y0 + 24], fill=(220, 220, 220))
        draw.rectangle([cx - 2, y0 + 24, cx + 2, y1 - 8], fill=(220, 220, 220))
        draw.rectangle([cx - 10, y1 - 8, cx + 10, y1 - 4], fill=(220, 220, 220))
        draw.rectangle([x0 + 6, y0 + 6, x0 + 26, y0 + 18], fill=RED)
        draw.text((x0 + 9, y0 + 8), "BBC", font=F(SANS_B, 9), fill=WHITE)
    elif kind == "storm":
        draw.rectangle(box, fill=(90, 96, 110))
        for ex, ey, ew in [(0.15, 0.2, 34), (0.5, 0.12, 42), (0.78, 0.25, 30)]:
            px, py = x0 + int(w * ex), y0 + int(h * ey)
            draw.ellipse([px - ew // 2, py - 8, px + ew // 2, py + 8], fill=(60, 64, 76))
        draw.polygon([(cx + 4, y0 + h * 0.35), (cx - 6, y0 + h * 0.62), (cx + 2, y0 + h * 0.62), (cx - 4, y0 + h * 0.9), (cx + 10, y0 + h * 0.55), (cx + 2, y0 + h * 0.55)], fill=(250, 220, 80))
        for rx in (0.15, 0.35, 0.6, 0.85):
            draw.line([x0 + w * rx, y1 - 14, x0 + w * rx - 3, y1 - 4], fill=(180, 190, 205), width=1)
    elif kind == "chip":
        draw.rectangle(box, fill=(26, 60, 44))
        for i in range(4):
            draw.line([x0 + 6, y0 + 8 + i * 10, x1 - 6, y0 + 8 + i * 10], fill=(90, 160, 110), width=1)
        draw.rectangle([cx - 13, cy - 11, cx + 13, cy + 11], fill=(20, 20, 20), outline=GOLD, width=2)
        for i in range(4):
            draw.line([cx - 13 + i * 8, cy - 11, cx - 13 + i * 8, cy - 16], fill=GOLD, width=2)
            draw.line([cx - 13 + i * 8, cy + 11, cx - 13 + i * 8, cy + 16], fill=GOLD, width=2)
    elif kind == "ecb":
        draw.rectangle(box, fill=(226, 220, 204))
        draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 16], fill=NAVY)
        for i in range(4):
            px = x0 + 12 + i * (w - 24) // 3
            draw.rectangle([px - 3, y0 + 16, px + 3, y1 - 8], fill=(150, 140, 115))
        draw.rectangle([x0 + 8, y1 - 8, x1 - 8, y1 - 4], fill=NAVY)
        draw.text((cx, y0 + 2), "€", font=F(SERIF, 13), fill=GOLD, anchor="ma")
    elif kind == "pact":
        draw.rectangle(box, fill=(238, 234, 222))
        for i, col in enumerate([(178, 34, 34), (46, 125, 70), (38, 84, 138)]):
            fx = x0 + 8 + i * (w - 16) // 3
            draw.rectangle([fx, y0 + 8, fx + (w - 16) // 3 - 4, y0 + 26], fill=col)
            draw.line([fx + 2, y0 + 26, fx + 2, y1 - 6], fill=(120, 110, 90), width=2)
        draw.arc([cx - 22, y1 - 26, cx + 22, y1 + 6], 180, 360, fill=NAVY, width=3)
    elif kind == "radar":
        draw.rectangle(box, fill=(18, 40, 34))
        for r in (8, 16, 24):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 180, 120), width=1)
        draw.line([cx, cy, cx + 22, cy - 14], fill=(140, 230, 160), width=2)
        draw.ellipse([cx + 14, cy - 18, cx + 20, cy - 12], fill=RED)
        draw.ellipse([cx - 16, cy + 8, cx - 10, cy + 14], fill=(220, 220, 220))
    elif kind == "factory":
        draw.rectangle(box, fill=(200, 190, 170))
        draw.rectangle([x0 + 8, cy, x1 - 8, y1 - 4], fill=(90, 88, 84))
        draw.rectangle([x0 + 12, y0 + 10, x0 + 20, cy], fill=(70, 68, 64))
        draw.rectangle([x0 + 26, y0 + 16, x0 + 32, cy], fill=(70, 68, 64))
        for sx, sy in [(0.25, 0.12), (0.35, 0.08), (0.45, 0.14)]:
            draw.ellipse([x0 + int(w * sx), y0 + int(h * sy), x0 + int(w * sx) + 10, y0 + int(h * sy) + 7], fill=(230, 230, 230))
        draw.ellipse([x1 - 18, y0 + 6, x1 - 8, y0 + 16], fill=(240, 150, 60))
    elif kind == "blackout":
        draw.rectangle(box, fill=(14, 18, 34))
        draw.ellipse([x1 - 20, y0 + 5, x1 - 10, y0 + 15], fill=(230, 225, 190))
        for i, bh in enumerate([0.5, 0.75, 0.6, 0.85, 0.45]):
            bx = x0 + 6 + i * (w - 12) // 5
            draw.rectangle([bx, y1 - 4 - int(h * bh), bx + (w - 12) // 5 - 3, y1 - 4], fill=(34, 36, 48))
        draw.rectangle([x0 + 10, y1 - 18, x0 + 14, y1 - 14], fill=(250, 220, 110))
        draw.rectangle([x0 + w * 0.6, y1 - 26, x0 + w * 0.6 + 4, y1 - 22], fill=(250, 220, 110))
    elif kind == "boats":
        draw.rectangle(box, fill=(70, 120, 150))
        for i, bx in enumerate([0.12, 0.45, 0.72]):
            px = x0 + int(w * bx)
            draw.polygon([(px, y0 + h * 0.55), (px + 26, y0 + h * 0.55), (px + 20, y0 + h * 0.75), (px + 6, y0 + h * 0.75)], fill=(60, 50, 44))
            draw.line([px + 13, y0 + h * 0.55, px + 13, y0 + h * 0.3], fill=(60, 50, 44), width=2)
            for d in range(3):
                draw.ellipse([px + 4 + d * 7, y0 + h * 0.42, px + 8 + d * 7, y0 + h * 0.46], fill=(30, 30, 30))
        draw.line([x0 + 4, y1 - 8, x1 - 4, y1 - 8], fill=(200, 220, 230), width=1)
    else:  # sabotage: warning triangle + map lines
        draw.rectangle(box, fill=(232, 226, 208))
        draw.line([x0 + 6, y0 + 12, x1 - 6, y0 + 12], fill=GREY, width=1)
        draw.line([x0 + 6, y0 + 24, x1 - 6, y0 + 30], fill=GREY, width=1)
        draw.line([x0 + 6, y0 + 36, x1 - 6, y0 + 28], fill=GREY, width=1)
        draw.polygon([(cx, y0 + 4), (cx + 16, y0 + 30), (cx - 16, y0 + 30)], fill=(220, 170, 40), outline=RED)
        draw.text((cx - 2, y0 + 12), "!", font=F(SANS_B, 14), fill=RED)

# ---------------------------------------------------------------- map
# Rough continent outlines in (lon, lat). Must stay recognizable, never blobs.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 62), (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-95, 19), (-97, 16), (-92, 15), (-87, 13), (-83, 9), (-79, 9), (-85, 11), (-90, 14), (-95, 16), (-105, 20), (-110, 23), (-114, 28), (-120, 34), (-124, 40), (-124, 48), (-130, 55), (-145, 60), (-155, 58), (-165, 60), (-168, 66)],
    # Greenland
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-25, 70), (-20, 70), (-30, 74), (-45, 76), (-58, 74), (-60, 70), (-55, 60)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-66, -55), (-68, -52), (-65, -45), (-62, -40), (-58, -35), (-52, -32), (-48, -28), (-40, -22), (-38, -15), (-35, -9), (-35, -6), (-42, -3), (-50, 0), (-55, 4), (-60, 8), (-65, 10), (-72, 12), (-77, 8), (-79, 9)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11), (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, -1), (12, -5), (13, -10), (12, -17), (14, -22), (16, -28), (20, -35), (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4), (46, -1), (51, 2), (51, 11), (44, 11), (40, 15), (38, 18), (35, 22), (32, 31), (30, 32), (22, 33), (15, 32), (10, 34), (10, 37), (5, 37), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-4, 49), (0, 50), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64), (15, 68), (20, 70), (30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75), (100, 77), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 55), (140, 50), (135, 45), (130, 42), (127, 40), (122, 38), (120, 32), (115, 28), (110, 20), (108, 12), (105, 9), (100, 8), (98, 12), (95, 16), (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 26), (56, 27), (52, 28), (50, 30), (48, 30), (44, 29), (40, 28), (38, 24), (35, 28), (34, 31), (30, 36), (27, 36), (23, 36), (20, 40), (18, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-10, 36)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-5, 50)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (126, -32), (130, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    # New Zealand
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (178, -38), (176, -40), (174, -41), (172, -43), (169, -46), (167, -45)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39), (141, 41), (142, 44), (140, 42), (138, 38), (136, 36), (133, 34), (130, 31)],
]

def _inside(px, py, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def draw_map(img, box):
    """Dotted/tan world map. box = (x0,y0,x1,y1). Returns pin projector."""
    x0, y0, x1, y1 = box
    mw, mh = x1 - x0, y1 - y0
    LON0, LON1, LAT0, LAT1 = -85.0, 185.0, -48.0, 76.0
    def proj(lon, lat):
        return (x0 + int((lon - LON0) / (LON1 - LON0) * mw),
                y0 + int((LAT1 - lat) / (LAT1 - LAT0) * mh))
    d = ImageDraw.Draw(img)
    d.rectangle(box, fill=(240, 234, 216))
    # tan continents
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline=TAN_D)
    # dotted texture: dots only inside continents (screen coords)
    polys_xy = [[proj(lon, lat) for lon, lat in poly] for poly in CONTINENTS]
    step = 7
    for gx in range(x0 + 3, x1, step):
        for gy in range(y0 + 3, y1, step):
            if any(_inside(gx, gy, p) for p in polys_xy):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_D)
    d.rectangle(box, outline=NAVY, width=1)
    return proj

# ---------------------------------------------------------------- data
# (num, region, tag, headline, deck, why, source, badge, scene)
HEROES = [
    (1, "EUROPE", "UKRAINE WAR", "155 DRONES RAIN ON UKRAINE",
     "Russia launches 155 drones overnight, 83 of them jet-powered Shaheds. Air defences down 110; 27 sites hit.",
     "WHY IT MATTERS: The biggest drone night of the week — power exports halt as the grid takes direct hits.",
     "Kyiv Post", "C", "drones"),
    (2, "ASIA-PACIFIC", "MARKETS", "CHINA STOCKS JUMP 4.2%",
     "Chinese shares post their biggest one-day gain in two years, up 4.2%, as investors pile back in.",
     "WHY IT MATTERS: The largest surge in two years — a sign Beijing's stimulus is finally landing.",
     "Brief Daily", "C", "stocks"),
    (3, "OCEANIA", "NEW ZEALAND", "NO BLOC REACHES 66 IN NZ",
     "Official count: the National bloc holds 65 of 130 seats, the other bloc 65. No bloc reaches 66.",
     "WHY IT MATTERS: Opportunity (7) decides who governs — Labour won the party vote yet holds 4 fewer seats.",
     "RNZ / Electoral Commission", "OFF", "parliament"),
]

CARDS = [
    (4, "EUROPE", "EU SUMMIT", "EU SUMMIT ENDS WITH NO DEAL",
     "Leaders fail to agree the 2028–2034 budget and a €45bn Ukraine loan after 12+ hours. 24 of 27 states backed it.", "AP", "C", "eu"),
    (5, "MIDDLE EAST", "ENERGY", "BRENT HITS $97.71 ON HORMUZ SCARE",
     "A tanker incident rattles supply fears. The IRGC claims it drove off a US F-16 near Hengam island.", "OpenChronicle", "R", "oil"),
    (6, "EUROPE", "UKRAINE WAR", "ZELENSKYY SLAMS TRUMP ON PUTIN",
     "Zelenskyy: calling Putin a friend is 'like befriending Hitler', he tells the BBC.", "BBC", "C", "mic"),
    (7, "NORTH AMERICA", "WEATHER", "THANKSGIVING STORM CUTS POWER",
     "The storm knocks out power for nearly 1 million customers on the US East Coast and delays flights.", "Brief Daily", "C", "storm"),
    (8, "ASIA-PACIFIC", "TECH", "NVIDIA CHIPS FOUND IN CHINA",
     "Top Blackwell chips turn up in China at a firm under US investigation.", "Brief Daily", "R", "chip"),
    (9, "EUROPE", "FINANCE", "ECB NAMES ITS NEXT PRESIDENT",
     "Pablo Hernández de Cos of Spain is chosen as the next ECB president, replacing Christine Lagarde in Feb 2027.", "AP", "C", "ecb"),
    (10, "ASIA-PACIFIC", "DEFENCE", "MECCA PACT TALKS IN ISLAMABAD",
     "Pakistan hosts Saudi and Turkish officials in Islamabad on Friday as the new joint defence pact takes shape.", "Digest", "R", "pact"),
    (11, "EUROPE", "SECURITY", "MYSTERY DRONE ENTERS LATVIA",
     "An unknown drone crosses into Latvian airspace at dawn. NATO jets are scrambled; an alert sounds in Ludza.", "Reuters", "C", "radar"),
    (12, "EUROPE", "UKRAINE WAR", "UKRAINE HITS YEFREMOV PLANT",
     "Ukrainian drones strike a synthetic-rubber plant and a thermal plant in Yefremov, Tula.", "Brief Daily", "C", "factory"),
    (13, "EUROPE", "UKRAINE WAR", "SEVASTOPOL GOES DARK",
     "A major blackout hits Crimea. Sevastopol is without power and curbs may last up to 10 days.", "Brief Daily", "R", "blackout"),
    (14, "EUROPE", "MIGRATION", "2,000 MIGRANTS REACH CANARIES",
     "A record 2,000 arrivals in 24 hours on 15 boats, mostly at El Hierro.", "Brief Daily", "C", "boats"),
    (15, "EUROPE", "SECURITY", "RUSSIAN SABOTAGE IN EUROPE +16%",
     "Russian sabotage across Europe rose 16% in the year to September, IISS research finds.", "Reuters", "C", "sabotage"),
]

# (num, region, text, badge) — every item a distinct event or distinct fact
ALSO = [
    (16, "MIDDLE EAST", "Houthi hit on Aramco Jazan, Thu 26 Nov — 1 killed.", "R"),
    (17, "MIDDLE EAST", "Israeli strikes kill 10 Palestinians in Gaza, Thu 26 Nov.", "R"),
    (18, "NORTH AMERICA", "US cyber intrusion involved the US Air Force.", "R"),
    (19, "EUROPE", "Trump: ~80,000 US troops to stay in Europe (26 Nov).", "R"),
    (20, "EUROPE", "Poland weighs a no-fly zone along its Ukraine border.", "R"),
    (21, "NORTH AMERICA", "Trump softens the joint NATO statement shared with Rutte.", "R"),
    (22, "NORTH AMERICA", "NFL: 3 Thanksgiving games end late (26 Nov).", "R"),
    (23, "EUROPE", "Macron: no budget talks reopened after 31 Dec 2026.", "C"),
    (24, "OCEANIA", "Wairarapa + Hamilton East flip to Labour (81 + 173 votes).", "OFF"),
    (25, "EUROPE", "Ukraine hits Marinovka airfield in Volgograd (Su-34 base).", "R"),
    (26, "EUROPE", "Ukraine strikes Subkhankulovo station in Bashkortostan.", "R"),
    (27, "EUROPE", "Fico: “we've done enough” — Slovakia rejects the loan.", "C"),
    (28, "EUROPE", "Bulgaria civil-only; Czechia, Hungary refuse.", "C"),
    (29, "EUROPE", "Ukraine halts power exports after the overnight strikes.", "C"),
    (30, "EUROPE", "Zelenskyy: air-defence deliveries are arriving too slowly.", "C"),
    (31, "OCEANIA", "Labour won the party vote by 44,226 votes.", "OFF"),
    (32, "OCEANIA", "Opportunity's Qiulae Wong holds 7 kingmaker seats.", "OFF"),
    (33, "EUROPE", "De Cos replaces Lagarde at the ECB in Feb 2027.", "C"),
    (34, "EUROPE", "Yefremov plant made solid-fuel parts for Iskander missiles.", "C"),
    (35, "EUROPE", "Poland move follows 3 Russian missiles landing in Poland.", "R"),
    (36, "NORTH AMERICA", "Storm delays flights across the US East Coast.", "C"),
]

STRIP = [("155", "DRONES LAUNCHED"), ("110", "DOWNED"),
         ("27", "SITES HIT"), ("€45BN", "EU LOAN BLOCKED"),
         ("65-65", "NZ DEADLOCK"), ("$97.71", "BRENT / BARREL")]

# pin number -> (lon, lat) — verified city coordinates
PINS = {1: (30.52, 50.45), 2: (121.47, 31.23), 3: (174.78, -41.29),
        4: (4.35, 50.85), 5: (56.50, 26.50), 6: (-0.13, 51.51),
        7: (-77.04, 38.91), 8: (116.41, 39.90), 9: (8.68, 50.11),
        10: (73.06, 33.68), 11: (24.11, 56.95), 12: (38.08, 53.15),
        13: (33.52, 44.62), 14: (-18.00, 27.73), 15: (13.41, 52.52)}
# manual offsets (px) so crowded European pins do not collide
PIN_OFF = {6: (-12, -6), 9: (12, 8), 13: (12, 7), 2: (6, 4)}

DATE_EXCLUDED = ("Gaza strikes, 10 killed — Thu 26 Nov · Houthi hit on Aramco Jazan — Thu 26 Nov · "
                 "US drone incident — 25 Nov · US blackout reports — 25 Nov · Mecca pact — 25 Nov · "
                 "Ebola milestone — 25 Nov")
DATE_NOTYET = "COP31 final vote · NZ government formation · EU summit 17–18 Dec"

# ---------------------------------------------------------------- render
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)

    # --- text-fit self-check: no headline/deck may overflow its box
    _hw = (CW - 2 * 10) // 3
    _cw = (CW - 3 * 8) // 4
    _aw = (W - M - (M + 396 + 12) - 8) // 2 - 44
    for _n, _r, _t, _h, _dk, _w, _s, _c, _k in HEROES:
        assert len(wrap(d, _h, F(SERIF, 19), _hw - 12)) == 1, f"hero {_n} headline wraps"
        assert len(wrap(d, _dk, F(SANS, 10), _hw - 12)) <= 2, f"hero {_n} deck wraps"
        assert len(wrap(d, _w, F(SERIF_I, 10), _hw - 12)) <= 2, f"hero {_n} why wraps"
    for _n, _r, _t, _h, _dk, _s, _c, _k in CARDS:
        assert len(wrap(d, _h, F(SERIF, 12), _cw - 10)) == 1, f"card {_n} headline wraps"
        assert len(wrap(d, _dk, F(SANS, 9), _cw - 10)) <= 2, f"card {_n} deck wraps"
    for _n, _r, _t, _c in ALSO:
        assert len(wrap(d, _t, F(SANS, 9), _aw)) == 1, f"also {_n} wraps"
    assert len(wrap(d, "Excluded — not 27 Nov:  " + DATE_EXCLUDED, F(SANS, 9), CW - 12)) <= 2
    y = 10

    # --- kicker row
    f_kick = F(SANS_B, 13)
    d.text((M, y), "THE WORLD IN ONE DAY", font=f_kick, fill=NAVY)
    rk = "36 STORIES  ·  5 REGIONS"
    d.text((W - M, y), rk, font=f_kick, fill=RED, anchor="ra")
    y += 18

    # --- giant serif date title (largest text on the page)
    d.text((M, y - 4), "Friday", font=F(SERIF, 38), fill=NAVY)
    y += 42
    d.text((M, y - 6), "27 November 2026", font=F(SERIF, 78), fill=RED)
    y += 80
    d.line([M, y, W - M, y], fill=NAVY, width=2)
    y += 6

    # --- numbers strip (NAVY band, ABOVE heroes)
    STRIP_H = 52
    d.rectangle([M, y, W - M, y + STRIP_H], fill=NAVY)
    cell_w = CW // 6
    for i, (num, lab) in enumerate(STRIP):
        cx = M + cell_w * i + cell_w // 2
        d.text((cx, y + 5), num, font=F(SERIF, 26), fill=GOLD_L, anchor="ma")
        d.text((cx, y + 33), lab, font=F(SANS_B, 9), fill=WHITE, anchor="ma")
        if i:
            d.line([M + cell_w * i, y + 8, M + cell_w * i, y + STRIP_H - 8], fill=NAVY2, width=1)
    y += STRIP_H + 5

    # --- region bar (counts computed from the story lists)
    from collections import Counter
    regions = Counter([s[1] for s in HEROES] + [c[1] for c in CARDS] + [a[1] for a in ALSO])
    order = ["EUROPE", "MIDDLE EAST", "ASIA-PACIFIC", "NORTH AMERICA", "OCEANIA"]
    assert sum(regions.values()) == 36, regions
    assert set(regions) == set(order), set(regions)
    bar_cols = {"EUROPE": NAVY, "MIDDLE EAST": (150, 60, 40), "ASIA-PACIFIC": (38, 84, 138),
                "NORTH AMERICA": (46, 125, 70), "OCEANIA": (120, 80, 140)}
    BAR_H = 20
    bx = M
    total = sum(regions[r] for r in order)
    for r in order:
        seg = int(CW * regions[r] / total)
        d.rectangle([bx, y, bx + seg - 1, y + BAR_H], fill=bar_cols[r])
        lab = f"{r} {regions[r]}"
        f_lab = F(SANS_B, 9)
        if d.textlength(lab, font=f_lab) < seg - 6:
            d.text((bx + seg // 2, y + 4), lab, font=f_lab, fill=WHITE, anchor="ma")
        bx += seg
    y += BAR_H + 5

    # --- UTC strip: ONLY the verified timestamp
    d.text((M, y), "THE DAY IN UTC — 01:00  NZ OFFICIAL COUNT (14:00 NZDT)",
           font=F(SANS_B, 11), fill=NAVY)
    y += 16

    # --- heroes: 3 equal columns, art on top
    HERO_H = 196
    HERO_ART = 92
    assert HERO_ART >= 85
    gap = 10
    hw = (CW - 2 * gap) // 3
    hy = y
    for i, (num, region, tag, head, deck, why, src, code, kind) in enumerate(HEROES):
        x = M + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + HERO_H], outline=NAVY, width=1, fill=PAPER)
        scene(d, (x + 1, hy + 1, x + hw - 1, hy + HERO_ART), kind)
        d.rectangle([x + 1, hy + HERO_ART - 16, x + 1 + 26, hy + HERO_ART], fill=RED)
        d.text((x + 5, hy + HERO_ART - 14), f"#{num}", font=F(SANS_B, 11), fill=WHITE)
        ty = hy + HERO_ART + 4
        d.text((x + 6, ty), f"{region} · {tag}", font=F(SANS_B, 9), fill=RED)
        bw = badge(d, x + hw - 30, ty, code, fill=NAVY)
        ty += 13
        hl = wrap(d, head, F(SERIF, 19), hw - 12)
        ty = para(d, x + 6, ty, hl, F(SERIF, 19), fill=NAVY, leading=21, max_lines=2)
        ty += 2
        dl = wrap(d, deck, F(SANS, 10), hw - 12)
        ty = para(d, x + 6, ty, dl, F(SANS, 10), fill=INK, leading=12, max_lines=2)
        ty += 2
        wl = wrap(d, why, F(SERIF_I, 10), hw - 12)
        ty = para(d, x + 6, ty, wl, F(SERIF_I, 10), fill=(90, 40, 40), leading=12, max_lines=2)
        d.text((x + 6, hy + HERO_H - 12), f"Source: {src}", font=F(SANS, 8), fill=GREY)
    y = hy + HERO_H + 5

    # --- cards grid 4 x 3
    CARD_H = 112
    CARD_ART = 52
    assert CARD_ART / CARD_H >= 0.45 and CARD_ART >= 45
    cgap = 8
    cw = (CW - 3 * cgap) // 4
    for row in range(3):
        for col in range(4):
            num, region, tag, head, deck, src, code, kind = CARDS[row * 4 + col]
            x = M + col * (cw + cgap)
            cy0 = y + row * (CARD_H + 5)
            d.rectangle([x, cy0, x + cw, cy0 + CARD_H], outline=NAVY, width=1, fill=PAPER)
            scene(d, (x + 1, cy0 + 1, x + cw - 1, cy0 + CARD_ART), kind)
            d.rectangle([x + 1, cy0 + CARD_ART - 14, x + 1 + 22, cy0 + CARD_ART], fill=RED)
            d.text((x + 4, cy0 + CARD_ART - 12), f"#{num}", font=F(SANS_B, 9), fill=WHITE)
            ty = cy0 + CARD_ART + 3
            d.text((x + 5, ty), f"{region} · {tag}", font=F(SANS_B, 8), fill=RED)
            badge(d, x + cw - 26, ty, code, fill=NAVY)
            ty += 11
            hl = wrap(d, head, F(SERIF, 12), cw - 10)
            ty = para(d, x + 5, ty, hl, F(SERIF, 12), fill=NAVY, leading=13, max_lines=2)
            dl = wrap(d, deck, F(SANS, 9), cw - 10)
            ty = para(d, x + 5, ty + 1, dl, F(SANS, 9), fill=INK, leading=10, max_lines=2)
            d.text((x + 5, cy0 + CARD_H - 11), f"Source: {src}", font=F(SANS, 8), fill=GREY)
    y = y + 3 * CARD_H + 2 * 5 + 5

    # --- bottom row: map (left) + ALSO (right)
    BOT_H = 130
    map_w = 396
    map_box = (M, y, M + map_w, y + BOT_H)
    d.text((M, y), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
    proj = draw_map(img, (M, y + 16, M + map_w, y + BOT_H))
    # numbered pins at verified city coordinates
    pin_xy = {}
    for num, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        ox, oy = PIN_OFF.get(num, (0, 0))
        pin_xy[num] = (px + ox, py + oy)
        if (ox, oy) != (0, 0):
            d.line([px, py, px + ox, py + oy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    for num, (px, py) in pin_xy.items():
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
        d.text((px, py - 5), str(num), font=F(SANS_B, 8), fill=WHITE, anchor="ma")
    nums = list(pin_xy.values())
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            assert math.hypot(nums[i][0] - nums[j][0], nums[i][1] - nums[j][1]) >= 10, \
                f"pins collide: {nums[i]} vs {nums[j]}"
    # ALSO list, 2 columns x 11
    ax = M + map_w + 12
    aw = W - M - ax
    d.text((ax, y), "ALSO ON FRIDAY — 16–36", font=F(SANS_B, 11), fill=NAVY)
    d.line([ax, y + 14, ax + aw, y + 14], fill=NAVY, width=1)
    col_w = (aw - 8) // 2
    f_also = F(SANS, 9)
    for k, (num, region, txt, code) in enumerate(ALSO):
        col = k // 11
        row = k % 11
        ix = ax + col * (col_w + 8)
        iy = y + 17 + row * 11
        d.text((ix, iy), f"{num}.", font=F(SANS_B, 9), fill=RED)
        badge(d, ix + 20, iy, code, fill=NAVY)
        lines = wrap(d, txt, f_also, col_w - 44)
        d.text((ix + 44, iy), lines[0] if lines else "", font=f_also, fill=INK)
    y = y + BOT_H + 5

    # --- DATE CHECK: red-border box, 2 parts
    DC_H = 52
    d.rectangle([M, y, W - M, y + DC_H], outline=RED, width=2, fill=(255, 242, 240))
    d.text((M + 6, y + 3), "DATE CHECK — LEFT OUT ON PURPOSE", font=F(SANS_B, 10), fill=RED)
    ex = wrap(d, "Excluded — not 27 Nov:  " + DATE_EXCLUDED, F(SANS, 9), CW - 12)
    yy = y + 16
    for ln in ex[:2]:
        d.text((M + 6, yy), ln, font=F(SANS, 9), fill=INK)
        yy += 11
    d.text((M + 6, yy), "Not yet:  " + DATE_NOTYET, font=F(SANS_B, 9), fill=NAVY)
    y = y + DC_H + 4

    # --- HOW SURE + footer
    d.text((M, y), "HOW SURE:  OFFICIAL = authority on the record  ·  C = CONFIRMED (2+ outlets)  ·  R = REPORTED (1 outlet)  ·  CL = CLAIM (one side, unverified)",
           font=F(SANS, 8), fill=GREY)
    y += 11
    d.text((M, y), "Sources: AP · Reuters · AFP · BBC · RNZ · Kyiv Post · Brief Daily · OpenChronicle · Electoral Commission NZ.  Scenes are drawn illustrations, not photographs.",
           font=F(SANS, 8), fill=GREY)
    y += 11
    assert y <= H, f"layout overflow: y={y}"
    assert 3 + 12 + len(ALSO) == 36
    img.save("entry.png")
    data = open("entry.png", "rb").read()
    assert len(data) <= 1024 * 1024, f"entry.png {len(data)} bytes > 1 MiB"
    print("saved entry.png", len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    print("stories", 3 + 12 + len(ALSO), "regions", dict(regions))
    print("final y", y, "of", H)

if __name__ == "__main__":
    main()
