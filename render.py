#!/usr/bin/env python3
"""Broadsheet front page: Friday 27 November 2026 world news. PIL renderer."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")
INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
NAVY = (24, 48, 96)
TEAL = (14, 90, 90)
GOLD = (176, 128, 20)
GREY = (90, 88, 82)
LIGHT = (232, 228, 218)
MID = (210, 204, 190)

def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def box(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)

def rule(x, y, w, color=INK, width=2):
    d.line([(x, y), (x + w, y)], fill=color, width=width)

def tag(x, y, label, color):
    f = SANS_B(11)
    tw = d.textlength(label, font=f)
    box(x, y, tw + 10, 15, fill=color)
    d.text((x + 5, y + 1), label, font=f, fill=(255, 255, 255))

# ============ MASTHEAD: the date is the largest element ============
text(512, 6, "THE WORLD IN ONE PAGE", SANS_B(13), fill=GREY, anchor="ma")
text(512, 24, "FRIDAY 27 NOVEMBER 2026", SERIF_B(62), anchor="ma")
rule(24, 96, 976, width=3)
text(512, 102, "24 STORIES  \u00b7  7 REGIONS  \u00b7  EVERY ONE FROM THIS FRIDAY", SANS_B(15), anchor="ma")
text(512, 122, "The day's most consequential news \u2014 verified against wires and official records",
     SERIF(14), fill=GREY, anchor="ma")
rule(24, 142, 976, width=1)

# ============ DAY IN NUMBERS strip ============
NUMBERS = [("65 / 130", "NZ coalition seats \u2014 one short"),
           ("\u20ac45B", "Ukraine loan backed, deferred"),
           ("155", "drones at Ukraine overnight"),
           ("+4.2%", "CSI 300, best day in 2 yrs"),
           ("~1,000,000", "US outages at storm peak")]
box(12, 150, 1000, 44, fill=NAVY)
for i, (n, lab) in enumerate(NUMBERS):
    x = 12 + i * 200
    text(x + 100, 154, n, SANS_B(19), fill=(255, 255, 255), anchor="ma")
    text(x + 100, 176, lab, SANS(11), fill=(210, 220, 240), anchor="ma")
    if i:
        d.line([(x, 156), (x, 188)], fill=(120, 140, 170), width=1)

# ============ UTC TIMELINE strip ============
TL = [("00:00", "Riyadh hit again"), ("04:40", "Estonia drone warning"),
      ("06:00", "155 drones reported"), ("08:11", "UK benefits offline"),
      ("AM", "China markets surge"), ("13:30", "F1 practice 1"),
      ("17:00", "F1 practice 2"), ("DAY", "NZ count \u00b7 EU outcome")]
text(14, 200, "FRIDAY IN UTC", SANS_B(12), fill=RED)
y0 = 216
d.line([(24, y0 + 8), (1000, y0 + 8)], fill=NAVY, width=2)
for i, (t, lab) in enumerate(TL):
    x = 30 + i * 124
    d.ellipse([x + 18, y0 + 2, x + 30, y0 + 14], fill=RED, outline=(255, 255, 255), width=1)
    text(x + 24, y0 + 16, t, SANS_B(11), anchor="ma")
    for j, ln in enumerate(wrap(lab, SANS(10), 112)):
        text(x + 24, y0 + 30 + j * 12, ln, SANS(10), anchor="ma", fill=GREY)

# ============ LEADS: 2x2 grid, literal drawn illustrations ============
LEADS = [
    ("1  NZ ELECTION", "LUXON LOSES MAJORITY",
     "Final count: the coalition holds 65 of 130 seats \u2014 one short. The Opportunity Party wins 7 seats and now holds the balance of power.",
     "CONFIRMED \u00b7 Reuters / AP", "seats"),
    ("2  EU SUMMIT", "NO BUDGET DEAL; LOAN DEFERRED",
     "The summit ends with no 2028\u201334 budget deal. A \u20ac45B Ukraine loan wins backing from 24 states but is deferred to December.",
     "REPORTED \u00b7 Fri 27 Nov", "table"),
    ("3  GULF FALLOUT", "THE NIGHT THE WAR CAME HOME",
     "Friday's fallout: two Italian technicians killed by debris in Kuwait. Iran denies a role; Trump says \u201cvictory at hand\u201d.",
     "REPORTED \u00b7 Fri 27 Nov", "gulf"),
    ("4  THANKSGIVING STORM", "AFTERMATH: 600,000 STILL DARK",
     "Outages peaked near a million; 600,000+ still without power Friday. Central Park rain, 1.82 in \u2014 the wettest Thanksgiving on record.",
     "CONFIRMED \u00b7 Fri 27 Nov", "storm"),
]

def draw_seats(x, y, w, h):
    box(x, y, w, h, fill=(235, 230, 220), outline=MID)
    text(x + w // 2, y + 4, "BALLOT COUNT", SANS_B(9), anchor="ma")
    for i in range(10):
        col = RED if i < 5 else NAVY
        d.rectangle([x + 12 + i * 12, y + 20, x + 21 + i * 12, y + 46], fill=col)
    text(x + w // 2, y + 50, "65 GOVT", SANS_B(13), fill=RED, anchor="ma")
    text(x + w // 2, y + 66, "65 REST", SANS_B(13), fill=NAVY, anchor="ma")
    text(x + w // 2, y + 84, "ONE SHORT", SANS_B(11), fill=INK, anchor="ma")

def draw_table(x, y, w, h):
    box(x, y, w, h, fill=(235, 230, 220), outline=MID)
    d.ellipse([x + 14, y + 24, x + w - 14, y + 62], outline=NAVY, width=3)
    for cx in (x + 34, x + w // 2, x + w - 34):
        d.ellipse([cx - 8, y + 38, cx + 8, y + 50], fill=NAVY)
    # empty chair at the head of the table
    d.rectangle([x + w // 2 - 14, y + 10, x + w // 2 + 14, y + 21], outline=RED, width=3)
    text(x + w // 2, y + 66, "\u20ac45B  ON HOLD", SANS_B(15), fill=RED, anchor="ma")
    text(x + w // 2, y + 84, "24 BACK IT \u00b7 0 SEAL IT", SANS_B(10), anchor="ma")

def draw_gulf(x, y, w, h):
    box(x, y, w, h, fill=(200, 220, 235), outline=MID)
    d.polygon([(x + 20, y + 100), (x + 55, y + 30), (x + 95, y + 45), (x + 110, y + 105)],
              fill=(150, 170, 120))
    d.polygon([(x + 60, y + 40), (x + 130, y + 60), (x + 125, y + 110), (x + 70, y + 105)],
              fill=(235, 225, 200))
    for bx, by in ((x + 88, y + 52), (x + 102, y + 60)):
        d.rectangle([bx, by, bx + 8, by + 18], fill=INK)
    # blast star over Kuwait site
    cx, cy = x + 46, y + 46
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)) * 12, math.sin(math.radians(ang)) * 12
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    text(x + w // 2, y + 6, "GULF", SANS_B(11), anchor="ma")
    text(x + w // 2, y + 90, "DEBRIS KILLS 2 IN KUWAIT", SANS_B(10), fill=RED, anchor="ma")

def draw_storm(x, y, w, h):
    box(x, y, w, h, fill=(60, 70, 95), outline=MID)
    for rx in range(x + 10, x + w - 8, 18):
        d.line([(rx, y + 10), (rx - 6, y + 30)], fill=(160, 200, 240), width=2)
        d.line([(rx, y + 44), (rx - 6, y + 64)], fill=(160, 200, 240), width=2)
    # dark houses
    for hx in (x + 12, x + 52, x + 92):
        d.rectangle([hx, y + 62, hx + 30, y + 92], fill=(25, 25, 35))
        d.polygon([(hx - 3, y + 62), (hx + 15, y + 50), (hx + 33, y + 62)], fill=(40, 30, 25))
    # rain gauge
    d.rectangle([x + w - 22, y + 58, x + w - 10, y + 92], outline=(255, 255, 255), width=2)
    d.rectangle([x + w - 21, y + 70, x + w - 11, y + 91], fill=(120, 180, 230))
    text(x + w // 2, y + 94, "1.82 IN \u2014 RECORD RAIN", SANS_B(10), fill=(255, 255, 255), anchor="ma")

DRAW = {"seats": draw_seats, "table": draw_table, "gulf": draw_gulf, "storm": draw_storm}
LY = 268
for i, (kicker, head, summ, src, kind) in enumerate(LEADS):
    cx = 12 + (i % 2) * 506
    cy = LY + (i // 2) * 128
    box(cx, cy, 500, 122, fill=(255, 255, 255), outline=INK, width=1)
    DRAW[kind](cx + 8, cy + 8, 132, 106)
    tx = cx + 150
    text(tx, cy + 6, kicker, SANS_B(11), fill=RED)
    for j, ln in enumerate(wrap(head, SERIF_B(20), 340)):
        text(tx, cy + 22 + j * 23, ln, SERIF_B(20))
    sy = cy + 22 + len(wrap(head, SERIF_B(20), 340)) * 23 + 2
    for j, ln in enumerate(wrap(summ, SANS(13), 340)[:2]):
        text(tx, sy + j * 16, ln, SANS(13))
    text(tx, cy + 106, src, SANS_B(10), fill=GREY)

# ============ WORLD MAP with numbered pins ============
MY = 528
box(12, MY, 1000, 96, fill=(222, 232, 240), outline=INK, width=1)
text(22, MY + 4, "WHERE IT HAPPENED \u2014 NUMBERED PINS", SANS_B(12), fill=NAVY)
# rough continents (lon/lat -> x/y)
def mp(lon, lat):
    return 40 + (lon + 170) / 360.0 * 940, MY + 22 + (75 - lat) / 125.0 * 62
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 62), (-75, 45), (-80, 30),
     (-95, 20), (-105, 25), (-115, 32), (-125, 48), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-40, -5), (-35, -25), (-55, -35), (-70, -20), (-75, 0), (-80, 10)],
    [(-10, 36), (0, 44), (10, 58), (20, 70), (40, 68), (30, 45), (15, 38), (0, 36), (-10, 36)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 15), (43, 11), (51, 2), (40, -10),
     (35, -25), (28, -33), (18, -35), (12, -18), (9, 4), (-8, 5), (-15, 12), (-10, 30), (-6, 35)],
    [(40, 70), (60, 70), (90, 75), (130, 72), (160, 66), (180, 65), (160, 55),
     (140, 40), (120, 25), (100, 10), (80, 8), (60, 25), (45, 40), (40, 55), (40, 70)],
    [(115, -12), (130, -12), (145, -20), (150, -38), (135, -35), (115, -32), (115, -12)],
]
for poly in CONTINENTS:
    d.polygon([mp(lo, la) for lo, la in poly], fill=(170, 190, 160), outline=GREY)
PINS = [(1, -174, -41), (2, 4, 51), (3, 48, 29), (4, -74, 41), (5, 121, 31),
        (6, 31, 50), (7, -77, 39), (8, 9, 51), (9, -4, 40), (10, 73, 34),
        (11, 24, 57), (12, 0, 51), (13, 51, 36), (14, 139, 35)]
for n, lon, lat in PINS:
    px, py = mp(lon, lat)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px, py - 1), str(n), font=SANS_B(9), fill=(255, 255, 255), anchor="mm")
text(1012, MY + 4, "1 NZ \u00b7 2 EU \u00b7 3 GULF \u00b7 4 USA", SANS(10), fill=GREY, anchor="ra")

# ============ HOW SURE legend ============
text(14, 630, "HOW SURE:", SANS_B(12), fill=RED)
text(96, 630, "CONFIRMED = verified on a wire  \u00b7  OFFICIAL = government announcement  \u00b7  REPORTED = named outlet, 27 Nov  \u00b7  FORECAST = prediction",
     SANS(12))

# ============ TIER 2: pictogram + headline + tag + source ============
T2 = [
    ("CHINA MARKETS SURGE", "CSI 300 +4.2%, best day in 2+ years; Kospi +4.3%. State Council meeting, \u201cnational team\u201d pledge.", "CONFIRMED", "Xinhua / Reuters", "chart"),
    ("155 DRONES AT UKRAINE", "110 of 155 downed by 08:00; 6 killed in a day; power cut in six regions. NATO jets scrambled.", "CONFIRMED", "Ukraine Air Force", "drone"),
    ("TRUMP TO PUTIN: \u201cPULL BACK\u201d", "Told Putin in China to end aggression in Europe. Putin welcome at the Dec G20 in Florida.", "REPORTED", "Reuters", "flag"),
    ("DE COS TO LEAD THE ECB", "Pablo Hern\u00e1ndez de Cos succeeds Lagarde on 7 Feb 2027. Boone, Brunnermeier join the board.", "REPORTED", "Fri 27 Nov", "bank"),
    ("SPAIN VOTES SUNDAY", "Last polls: PP ~31%, Vox ~18%, PSOE ~29%. Far right could enter government for the first time since Franco.", "FORECAST", "Polls to 23 Nov", "vote"),
    ("MECCA PACT MEETS", "Erdo\u011fan\u2019s approval published Friday; foreign ministers of Turkey, Saudi Arabia, Pakistan meet in Islamabad.", "REPORTED", "Reuters", "hands"),
    ("DRONE OVER LATVIA", "Unidentified drone briefly violated Latvian airspace in the early hours; NATO fighters scrambled.", "CONFIRMED", "Reuters", "radar"),
    ("UK BENEFITS OFFLINE", "DWP took services offline after a cyber incident. Payments unaffected; no sign of data theft.", "OFFICIAL", "DWP, 08:11 GMT", "laptop"),
    ("RUSSIAN SABOTAGE UP 16%", "IISS: incidents in Europe up 16% in the year to Sept; arson doubled; IED attacks rose 4 to 11.", "REPORTED", "Reuters / IISS", "flame"),
    ("IRAN: \u201cWE HAVE NO MONEY\u201d", "WSJ: Pezeshkian\u2019s words as food inflation tops 110%; rial at 2.9m per dollar; blackouts roll on.", "REPORTED", "Wall Street Journal", "bread"),
]
TAGC = {"CONFIRMED": (14, 110, 40), "OFFICIAL": NAVY, "REPORTED": (120, 70, 10), "FORECAST": (140, 90, 140)}

def pict(kind, x, y):
    box(x, y, 40, 40, fill=(238, 234, 224), outline=MID)
    if kind == "chart":
        d.line([(x + 7, y + 32), (x + 16, y + 22), (x + 25, y + 26), (x + 34, y + 9)], fill=TEAL, width=3)
        d.polygon([(x + 34, y + 9), (x + 28, y + 9), (x + 34, y + 15)], fill=TEAL)
    elif kind == "drone":
        d.ellipse([x + 13, y + 16, x + 27, y + 24], fill=INK)
        d.line([(x + 6, y + 12), (x + 34, y + 12)], fill=INK, width=2)
        d.line([(x + 6, y + 28), (x + 34, y + 28)], fill=INK, width=2)
        d.ellipse([x + 4, y + 10, x + 10, y + 14], outline=INK)
        d.ellipse([x + 30, y + 10, x + 36, y + 14], outline=INK)
    elif kind == "flag":
        d.line([(x + 10, y + 6), (x + 10, y + 34)], fill=INK, width=2)
        d.polygon([(x + 10, y + 6), (x + 32, y + 12), (x + 10, y + 18)], fill=RED)
    elif kind == "bank":
        d.polygon([(x + 5, y + 16), (x + 20, y + 6), (x + 35, y + 16)], fill=NAVY)
        for cx in (x + 10, x + 20, x + 30):
            d.rectangle([cx - 2, y + 18, cx + 2, y + 30], fill=NAVY)
        d.rectangle([x + 5, y + 31, x + 35, y + 34], fill=NAVY)
    elif kind == "vote":
        d.rectangle([x + 8, y + 8, x + 32, y + 32], outline=INK, width=2)
        d.line([(x + 12, y + 20), (x + 18, y + 27), (x + 29, y + 12)], fill=RED, width=3)
    elif kind == "hands":
        d.ellipse([x + 8, y + 14, x + 20, y + 26], fill=TEAL)
        d.ellipse([x + 20, y + 14, x + 32, y + 26], fill=GOLD)
    elif kind == "radar":
        d.ellipse([x + 7, y + 7, x + 33, y + 33], outline=TEAL, width=2)
        d.ellipse([x + 14, y + 14, x + 26, y + 26], outline=TEAL)
        d.ellipse([x + 18, y + 18, x + 22, y + 22], fill=RED)
        d.line([(x + 20, y + 20), (x + 30, y + 10)], fill=RED, width=2)
    elif kind == "laptop":
        d.rectangle([x + 8, y + 11, x + 32, y + 26], outline=INK, width=2)
        d.rectangle([x + 5, y + 27, x + 35, y + 31], fill=INK)
        text(x + 20, y + 13, "!", SANS_B(14), fill=RED, anchor="ma")
    elif kind == "flame":
        d.polygon([(x + 20, y + 6), (x + 28, y + 18), (x + 32, y + 30), (x + 20, y + 34),
                   (x + 8, y + 30), (x + 12, y + 18)], fill=(220, 90, 20))
    elif kind == "bread":
        d.ellipse([x + 7, y + 14, x + 33, y + 28], fill=(190, 140, 60))
        d.line([(x + 12, y + 18), (x + 28, y + 18)], fill=(120, 80, 20), width=2)

TY = 650
for i, (head, summ, tg, src, kind) in enumerate(T2):
    cx = 12 + (i % 2) * 506
    cy = TY + (i // 2) * 46
    box(cx, cy, 500, 44, fill=(255, 255, 255), outline=MID)
    pict(kind, cx + 5, cy + 2)
    text(cx + 50, cy + 3, head, SANS_B(14))
    tag(cx + 500 - 118, cy + 4, tg, TAGC[tg])
    lines = wrap(summ, SANS(11), 442)
    if lines:
        text(cx + 50, cy + 20, lines[0], SANS(11), fill=(40, 40, 40))
    if len(lines) > 1:
        src_txt = "  \u00b7 " + src
        sw = d.textlength(src_txt, font=SANS_B(10))
        l2 = lines[1]
        while l2 and " " in l2 and d.textlength(l2, font=SANS(11)) + sw > 442:
            l2 = l2.rsplit(" ", 1)[0]
        text(cx + 50, cy + 33, l2, SANS(11), fill=(40, 40, 40))
        text(cx + 50 + d.textlength(l2, font=SANS(11)), cy + 34, src_txt, SANS_B(10), fill=GREY)

# ============ BRIEFS: 10 one-liners, large type ============
BRIEFS = [
    ("VAAL DAM", "Second sluice gate opens; dam at 113.25%."),
    ("UGANDA", "Troops to leave Lubero, DRC, in two weeks."),
    ("TALBOTT DEAD AT 80", "Ex-Time reporter, Clinton deputy secretary."),
    ("F1 QATAR", "Antonelli fastest, 1:23.217; Mercedes 1\u20132."),
    ("ALBANIA PROTESTS", "\u201cFlamingo\u201d student revolt rolls on."),
    ("HOUTHIS HIT REFINERY", "Aramco Jazan struck; 1 worker dead."),
    ("MACY'S PARADE", "Storm moves parade to Saturday."),
    ("ESTONIA WARNS", "Drone warning 05:40 CET; jets scrambled."),
    ("ECB BOARD", "Boone, Brunnermeier named with De Cos."),
    ("BLACK FRIDAY", "Biggest US shopping day falls on 27 Nov."),
]
text(14, 884, "IN BRIEF", SANS_B(13), fill=RED)
rule(14, 900, 996, width=1)
BY = 906
for i, (lead, rest) in enumerate(BRIEFS):
    cx = 12 + (i % 2) * 506
    cy = BY + (i // 2) * 16
    text(cx, cy, lead + " \u2014 ", SANS_B(13))
    text(cx + d.textlength(lead + " \u2014 ", font=SANS_B(13)), cy, rest, SANS(13))

# ============ DATE CHECK strip ============
box(12, 986, 1000, 34, fill=(30, 30, 30))
text(512, 990, "DATE CHECK \u2014 LEFT OUT ON PURPOSE, NOT 27 NOV:",
     SANS_B(12), fill=(255, 210, 90), anchor="ma")
text(512, 1005, "Shenzhou-24 (25 Nov) \u00b7 Miss Universe (25 Nov) \u00b7 Serbia vote (25 Oct) \u00b7 StarMind satellites (25 Nov) \u00b7 Cairo tanker fire (25 Nov) \u00b7 Voyager milestone (18 Nov)",
     SANS(11), fill=(255, 255, 255), anchor="ma")

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved", os.path.join(BASE, "entry.png"), img.size)

