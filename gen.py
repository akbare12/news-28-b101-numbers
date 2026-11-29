#!/usr/bin/env python3
"""news-28 b101: 35 stories, Kunar hero, map bottom-right, KPI casualty-focused."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234); NAVY = (17, 34, 58); GOLD = (230, 195, 107)
INK = (15, 23, 42); CRIMSON = (153, 27, 27); RED = (220, 38, 38)
GREY = (96, 102, 116); LINE = (203, 196, 180); WHITE = (255, 255, 255)
GREEN = (30, 122, 52); AMBER = (180, 83, 9); DARKRED = (185, 28, 28)
SKY = (186, 214, 235); SAND = (232, 220, 196); SEA = (168, 198, 222)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
def serif_b(s): return F("DejaVuSerif-Bold.ttf", s)
def serif(s): return F("DejaVuSerif.ttf", s)
def serif_i(s):
    p = os.path.join(FD, "DejaVuSerif-Italic.ttf")
    return F("DejaVuSerif-Italic.ttf", s) if os.path.exists(p) else F("DejaVuSerif.ttf", s)
def sans(s): return F("DejaVuSans.ttf", s)
def sans_b(s): return F("DejaVuSans-Bold.ttf", s)

def wrap(text, font, width):
    words = text.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def fit(text, mkfont, sizes, width, max_lines):
    for s in sizes:
        f = mkfont(s); ls = wrap(text, f, width)
        if len(ls) <= max_lines: return f, ls
    f = mkfont(sizes[-1]); return f, wrap(text, f, width)[:max_lines]

def pill(d, x, y, label, fill):
    f = sans_b(9); w = int(f.getlength(label)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=7, fill=fill)
    d.text((x + 6, y + 2), label, font=f, fill=WHITE)
    return w

def badge(d, x, y, n, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY)
    f = sans_b(11); t = str(n)
    d.text((x + r - f.getlength(t) / 2, y + r - 7), t, font=f, fill=GOLD)

PILL_FILL = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": DARKRED}

# n, tag, kicker, region, headline, body, why, time_src, pill, scene
CARDS = [
 (1, "SCHOOL BLAST", "SOUTH ASIA \u00b7 ASADABAD, KUNAR", "South Asia",
  "Blast beside an Afghan school kills 10",
  "10 dead, 110 hurt \u2014 blast at an explosives depot run by a mine firm.",
  "Deadliest blast near a school this year; depot safety under scrutiny.",
  "\u224805:30 UTC \u00b7 AP \u00b7 CNN \u00b7 Reuters", "CONFIRMED", "blast"),
 (2, "LOCAL VOTE", "EAST ASIA \u00b7 TAIPEI", "East Asia",
  "KMT keeps Taipei and 11 posts; DPP doubles to 10",
  "Chiang 781,312 = 53.7% vs Shen 664,586 = 45.7%; margin 116,726; turnout 72.1%.",
  "DPP gains ground after its 2022 rout; KMT holds the capital.",
  "08:00 UTC \u00b7 Focus Taiwan/CNA \u00b7 AP \u00b7 Reuters", "CONFIRMED", "taipei"),
 (3, "DRONE CLAIM", "EUROPE \u00b7 MOSCOW", "Europe",
  "Russia says it downed 1,246 Ukrainian drones",
  "1,246 overnight, defence ministry says; unverified: 400+ aimed at Moscow.",
  "Biggest single-night drone claim of the war; Kyiv silent.",
  "\u224805:00 UTC \u00b7 Reuters \u00b7 Globe and Mail", "CLAIM", "drones"),
 (4, "LABOR OUT", "OCEANIA \u00b7 MELBOURNE", "Oceania",
  "Victoria's Coalition ends 12 years of Labor rule",
  "12 years of Labor end; Wilson, 36, to be premier.",
  "Coalition returns after a dozen years out of power.",
  "09:30 UTC \u00b7 ABC \u00b7 Guardian", "CONFIRMED", "melbourne"),
 (5, "SEA RESCUES", "EUROPE \u00b7 CRETE, GREECE", "Europe",
  "About 1,000 migrants reach Crete in one day",
  "About 1,000 landed in a day, coast guard; 2 dead, 41 rescued off Gavdos.",
  "Busiest single day on the Crete route this year.",
  "Sat \u00b7 Reuters \u00b7 AP", "CONFIRMED", "crete"),
 (6, "WEDDING STRIKE", "SE ASIA \u00b7 MOE BYE", "SE Asia",
  "Myanmar wedding air strike: 21 dead, group says",
  "21 dead incl. 5 children, rights group; army bombs, witnesses told AFP.",
  "Strike on a celebration draws rare condemnation.",
  "\u224812:00 UTC \u00b7 AFP \u00b7 Al Jazeera", "REPORTED", "wedding"),
 (7, "PM ROTATION", "MIDDLE EAST \u00b7 JERUSALEM", "Middle East",
  "Netanyahu offers rival Eisenkot first turn as PM",
  "Rotation deal offered; no answer yet; mandate runs to 6 Dec.",
  "A unity deal could end months of deadlock.",
  "\u224818:00 UTC \u00b7 Times of Israel \u00b7 Haaretz", "CONFIRMED", "jerusalem"),
 (8, "QUAKE", "NORTH AMERICA \u00b7 LOS ANGELES", "North America",
  "M5.0 quake shakes Los Angeles; no injuries",
  "M5.0 strongest there in 12 years, USGS; off Manhattan Beach; 40+ aftershocks.",
  "No damage reported despite the shaking.",
  "17:30 UTC \u00b7 USGS \u00b7 NBC \u00b7 CBS LA", "CONFIRMED", "quake"),
 (9, "PARADE 100", "NORTH AMERICA \u00b7 NEW YORK", "North America",
  "Macy's 100th parade marches, 2 days late",
  "First weather postponement, Macy's says; a storm put it off 2 days.",
  "A century of parades, first ever moved by weather.",
  "13:30 UTC \u00b7 CBS New York \u00b7 ABC News \u00b7 CNN", "CONFIRMED", "parade"),
 (10, "SEA COURT", "S. ATLANTIC \u00b7 FALKLANDS", "S. Atlantic",
  "Sea court rejects Argentina bid to halt Falklands oil",
  "18-3 vote of judges, ITLOS, Hamburg; Sea Lion drilling can go ahead.",
  "Oil drilling off the islands clears its last legal hurdle.",
  "Sat \u00b7 CNN \u00b7 BBC", "OFFICIAL", "falklands"),
 (11, "FINAL", "LATIN AMERICA \u00b7 MONTEVIDEO", "Latin America",
  "Palmeiras beat Estudiantes 1-0 to win the Libertadores",
  "4th title; Ram\u00f3n Sosa header, minute 52; final ends 1-0.",
  "Sosa's header seals a fourth continental crown.",
  "20:00 UTC \u00b7 FIFA.com", "OFFICIAL", "trophy"),
]

# n, text, source, region
BRIEFS = [
 (12, "Kamchatka Deep M6.7 quake, no damage", "USGS", "Asia-Pacific"),
 (13, "Albania student protest turns violent, 30+ hurt", "AP", "Europe"),
 (14, "Kyiv Holodomor famine day marked", "Presidency", "Europe"),
 (15, "Kyiv Russian drones kill 1, hurt 5", "Ukrinform, UNN", "Europe"),
 (16, "Bryansk Russia says drone hit bus: 9 hurt", "Reuters", "Europe"),
 (17, "Saudi Arabia says Houthi missile downed", "Reuters", "Middle East"),
 (18, "West Bank settler attacks wound 6", "Anadolu", "Middle East"),
 (19, "Paris 8 nations urge a Palestinian vote", "France 24", "Europe"),
 (20, "New Delhi WHO urges measles action", "WHO", "South Asia"),
 (21, "Virginia 51 measles cases since October", "Free Press", "North America"),
 (22, "Wyoming up to 18 inches of snow forecast", "NWS", "North America"),
 (23, "Kazakhstan cyclone brings snow", "Kazhydromet", "Asia-Pacific"),
 (24, "Peru, Ecuador El Ni\u00f1o rains bring floods", "AP", "Latin America"),
 (25, "Honduras bus crash kills at least 8", "La Prensa", "Latin America"),
 (26, "DR Congo families flee army\u2013M23 clashes", "SABC", "Africa"),
 (27, "Algiers Algeria holds local elections", "APS", "Africa"),
 (28, "Sarawak State poll nominations close", "Bernama", "SE Asia"),
 (29, "US Small Business Saturday shopping day", "SBA", "North America"),
 (30, "Atlanta Braves sign pitcher Mahle for $40m", "Braves", "North America"),
 (31, "Qatar George Russell takes F1 pole", "F1", "Middle East"),
 (32, "Tokyo Malinin wins NHK Trophy skating", "AP", "East Asia"),
 (33, "London All Blacks beat England 26\u20138", "NZ Herald", "Europe"),
 (34, "Bologna Davis Cup semi: Spain beat GB 2\u20130", "LTA", "Europe"),
 (35, "Christchurch India 116/6 after NZ 356", "Cricinfo", "Oceania"),
]

REGION_CANON = {"East Asia": 2, "South Asia": 2, "Europe": 9, "Oceania": 2,
 "SE Asia": 2, "Middle East": 4, "North America": 6, "S. Atlantic": 1,
 "Latin America": 3, "Africa": 2, "Asia-Pacific": 2}

KPI = [("110", "HURT \u00b7 KUNAR BLAST"), ("21", "DEAD \u00b7 MYANMAR STRIKE"),
 ("9", "HURT \u00b7 BRYANSK BUS"), ("5", "HURT \u00b7 KYIV DRONES"),
 ("30+", "HURT \u00b7 ALBANIA PROTEST"), ("M6.7", "KAMCHATKA QUAKE")]

UTC = [("\u224805:30", "Kunar blast"), ("08:00", "Taiwan polls close"),
 ("09:30", "Victoria concession"), ("13:30", "Macy's parade"),
 ("17:30", "LA quake"), ("20:00", "Libertadores kick-off")]

MAP_PINS = [(1, "Kunar", 70, 35), (2, "Taipei", 121, 25), (3, "Moscow", 37, 55),
 (4, "Melbourne", 145, -38), (5, "Crete", 25, 35), (6, "Moe Bye", 97, 20),
 (7, "Jerusalem", 35, 31), (8, "LA", -118, 34), (9, "NY", -74, 40),
 (10, "Falklands", -59, -52), (11, "Montevideo", -56, -35)]

# ---------- flat-vector scenes ----------
def scene_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 213, 178))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(196, 168, 120))
    d.rectangle([x + int(w * .08), y + h - 78, x + int(w * .42), y + h - 26], fill=(250, 246, 238))
    d.polygon([(x + int(w * .08), y + h - 78), (x + int(w * .25), y + h - 104), (x + int(w * .42), y + h - 78)], fill=(150, 60, 50))
    for i in range(3):
        d.rectangle([x + int(w * (.14 + i * .09)), y + h - 62, x + int(w * (.19 + i * .09)), y + h - 40], fill=(90, 120, 150))
    cx, cy = x + int(w * .72), y + int(h * .38)
    import math
    for (r1, r2, c) in [(58, 30, (220, 120, 40)), (40, 20, (240, 170, 60)), (24, 12, (250, 220, 120))]:
        pts = []
        for k in range(16):
            r = r1 if k % 2 == 0 else r2
            a = math.radians(k * 22.5)
            pts.append((cx + int(r * math.cos(a)), cy + int(r * math.sin(a))))
        d.polygon(pts, fill=c)
    for (sx, sy, sr) in [(0.58, 0.18, 14), (0.86, 0.22, 11), (0.78, 0.12, 9)]:
        d.ellipse([x + int(w * sx) - sr, y + int(h * sy) - sr, x + int(w * sx) + sr, y + int(h * sy) + sr], fill=(150, 150, 150))
    d.rectangle([x + int(w * .60), y + h - 60, x + int(w * .88), y + h - 26], fill=(120, 110, 100))
    d.rectangle([x + int(w * .66), y + h - 52, x + int(w * .72), y + h - 26], fill=(60, 60, 60))

def scene_taipei(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y + h), (x + int(w * .3), y + int(h * .45)), (x + int(w * .6), y + h)], fill=(140, 170, 140))
    d.polygon([(x + int(w * .55), y + h), (x + int(w * .8), y + int(h * .55)), (x + w, y + h)], fill=(120, 155, 125))
    tx = x + int(w * .42)
    d.polygon([(tx, y + 8), (tx + 14, y + 26), (tx + 26, y + 26), (tx + 26, y + h - 26), (tx - 26, y + h - 26), (tx - 26, y + 26), (tx - 14, y + 26)], fill=(60, 70, 90))
    for i in range(4):
        yy = y + 40 + i * 18
        d.rectangle([tx - 20, yy, tx + 20, yy + 8], fill=GOLD)
    d.rectangle([x + int(w * .62), y + h - 44, x + int(w * .92), y + h - 26], fill=(250, 246, 238))
    d.rectangle([x + int(w * .62), y + h - 44, x + int(w * .92), y + h - 34], fill=(150, 60, 50))
    d.text((x + int(w * .66), y + h - 30), "VOTE", font=sans_b(11), fill=NAVY)

def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 42, 66))
    cx, cy = x + int(w * .2) + 13, y + int(h * .2) + 13
    for i in range(3):
        r = 26 - i * 6
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=2)
    d.line([cx, cy, x + int(w * .55), y + int(h * .15)], fill=GOLD, width=2)
    for (px, py) in [(0.55, 0.15), (0.68, 0.35), (0.8, 0.22), (0.6, 0.55), (0.85, 0.6)]:
        d.ellipse([x + int(w * px) - 5, y + int(h * py) - 5, x + int(w * px) + 5, y + int(h * py) + 5], fill=(240, 200, 90))
        d.ellipse([x + int(w * px) - 9, y + int(h * py) - 2, x + int(w * px) + 9, y + int(h * py) + 2], fill=(240, 200, 90))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(20, 30, 50))

def scene_melbourne(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + int(w * .78), y + 6, x + int(w * .78) + 22, y + 28], fill=(250, 220, 120))
    for i, bh in enumerate([0.55, 0.75, 0.45, 0.65, 0.5]):
        bx = x + int(w * (0.06 + i * 0.18)); bw = int(w * 0.13)
        d.rectangle([bx, y + h - int(h * bh) - 16, bx + bw, y + h - 16], fill=(70, 90, 120))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(110, 140, 110))

def scene_crete(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * .55), x + w, y + h], fill=SEA)
    for i in range(3):
        yy = y + int(h * (.62 + i * .12))
        d.arc([x + 6, yy, x + int(w * .5), yy + 12], 0, 180, fill=WHITE, width=2)
        d.arc([x + int(w * .5), yy, x + w - 6, yy + 12], 0, 180, fill=WHITE, width=2)
    bx = x + int(w * .3)
    d.polygon([(bx, y + int(h * .55)), (bx + 18, y + int(h * .2)), (bx + 36, y + int(h * .55))], fill=WHITE)
    d.polygon([(bx + 8, y + int(h * .5)), (bx + 52, y + int(h * .5)), (bx + 44, y + int(h * .62)), (bx + 16, y + int(h * .62))], fill=(150, 60, 50))

def scene_wedding(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 225, 200))
    d.rectangle([x + int(w * .1), y + int(h * .45), x + int(w * .9), y + h - 16], fill=(250, 246, 238))
    d.polygon([(x + int(w * .1), y + int(h * .45)), (x + int(w * .5), y + int(h * .18)), (x + int(w * .9), y + int(h * .45))], fill=(150, 60, 50))
    for i in range(4):
        d.ellipse([x + int(w * (.2 + i * .16)), y + int(h * .6), x + int(w * (.28 + i * .16)), y + int(h * .72)], fill=(250, 200, 120))
    d.ellipse([x + int(w * .62), y + 8, x + int(w * .62) + 26, y + 34], fill=(120, 120, 120))
    d.ellipse([x + int(w * .7), y + 20, x + int(w * .7) + 20, y + 40], fill=(150, 150, 150))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(180, 160, 120))

def scene_jerusalem(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 230, 200))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(200, 180, 140))
    d.rectangle([x + int(w * .1), y + int(h * .5), x + int(w * .9), y + h - 20], fill=(250, 240, 220))
    d.pieslice([x + int(w * .35), y + 8, x + int(w * .65), y + int(h * .5)], 180, 360, fill=GOLD)
    d.rectangle([x + int(w * .47), y + 2, x + int(w * .53), y + 14], fill=GOLD)
    wtop = y + int(h * .62); wbot = y + h - 20
    if wtop >= wbot: wtop = wbot - 6
    for i in range(3):
        d.rectangle([x + int(w * (.2 + i * .24)), wtop, x + int(w * (.28 + i * .24)), wbot], fill=(90, 90, 110))

def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for i, bh in enumerate([0.5, 0.7, 0.4, 0.6]):
        bx = x + int(w * (0.05 + i * 0.22)); bw = int(w * 0.16)
        d.rectangle([bx, y + h - int(h * bh) - 20, bx + bw, y + h - 20], fill=(70, 90, 120))
    d.polygon([(x, y + h - 20), (x + int(w * .3), y + h - 34), (x + int(w * .55), y + h - 14), (x + int(w * .8), y + h - 28), (x + w, y + h - 18), (x + w, y + h), (x, y + h)], fill=(150, 120, 90))
    d.line([x + int(w * .3), y + h - 34, x + int(w * .55), y + h - 14], fill=(60, 40, 30), width=2)

def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + int(w * .3), y + 6, x + int(w * .7), y + int(h * .5)], fill=(240, 120, 90))
    d.ellipse([x + int(w * .38), y + 12, x + int(w * .5), y + int(h * .32)], fill=(250, 200, 180))
    d.line([x + int(w * .5), y + int(h * .5), x + int(w * .5), y + h - 20], fill=(60, 60, 60), width=2)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(110, 130, 110))
    for i in range(4):
        d.ellipse([x + int(w * (.08 + i * .22)), y + h - 34, x + int(w * (.16 + i * .22)), y + h - 22], fill=(250, 220, 120))

def scene_falklands(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * .6), x + w, y + h], fill=SEA)
    d.rectangle([x + int(w * .55), y + int(h * .15), x + int(w * .58), y + int(h * .6)], fill=(60, 60, 60))
    d.rectangle([x + int(w * .62), y + int(h * .3), x + int(w * .64), y + int(h * .6)], fill=(60, 60, 60))
    d.rectangle([x + int(w * .5), y + int(h * .12), x + int(w * .7), y + int(h * .2)], fill=(90, 90, 90))
    d.polygon([(x + int(w * .1), y + int(h * .62)), (x + int(w * .25), y + int(h * .45)), (x + int(w * .4), y + int(h * .62))], fill=(250, 246, 238))
    d.rectangle([x + int(w * .12), y + int(h * .62), x + int(w * .38), y + int(h * .72)], fill=(150, 60, 50))

def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 60))
    cx = x + int(w * .5); cy = y + int(h * .42)
    d.ellipse([cx - 26, cy - 22, cx + 26, cy + 22], fill=GOLD)
    d.polygon([(cx - 26, cy - 10), (cx - 44, cy - 26), (cx - 40, cy + 2), (cx - 24, cy + 4)], fill=GOLD)
    d.polygon([(cx + 26, cy - 10), (cx + 44, cy - 26), (cx + 40, cy + 2), (cx + 24, cy + 4)], fill=GOLD)
    d.rectangle([cx - 6, cy + 20, cx + 6, cy + 34], fill=GOLD)
    d.rectangle([cx - 16, cy + 34, cx + 16, cy + 40], fill=GOLD)
    d.ellipse([x + int(w * .12), y + int(h * .62), x + int(w * .12) + 26, y + int(h * .62) + 26], fill=WHITE)
    d.ellipse([x + int(w * .72), y + int(h * .66), x + int(w * .72) + 22, y + int(h * .66) + 22], fill=WHITE)

SCENES = {"blast": scene_blast, "taipei": scene_taipei, "drones": scene_drones,
 "melbourne": scene_melbourne, "crete": scene_crete, "wedding": scene_wedding,
 "jerusalem": scene_jerusalem, "quake": scene_quake, "parade": scene_parade,
 "falklands": scene_falklands, "trophy": scene_trophy}

# ---------- card drawing ----------
def draw_hero(d, c, x, y, w, h):
    n, tag, kicker, region, head, body, why, tsrc, pl, scene = c
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    sw = 330
    SCENES[scene](d, x + w - sw, y, sw, h)
    tx = x + 14; tw = w - sw - 28
    badge(d, tx, y + 10, n)
    f_tag = sans_b(10)
    d.text((tx + 28, y + 13), tag, font=f_tag, fill=CRIMSON)
    d.text((tx, y + 34), kicker, font=sans_b(9), fill=GREY)
    f, ls = fit(head, serif_b, [30, 28, 26], tw, 2)
    yy = y + 48
    for ln in ls:
        d.text((tx, yy), ln, font=f, fill=INK); yy += f.size + 3
    f2, ls2 = fit(body, sans, [12, 11], tw, 2)
    for ln in ls2:
        d.text((tx, yy), ln, font=f2, fill=INK); yy += f2.size + 3
    yy += 2
    f3, ls3 = fit("WHY IT MATTERS: " + why, sans, [11, 10], tw, 2)
    for ln in ls3:
        d.text((tx, yy), ln, font=f3, fill=GREY); yy += f3.size + 2
    yy = y + h - 22
    d.text((tx, yy), tsrc, font=sans(9), fill=GREY)
    pill(d, tx + tw - 86, yy - 2, pl, PILL_FILL[pl])

def draw_lead(d, c, x, y, w, h):
    n, tag, kicker, region, head, body, why, tsrc, pl, scene = c
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    sw = 132
    SCENES[scene](d, x + w - sw, y, sw, h)
    tx = x + 12; tw = w - sw - 24
    badge(d, tx, y + 8, n)
    d.text((tx + 26, y + 11), tag, font=sans_b(9), fill=CRIMSON)
    d.text((tx, y + 30), kicker, font=sans_b(8), fill=GREY)
    f, ls = fit(head, serif_b, [17, 16, 15], tw, 2)
    yy = y + 43
    for ln in ls:
        d.text((tx, yy), ln, font=f, fill=INK); yy += f.size + 2
    f2, ls2 = fit(body, sans, [10, 9], tw, 2)
    for ln in ls2:
        d.text((tx, yy), ln, font=f2, fill=INK); yy += f2.size + 2
    yy = y + h - 18
    sf = sans(8)
    src = tsrc
    while sf.getlength(src) > tw - 82 and len(src) > 4:
        src = src[:-2]
    if src != tsrc: src = src.rstrip() + "\u2026"
    d.text((tx, yy), src, font=sf, fill=GREY)
    pill(d, tx + tw - 78, yy - 3, pl, PILL_FILL[pl])

def draw_small(d, c, x, y, w, h):
    n, tag, kicker, region, head, body, why, tsrc, pl, scene = c
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    sh = 42
    SCENES[scene](d, x, y, w, sh)
    tx = x + 9; tw = w - 18
    badge(d, tx, y + sh + 6, n, r=9)
    d.text((tx + 22, y + sh + 8), tag, font=sans_b(8), fill=CRIMSON)
    d.text((tx, y + sh + 24), kicker, font=sans_b(7), fill=GREY)
    f, ls = fit(head, serif_b, [13, 12], tw, 2)
    yy = y + sh + 36
    for ln in ls:
        d.text((tx, yy), ln, font=f, fill=INK); yy += f.size + 2
    f2, ls2 = fit(body, sans, [9, 8], tw, 2)
    for ln in ls2:
        d.text((tx, yy), ln, font=f2, fill=INK); yy += f2.size + 1
    yy = y + h - 15
    sf = sans(7)
    src = tsrc
    while sf.getlength(src) > tw - 70 and len(src) > 4:
        src = src[:-2]
    if src != tsrc: src = src.rstrip() + "\u2026"
    d.text((tx, yy), src, font=sf, fill=GREY)
    pill(d, x + w - 66, yy - 3, pl, PILL_FILL[pl])

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244), outline=LINE, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=sans_b(10), fill=NAVY)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 52
    d.rectangle([mx, my, mx + mw, my + mh], fill=(214, 228, 240))
    # rough continents
    d.polygon([(mx + mw * .16, my + mh * .18), (mx + mw * .34, my + mh * .12), (mx + mw * .42, my + mh * .30), (mx + mw * .30, my + mh * .42), (mx + mw * .14, my + mh * .38)], fill=(190, 200, 170))
    d.polygon([(mx + mw * .44, my + mh * .10), (mx + mw * .62, my + mh * .08), (mx + mw * .66, my + mh * .34), (mx + mw * .52, my + mh * .44), (mx + mw * .44, my + mh * .30)], fill=(190, 200, 170))
    d.polygon([(mx + mw * .68, my + mh * .30), (mx + mw * .80, my + mh * .28), (mx + mw * .86, my + mh * .45), (mx + mw * .78, my + mh * .55), (mx + mw * .68, my + mh * .48)], fill=(190, 200, 170))
    d.polygon([(mx + mw * .05, my + mh * .55), (mx + mw * .16, my + mh * .52), (mx + mw * .22, my + mh * .72), (mx + mw * .12, my + mh * .88), (mx + mw * .05, my + mh * .72)], fill=(190, 200, 170))
    for (n, name, lon, lat) in MAP_PINS:
        px = mx + int((lon + 180) / 360 * mw); py = my + int((90 - lat) / 180 * mh)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=CRIMSON, outline=WHITE, width=1)
        f = sans_b(8); t = str(n)
        d.text((px - f.getlength(t) / 2, py - 5), t, font=f, fill=WHITE)
    leg = "1 Kunar \u00b7 2 Taipei \u00b7 3 Moscow \u00b7 4 Melbourne \u00b7 5 Crete \u00b7 6 Moe Bye \u00b7 7 Jerusalem \u00b7 8 LA \u00b7 9 NY \u00b7 10 Falklands \u00b7 11 Montevideo"
    ls = wrap(leg, sans(8), w - 16)
    yy = y + h - 26
    for ln in ls[:2]:
        d.text((x + 8, yy), ln, font=sans(8), fill=GREY); yy += 11

# ---------- render ----------
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # utility bar
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((12, 6), "THE WORLD IN ONE DAY", font=sans_b(11), fill=WHITE)
    rt = "35 STORIES \u00b7 11 REGIONS \u00b7 11 DRAWN SCENES \u00b7 ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026"
    d.text((W - 12 - sans(10).getlength(rt), 6), rt, font=sans(10), fill=GOLD)
    # masthead
    f = serif_b(58)
    t = "Saturday 28 November 2026"
    d.text(((W - f.getlength(t)) / 2, 30), t, font=f, fill=INK)
    # deck
    f = serif_i(19)
    t = "A blast beside an Afghan school kills 10, Taiwan votes, Russia claims 1,246 drones downed"
    d.text(((W - f.getlength(t)) / 2, 92), t, font=f, fill=CRIMSON)
    # UTC strip
    y = 118
    d.text((12, y + 5), "SATURDAY IN UTC", font=sans_b(10), fill=NAVY)
    parts = []
    for (tm, lab) in UTC:
        parts.append((tm, lab))
    x = 150
    for (tm, lab) in parts:
        d.text((x, y + 5), tm, font=sans_b(10), fill=CRIMSON)
        x += sans_b(10).getlength(tm) + 4
        d.text((x, y + 5), lab, font=sans(10), fill=INK)
        x += sans(10).getlength(lab) + 14
        if lab != parts[-1][1]:
            d.text((x, y + 5), "\u00b7", font=sans(10), fill=GREY); x += 14
    # KPI strip
    y = 142
    cw = (W - 24) / 6
    for i, (num, lab) in enumerate(KPI):
        cx = 12 + i * cw
        d.rectangle([cx + 2, y + 2, cx + cw - 2, y + 40], fill=WHITE, outline=LINE, width=1)
        f1 = sans_b(20)
        d.text((cx + cw / 2 - f1.getlength(num) / 2, y + 4), num, font=f1, fill=NAVY)
        f2 = sans_b(8)
        d.text((cx + cw / 2 - f2.getlength(lab) / 2, y + 27), lab, font=f2, fill=GREY)
    # region bar
    y = 184
    segs = "  \u00b7  ".join("%s %d" % (k.upper(), v) for k, v in REGION_CANON.items())
    f = sans_b(9)
    d.text(((W - f.getlength(segs)) / 2, y + 5), segs, font=f, fill=GREY)
    # hero
    draw_hero(d, CARDS[0], 12, 206, W - 24, 180)
    # leads row (Taiwan + Russia)
    lw = (W - 24 - 12) / 2
    draw_lead(d, CARDS[1], 12, 386, lw, 142)
    draw_lead(d, CARDS[2], 12 + lw + 12, 386, lw, 142)
    # rows 2-3
    sw = (W - 24 - 3 * 10) / 4
    for i in range(4):
        draw_small(d, CARDS[3 + i], 12 + i * (sw + 10), 528, sw, 142)
    for i in range(4):
        draw_small(d, CARDS[7 + i], 12 + i * (sw + 10), 670, sw, 142)
    # briefs + map
    y = 812
    d.text((12, y + 2), "ALSO ON SATURDAY 28 NOVEMBER", font=sans_b(12), fill=NAVY)
    d.text((12 + sans_b(12).getlength("ALSO ON SATURDAY 28 NOVEMBER") + 8, y + 3),
           "24 more stories, each its source", font=sans_i(11) if False else sans(11), fill=GREY)
    colw = 326
    for j, b in enumerate(BRIEFS):
        col = 0 if j < 12 else 1
        row = j if j < 12 else j - 12
        bx = 12 + col * (colw + 12)
        by = y + 18 + row * 10.5
        txt = "%d %s (%s)" % (b[0], b[1], b[2])
        f = sans(10)
        if f.getlength(txt) > colw:
            f = sans(9)
        d.text((bx, by), txt, font=f, fill=INK)
    draw_map(d, 688, y, W - 12 - 688, 148)
    # DATE CHECK
    y = 960
    d.rectangle([12, y, W - 12, y + 42], outline=RED, width=2)
    dc = ("DATE CHECK \u2014 Other days' news, left out: Uganda Ebola trial (Fri 27) \u00b7 Black Friday (Fri 27) \u00b7 "
          "US bank failure (Fri 27) \u00b7 Nizhyn strike (Fri 27) \u00b7 Kenya cult verdict (Fri 27) \u00b7 German budget (Fri 27) \u00b7 "
          "MSF Gaza strike (Fri 27) \u00b7 Pacific Archer (Thu 26) \u00b7 COP31 collapse (Sun 22). "
          "Not yet happened: Spain votes (Sun 29).")
    ls = wrap(dc, sans(10), W - 24 - 20)
    yy = y + 4
    for ln in ls[:2]:
        d.text((22, yy), ln, font=sans(10), fill=INK); yy += 13
    # footer
    ft = ("OFFICIAL an authority's word \u00b7 CONFIRMED 2+ outlets \u00b7 REPORTED witnesses or one outlet \u00b7 "
          "CLAIM one side, unverified \u00b7 \u2248 approx. time \u00b7 All 35 stories: Sat 28 Nov 2026, UTC. Drawn scenes, not photos.")
    f = sans(8)
    d.text(((W - f.getlength(ft)) / 2, 1006), ft, font=f, fill=GREY)
    return img

def main():
    assert len(CARDS) == 11 and len(BRIEFS) == 24
    cnt = {}
    for c in CARDS: cnt[c[3]] = cnt.get(c[3], 0) + 1
    for b in BRIEFS: cnt[b[3]] = cnt.get(b[3], 0) + 1
    assert cnt == REGION_CANON, cnt
    assert sum(cnt.values()) == 35
    img = render()
    img.save("entry.png")
    img.resize((300, 300)).save("preview_300.png")
    print("saved entry.png", img.size)

if __name__ == "__main__":
    main()
