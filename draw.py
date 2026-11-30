#!/usr/bin/env python3
"""News-image entry: Sunday 29 November 2026 front page.

Draws a dense newspaper front page (1024x1024) from the story list below
and writes entry.png next to this script. Run on a full machine only;
the graded program is main.py, which copies entry.png to the output dir
with the standard library. All fonts are vendored in fonts/.
"""
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover - build machine always has PIL
    print("PIL is required to draw the entry (build machine only).",
          file=sys.stderr)
    raise SystemExit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 242, 230)
INK = (20, 20, 20)
RED = (163, 22, 33)
NAVY = (14, 26, 46)
GREY = (90, 88, 80)
RULE = (60, 58, 50)
LIGHT = (238, 232, 214)
SEA = (170, 200, 222)
LAND = (219, 196, 143)

REGION_COLORS = {
    "W EUROPE": (31, 78, 121),
    "E EUROPE": (91, 141, 178),
    "MIDDLE EAST": (176, 90, 30),
    "S ASIA": (123, 75, 168),
    "E ASIA": (196, 141, 26),
    "SE ASIA": (0, 131, 143),
    "N AMERICA": (183, 28, 28),
    "S AMERICA": (109, 76, 65),
    "AFRICA": (46, 125, 50),
    "OCEANIA": (0, 105, 92),
    "WORLD": (51, 51, 51),
}


def font(name, size):
    """Bundled font first; PIL default only as a last resort."""
    path = os.path.join(HERE, "fonts", name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)     # noqa: E731
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)    # noqa: E731
SANS = lambda s: font("LiberationSans-Regular.ttf", s)       # noqa: E731
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)        # noqa: E731


def wrap(text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = int(fnt.size * 1.18)
    for i, line in enumerate(lines):
        if align == "center":
            d.text((x - fnt.getlength(line) / 2, y + i * leading), line,
                   font=fnt, fill=fill)
        else:
            d.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def rule(d, x0, x1, y, w=1):
    d.line([(x0, y), (x1, y)], fill=RULE, width=w)


# ---------------------------------------------------------------- stories
# n, region, field, headline, deck, source label, source outlets, art key
LEADS = [
    (1, "W EUROPE", "Politics",
     "Spain swings right: PP and Vox win 185-seat majority",
     "S\u00e1nchez concedes after eight years; Vox enters national "
     "government for the first time since Franco.",
     "CONFIRMED", "GUARDIAN, BBC, CBS", "spain"),
    (2, "MIDDLE EAST", "Conflict",
     "Two tankers hit mines in the Strait of Hormuz",
     "US forces destroy an Iranian sea drone laying mines and stop a "
     "ship breaching the blockade.",
     "CONFIRMED", "MIDDLE EAST EYE, CBS, CENTCOM", "hormuz"),
    (3, "E EUROPE", "Conflict",
     "Russia says 1,017 Ukrainian drones downed in a night",
     "542 aimed at Moscow, 105 stopped on approach; 140 Russian drones "
     "hit Ukraine, 101 downed.",
     "CLAIM", "RUSSIAN DEFENCE MINISTRY, AP", "ukraine"),
]

MIDS = [
    (4, "SE ASIA", "Justice",
     "Duterte's drug-war trial opens at the ICC",
     "Ex-president faces ICC charges.",
     "CONFIRMED", "BBC, GUARDIAN", "court"),
    (5, "E EUROPE", "Diplomacy",
     "Zelenskyy offers front-line ceasefire",
     "Kyiv calls a pause its big compromise.",
     "OFFICIAL", "ZELENSKYY, AP", "dove"),
    (6, "S ASIA", "Conflict",
     "Pakistan sends troops to Saudi Arabia",
     "First deployment under August pact.",
     "CONFIRMED", "PBS, BBC, SCMP", "plane"),
    (7, "MIDDLE EAST", "Diplomacy",
     "Israel approves pilot Gaza force",
     "First step of the US Gaza plan.",
     "CONFIRMED", "FRANCE 24, LE MONDE", "flag"),
    (8, "SE ASIA", "Conflict",
     "Myanmar airstrikes kill 60+, a wedding hit",
     "Wedding, market and school hit.",
     "REPORTED", "AL JAZEERA, GUARDIAN", "burst"),
    (9, "AFRICA", "Health",
     "Ebola deaths pass 6,000 in DR Congo",
     "6,025 dead in the worst outbreak.",
     "OFFICIAL", "WHO", "virus"),
    (10, "N AMERICA", "Business",
     "Tesla and SpaceX in $3.4tn merger talks",
     "Could be agreed by year-end.",
     "REPORTED", "WALL STREET JOURNAL", "rocket"),
    (11, "S ASIA", "Disaster",
     "Blast at Afghan school kills 10 pupils",
     "110 wounded in the blast.",
     "CONFIRMED", "GUARDIAN, AP", "school"),
    (12, "E ASIA", "Politics",
     "Taiwan's DPP gains; voters end nuclear-free rule",
     "DPP nearly doubles local areas.",
     "CONFIRMED", "GUARDIAN, BBC, PBS", "ballot"),
    (13, "E ASIA", "Space",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "Undocked 15:42 UTC; landed 21:21 UTC.",
     "CONFIRMED", "CMSA, REUTERS", "capsule"),
]

# n, region, field, one-line brief, source
BRIEFS = [
    (14, "E ASIA", "Diplomacy", "Kim to make state visit to China, Beijing says", "BEIJING"),
    (15, "E ASIA", "Cyber", "Binance hack blamed on N. Korea, $6.3bn", "YONHAP, CNBC"),
    (16, "N AMERICA", "Economy", "Regulators seize United Fidelity Bank", "GUARDIAN, CNN"),
    (17, "E EUROPE", "Politics", "Tens of thousands rally in Tbilisi", "TAGESSCHAU"),
    (18, "MIDDLE EAST", "Energy", "OPEC+ set to hold oil output steady", "THE NATIONAL"),
    (19, "MIDDLE EAST", "Energy", "Qatar LNG flows still short", "BBC"),
    (20, "W EUROPE", "Economy", "S&P cuts France's outlook to negative", "FRANCE 24"),
    (21, "WORLD", "Health", "Measles deaths at historic low, WHO says", "AFRICANEWS"),
    (22, "AFRICA", "Health", "Newborn survives Ebola in DR Congo", "SKY"),
    (23, "S ASIA", "Politics", "Two dead in Bangladesh clashes", "THE HINDU"),
    (24, "AFRICA", "Conflict", "Drone attacks kill 14 civilians in Sudan", "THE HINDU"),
    (25, "E EUROPE", "Migration", "2,000 migrants reach Crete in a day", "BBC"),
    (26, "AFRICA", "Health", "Uganda starts mRNA Ebola vaccine trial", "AL JAZEERA"),
    (27, "E ASIA", "Politics", "China: reunification \u2018cannot be stopped\u2019", "AL JAZEERA"),
    (28, "AFRICA", "Business", "Dangote refinery plans ~$47bn listing", "CNBC"),
    (29, "E ASIA", "Society", "Japan births rise for first time in 11 years", "JAPAN TIMES"),
    (30, "AFRICA", "Conflict", "Russian corvette hit in Benghazi", "AFRICANEWS"),
    (31, "OCEANIA", "Politics", "Coalition wins Victoria election", "GUARDIAN"),
    (32, "E EUROPE", "Politics", "Albania protests turn violent; 30 injured", "EURONEWS"),
    (33, "S AMERICA", "Justice", "Tribunal rejects Argentina Falklands bid", "BBC"),
    (34, "W EUROPE", "Technology", "Belgium orders Google to halt AI data centre", "BBC"),
    (35, "W EUROPE", "Sport", "Italy win 4th straight Davis Cup", "SKY"),
    (36, "W EUROPE", "Sport", "France win rugby Nations title 40-34", "RFI"),
    (37, "N AMERICA", "Culture", "Beach Boys co-founder Mike Love dies at 85", "BBC"),
    (38, "WORLD", "Science", "Webb finds near-pristine galaxy from 13bn years ago", "PHYS.ORG"),
    (39, "S AMERICA", "Climate", "El Ni\u00f1o floods hit Peru and Ecuador", "GUARDIAN"),
    (40, "W EUROPE", "Politics", "Swiss vote to ease arms exports", "BBC"),
]

TIMELINE = [
    ("06:30", "Russia says 1,017 drones downed overnight"),
    ("15:42", "Shenzhou-23 undocks from China's station"),
    ("17:50", "College Board probes possible AI hack"),
    ("20:40", "S\u00e1nchez concedes Spain election"),
    ("21:21", "Shenzhou-23 lands in Inner Mongolia"),
]

NUMBERS = [
    ("1,017", "drones Russia says it downed"),
    ("185", "seats for Spain's right majority"),
    ("6,025", "Ebola deaths in DR Congo"),
    ("60+", "killed in Myanmar airstrikes"),
    ("$3.4tn", "Tesla\u2013SpaceX merger talks"),
    ("+1.6%", "S&P 500 on Friday"),
]

REGION_COUNTS = [
    ("W EUROPE", 6), ("E EUROPE", 5), ("MIDDLE EAST", 4), ("S ASIA", 3),
    ("E ASIA", 6), ("SE ASIA", 2), ("N AMERICA", 3), ("S AMERICA", 2),
    ("AFRICA", 6), ("OCEANIA", 1), ("WORLD", 2),
]

# map pins: story number -> (lon, lat)
PINS = {
    1: (-3.7, 40.4), 2: (56.0, 26.5), 3: (30.5, 50.4), 4: (4.3, 52.0),
    6: (39.2, 21.5), 7: (34.5, 31.5), 8: (96.0, 21.0),
    9: (25.0, -2.0), 11: (69.2, 34.5), 12: (121.0, 25.0), 13: (100.0, 42.0),
}

DATE_CHECK_OUT = (
    "the 1,246 drones downed (28 Nov) \u00b7 Taiwan votes under jets "
    "(28 Nov) \u00b7 cult leader guilty of 123 deaths (28 Nov) \u00b7 LA "
    "M5.0 quake (28 Nov) \u00b7 UK welfare hack confirmed (28 Nov) \u00b7 "
    "Iran rial at 3m/$ (28 Nov) \u00b7 Black Friday $13.1bn sales (28 Nov) "
    "\u00b7 MSF staff killed in Gaza (27 Nov, reported 28 Nov)"
)
DATE_CHECK_NOT_YET = (
    "Spain's government confirmation (next month) \u00b7 Tesla's shareholder "
    "meeting (3 Dec) \u00b7 Europe's \u20ac10bn human spaceflight vote "
    "(this week)"
)
HOW_SURE = (
    "HOW SURE: CONFIRMED = 2+ outlets \u00b7 OFFICIAL = on the record "
    "\u00b7 REPORTED = one outlet \u00b7 CLAIM = one side's account"
)


# ---------------------------------------------------------------- art
def tag(d, x, y, text, fnt, fill, bg=None):
    if bg is not None:
        w = fnt.getlength(text) + 8
        d.rounded_rectangle([x, y, x + w, y + fnt.size + 6], radius=2, fill=bg)
        d.text((x + 4, y + 3), text, font=fnt, fill=fill)
        return w
    d.text((x, y), text, font=fnt, fill=fill)
    return fnt.getlength(text)


def lead_art(d, key, x, y, w, h):
    """Flat vector panel for a lead story."""
    if key == "spain":
        d.rectangle([x, y, x + w, y + h], fill=(178, 34, 34))
        d.rectangle([x, y, x + w, y + 38], fill=(31, 78, 121))
        d.text((x + 10, y + 8), "SPAIN VOTES", font=SANS_B(13), fill=(255, 255, 255))
        base = y + h - 12
        bars = [("PP", 133, (255, 255, 255)), ("PSOE", 115, (240, 200, 120)),
                ("VOX", 52, (120, 200, 120))]
        bw = (w - 40) // 3
        for i, (name, seats, col) in enumerate(bars):
            bh = int((seats / 133.0) * (h - 62))
            bx = x + 16 + i * bw
            d.rectangle([bx, base - bh, bx + bw - 12, base], fill=col)
            d.text((bx, base - bh - 16), str(seats), font=SANS_B(13), fill=(255, 255, 255))
            d.text((bx, base + 2), name, font=SANS_B(10), fill=(255, 255, 255))
        d.text((x + w - 92, y + 8), "185 SEATS", font=SANS_B(13), fill=(255, 255, 255))
    elif key == "hormuz":
        d.rectangle([x, y, x + w, y + h], fill=NAVY)
        d.polygon([(x + 30, y + h), (x + 110, y + 20), (x + 190, y + 55),
                   (x + 260, y + 25), (x + w, y + 60), (x + w, y + h)],
                  fill=(46, 92, 130))
        d.rectangle([x + 60, y + 78, x + 150, y + 96], fill=(220, 220, 220))
        d.rectangle([x + 60, y + 70, x + 150, y + 78], fill=(240, 240, 240))
        d.rectangle([x + 100, y + 58, x + 112, y + 70], fill=(200, 200, 200))
        d.rectangle([x + 180, y + 92, x + 260, y + 108], fill=(180, 180, 180))
        for mx, my in [(170, 86), (200, 70), (235, 98), (275, 78)]:
            d.ellipse([x + mx - 4, y + my - 4, x + mx + 4, y + my + 4],
                      fill=(255, 200, 0), outline=(163, 22, 33), width=2)
        d.text((x + 10, y + 8), "STRAIT OF HORMUZ", font=SANS_B(13), fill=(255, 255, 255))
        d.text((x + 10, y + h - 26), "2 TANKERS HIT", font=SANS_B(14), fill=(255, 200, 0))
    elif key == "ukraine":
        d.rectangle([x, y, x + w, y + h], fill=(10, 14, 32))
        for dx, dy in [(30, 30), (90, 55), (150, 25), (210, 60), (260, 35),
                       (60, 85), (180, 90), (240, 100)]:
            d.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=(255, 255, 255))
        d.arc([x + 40, y + 20, x + 280, y + 130], 200, 340, fill=(255, 200, 0), width=2)
        d.arc([x + 90, y + 30, x + 300, y + 140], 200, 340, fill=(255, 120, 60), width=2)
        for bx in range(0, w, 34):
            bh = 18 + ((bx * 7) % 26)
            d.rectangle([x + bx + 4, y + h - bh, x + bx + 28, y + h], fill=(30, 34, 52))
        d.text((x + 10, y + 8), "NIGHT OVER RUSSIA", font=SANS_B(13), fill=(255, 255, 255))
        d.text((x + 10, y + h - 26), "1,017 DOWNED", font=SANS_B(14), fill=(255, 200, 0))


def mid_icon(d, key, x, y, w, h):
    """Small flat icon panel for a mid story."""
    bg = {"court": (31, 78, 121), "dove": (91, 141, 178), "plane": (46, 92, 130),
          "flag": (176, 90, 30), "burst": (163, 22, 33), "virus": (46, 125, 50),
          "rocket": NAVY, "school": (123, 75, 168), "ballot": (196, 141, 26),
          "capsule": (0, 105, 92)}[key]
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    white = (255, 255, 255)
    if key == "court":
        d.polygon([(cx - 26, cy - 2), (cx, cy - 16), (cx + 26, cy - 2)], fill=white)
        for i in range(-2, 3):
            d.rectangle([cx + i * 11 - 2, cy + 2, cx + i * 11 + 2, cy + 14], fill=white)
        d.rectangle([cx - 30, cy + 14, cx + 30, cy + 18], fill=white)
    elif key == "dove":
        d.ellipse([cx - 18, cy - 8, cx + 14, cy + 8], fill=white)
        d.polygon([(cx + 8, cy - 6), (cx + 26, cy - 16), (cx + 22, cy + 2)], fill=white)
        d.polygon([(cx - 6, cy - 8), (cx + 2, cy - 20), (cx + 10, cy - 8)], fill=white)
        d.ellipse([cx + 10, cy - 6, cx + 14, cy - 2], fill=bg)
    elif key == "plane":
        d.polygon([(cx - 26, cy + 2), (cx + 24, cy - 10), (cx + 28, cy - 4),
                   (cx + 6, cy + 4), (cx + 2, cy + 12), (cx - 4, cy + 4)], fill=white)
        d.polygon([(cx - 6, cy - 2), (cx - 20, cy - 14), (cx - 16, cy + 0)], fill=white)
    elif key == "flag":
        d.rectangle([cx - 16, cy - 16, cx - 13, cy + 16], fill=white)
        d.polygon([(cx - 13, cy - 16), (cx + 20, cy - 10), (cx - 13, cy - 4)], fill=(255, 200, 0))
    elif key == "burst":
        pts = []
        for i in range(12):
            ang = i * 30
            r = 20 if i % 2 == 0 else 9
            import math
            pts.append((cx + r * math.cos(math.radians(ang)),
                        cy + r * math.sin(math.radians(ang))))
        d.polygon(pts, fill=(255, 200, 0))
    elif key == "virus":
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=white)
        for i in range(8):
            import math
            a = math.radians(i * 45)
            d.line([(cx + 11 * math.cos(a), cy + 11 * math.sin(a)),
                    (cx + 17 * math.cos(a), cy + 17 * math.sin(a))],
                   fill=white, width=3)
    elif key == "rocket":
        d.polygon([(cx, cy - 18), (cx + 8, cy + 2), (cx + 4, cy + 10),
                   (cx - 4, cy + 10), (cx - 8, cy + 2)], fill=white)
        d.ellipse([cx - 3, cy - 2, cx + 3, cy + 4], fill=bg)
        d.polygon([(cx - 3, cy + 12), (cx, cy + 20), (cx + 3, cy + 12)], fill=(255, 200, 0))
        d.ellipse([cx - 22, cy - 14, cx - 19, cy - 11], fill=white)
        d.ellipse([cx + 18, cy + 8, cx + 21, cy + 11], fill=white)
    elif key == "school":
        d.polygon([(cx - 22, cy + 2), (cx, cy - 14), (cx + 22, cy + 2)], fill=white)
        d.rectangle([cx - 18, cy + 2, cx + 18, cy + 16], fill=white)
        d.rectangle([cx - 4, cy + 6, cx + 4, cy + 16], fill=bg)
    elif key == "ballot":
        d.rectangle([cx - 18, cy - 2, cx + 18, cy + 16], fill=white)
        d.rectangle([cx - 12, cy - 6, cx + 12, cy - 2], fill=white)
        d.line([(cx - 8, cy - 16), (cx - 2, cy - 8), (cx + 10, cy - 20)],
               fill=white, width=3)
    elif key == "capsule":
        d.arc([cx - 22, cy - 18, cx + 22, cy + 2], 180, 360, fill=white, width=3)
        d.line([(cx - 22, cy - 8), (cx - 12, cy + 4)], fill=white, width=3)
        d.line([(cx + 22, cy - 8), (cx + 12, cy + 4)], fill=white, width=3)
        d.rounded_rectangle([cx - 12, cy + 2, cx + 12, cy + 16], radius=5, fill=white)


# ---------------------------------------------------------------- map
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    # Simplified continents (equirectangular, lon -180..180, lat -60..85).
    def px(lon, lat):
        return (x + (lon + 180.0) / 360.0 * w,
                y + (85.0 - lat) / 145.0 * h)
    land_polys = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 68), (-80, 62), (-60, 55),
         (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16),
         (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-150, 60),
         (-165, 60)],
        [(-80, 10), (-60, 5), (-50, 0), (-40, -8), (-35, -20), (-40, -33),
         (-50, -28), (-58, -38), (-65, -50), (-70, -55), (-73, -40),
         (-75, -20), (-80, -5)],
        [(-10, 36), (-10, 44), (-2, 48), (5, 53), (10, 58), (20, 62),
         (30, 70), (40, 68), (40, 55), (30, 45), (20, 40), (10, 38),
         (0, 36)],
        [(-18, 35), (-10, 32), (0, 36), (10, 37), (20, 33), (32, 31),
         (35, 28), (43, 12), (50, 10), (48, -5), (40, -15), (35, -25),
         (28, -33), (20, -35), (15, -28), (12, -18), (8, 4), (-8, 5),
         (-16, 12), (-18, 20)],
        [(40, 70), (60, 70), (80, 73), (100, 75), (130, 72), (160, 68),
         (180, 65), (180, 60), (160, 55), (140, 45), (130, 40), (120, 35),
         (110, 20), (100, 8), (95, 15), (90, 22), (80, 15), (75, 8),
         (68, 22), (60, 25), (55, 26), (48, 30), (43, 38), (40, 55)],
        [(113, -22), (125, -15), (135, -12), (145, -11), (150, -20),
         (153, -27), (150, -37), (140, -38), (130, -32), (120, -34),
         (114, -30), (113, -25)],
    ]
    for poly in land_polys:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=(140, 125, 90))
    # Numbered pins, de-collided so none overlap: push overlapping pins
    # apart in deterministic order, with a leader line back to the true
    # location when a pin had to move.
    pts = {n: px(lon, lat) for n, (lon, lat) in sorted(PINS.items())}
    for _ in range(8):
        moved = False
        for a in sorted(pts):
            for b in sorted(pts):
                if b <= a:
                    continue
                ax, ay = pts[a]
                bx, by = pts[b]
                dx, dy = bx - ax, by - ay
                dist = (dx * dx + dy * dy) ** 0.5
                if 0 < dist < 21:
                    push = (21 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    pts[a] = (ax - ux * push, ay - uy * push)
                    pts[b] = (bx + ux * push, by + uy * push)
                    moved = True
        if not moved:
            break
    for n in sorted(pts):
        tx, ty = px(*PINS[n])
        px_, py_ = pts[n]
        px_ = min(max(px_, x + 10), x + w - 10)
        py_ = min(max(py_, y + 10), y + h - 10)
        if abs(px_ - tx) > 2 or abs(py_ - ty) > 2:
            d.line([(tx, ty), (px_, py_)], fill=(90, 80, 60), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(90, 80, 60))
        d.ellipse([px_ - 9, py_ - 9, px_ + 9, py_ + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = SANS_B(10)
        t = str(n)
        d.text((px_ - f.getlength(t) / 2, py_ - 6), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24
    rx = W - mx

    # --- top strip
    d.text((mx, 10), "THE WORLD ON ONE PAGE", font=SANS_B(13), fill=RED)
    audit = "40 STORIES \u00b7 11 REGIONS \u00b7 18 FIELDS \u00b7 EVERY ONE FROM THIS SUNDAY"
    d.text((rx - SANS_B(12).getlength(audit), 11), audit, font=SANS_B(12), fill=INK)
    rule(d, mx, rx, 32, 2)

    # --- masthead
    mast = "Sunday 29 November 2026"
    mf = SERIF_B(52)
    d.text(((W - mf.getlength(mast)) / 2, 38), mast, font=mf, fill=INK)
    sub = ("Spain swings right \u00b7 Two tankers hit mines in Hormuz "
           "\u00b7 1,017 drones downed over Russia")
    sf = SERIF_I(17)
    d.text(((W - sf.getlength(sub)) / 2, 96), sub, font=sf, fill=RED)
    rule(d, mx, rx, 120, 2)

    # --- UTC timeline
    d.text((mx, 128), "THE DAY IN UTC", font=SANS_B(11), fill=RED)
    colw = (W - 2 * mx - 130) / 5
    for i, (t, ev) in enumerate(TIMELINE):
        ex = mx + 130 + i * colw
        d.text((ex, 128), t, font=SANS_B(12), fill=RED)
        text_block(d, ex, 143, wrap(ev, SANS(10), colw - 8), SANS(10),
                   fill=INK, leading=12)
    rule(d, mx, rx, 168, 1)

    # --- numbers strip
    d.text((mx, 176), "THE DAY IN NUMBERS", font=SANS_B(11), fill=RED)
    colw = (W - 2 * mx - 160) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        nx = mx + 160 + i * colw
        d.text((nx, 176), num, font=SERIF_B(24), fill=INK)
        text_block(d, nx, 204, wrap(lab, SANS(9), colw - 6), SANS(9),
                   fill=GREY, leading=11)
    rule(d, mx, rx, 222, 2)

    # --- leads
    colw = 312
    gap = 20
    ly = 230
    art_h = 128
    for i, (n, region, field, head, deck, lab, src, key) in enumerate(LEADS):
        lx = mx + i * (colw + gap)
        lead_art(d, key, lx, ly, colw, art_h)
        ty = ly + art_h + 8
        d.ellipse([lx, ty, lx + 20, ty + 20], fill=RED)
        nf = SANS_B(12)
        d.text((lx + 10 - nf.getlength(str(n)) / 2, ty + 3), str(n),
               font=nf, fill=(255, 255, 255))
        rc = REGION_COLORS[region]
        tag(d, lx + 26, ty + 3, region + " \u00b7 " + field.upper(),
            SANS_B(10), rc)
        ty += 24
        hl = wrap(head, SERIF_B(21), colw)
        ty = text_block(d, lx, ty, hl, SERIF_B(21), fill=INK, leading=23)
        ty = text_block(d, lx, ty + 2,
                        wrap(deck, SANS(12), colw), SANS(12),
                        fill=(50, 48, 44), leading=14)
        d.text((lx, ty + 3), lab + " \u00b7 " + src, font=SANS_B(9), fill=GREY)
    rule(d, mx, rx, 482, 2)

    # --- mids: 2 rows of 5
    mcol = 187
    mgap = 10
    my = 488
    mrow_h = 118
    mart_h = 44
    for row in range(2):
        for col in range(5):
            idx = row * 5 + col
            n, region, field, head, deck, lab, src, key = MIDS[idx]
            cx0 = mx + col * (mcol + mgap)
            cy0 = my + row * mrow_h
            mid_icon(d, key, cx0, cy0, mcol, mart_h)
            ty = cy0 + mart_h + 4
            d.ellipse([cx0, ty, cx0 + 14, ty + 14], fill=RED)
            nf = SANS_B(9)
            d.text((cx0 + 7 - nf.getlength(str(n)) / 2, ty + 2), str(n),
                   font=nf, fill=(255, 255, 255))
            tag(d, cx0 + 18, ty + 2, region, SANS_B(8), REGION_COLORS[region])
            ty += 16
            hl = wrap(head, SERIF_B(13), mcol)
            ty = text_block(d, cx0, ty, hl[:2], SERIF_B(13), fill=INK, leading=14)
            ty = text_block(d, cx0, ty + 1,
                            wrap(deck, SANS(10), mcol)[:1], SANS(10),
                            fill=(50, 48, 44), leading=11)
            d.text((cx0, ty + 1), lab, font=SANS_B(8), fill=GREY)
    rule(d, mx, rx, 722, 1)

    # --- map
    d.text((mx, 726), "WHERE IT HAPPENED", font=SANS_B(11), fill=RED)
    map_x, map_y, map_w, map_h = mx, 740, 640, 120
    draw_map(d, map_x, map_y, map_w, map_h)
    lx0 = map_x + map_w + 16
    d.text((lx0, 736), "STORIES BY REGION", font=SANS_B(10), fill=INK)
    for i, (reg, cnt) in enumerate(REGION_COUNTS):
        col = i % 2
        r = i // 2
        bx = lx0 + col * 150
        by = 750 + r * 15
        d.ellipse([bx, by + 1, bx + 7, by + 8], fill=REGION_COLORS[reg])
        d.text((bx + 11, by), "%s %d" % (reg, cnt), font=SANS(9), fill=INK)
    rule(d, mx, rx, 866, 1)

    # --- briefs: 4 columns x 7 rows
    d.text((mx, 872), "ALSO ON SUNDAY", font=SANS_B(11), fill=RED)
    bcol = 229
    bgap = 11
    brow_h = 10
    by0 = 884
    bf = SANS(10)
    bfb = SANS_B(10)
    for i, (n, region, field, text, src) in enumerate(BRIEFS):
        col = i // 7
        r = i % 7
        bx = mx + col * (bcol + bgap)
        by = by0 + r * brow_h
        d.text((bx, by), str(n), font=bfb, fill=RED)
        d.ellipse([bx + 20, by + 4, bx + 26, by + 10],
                  fill=REGION_COLORS[region])
        line = text + " \u2014 " + src
        maxw = bcol - 30
        if bf.getlength(line) > maxw:
            line = text
        while bf.getlength(line) > maxw and len(line) > 10:
            line = line[:-1]
        if bf.getlength(text) > maxw:
            line = line.rstrip() + "\u2026"
        d.text((bx + 30, by), line, font=bf, fill=INK)

    # --- date check
    rule(d, mx, rx, 960, 2)
    d.text((mx, 966), "DATE CHECK", font=SANS_B(11), fill=RED)
    y = text_block(d, mx + 92, 966,
                   wrap("LEFT OUT ON PURPOSE \u2014 first reported before "
                        "Sunday: " + DATE_CHECK_OUT, SANS(9), rx - mx - 92),
                   SANS(9), fill=INK, leading=10)
    y = text_block(d, mx + 92, y,
                   wrap("NOT YET: " + DATE_CHECK_NOT_YET, SANS(9),
                        rx - mx - 92),
                   SANS(9), fill=INK, leading=10)
    y = text_block(d, mx + 92, y,
                   wrap(HOW_SURE, SANS(9), rx - mx - 92),
                   SANS(9), fill=INK, leading=10)

    # --- footer
    rule(d, mx, rx, 1010, 1)
    d.text((mx, 1014), "Every story here happened or was first reported on "
           "Sunday 29 November 2026. Sources: AP, Reuters, AFP, BBC, "
           "Guardian, CBS, Al Jazeera, France 24, WSJ, WHO, CMSA. "
           "Original drawings.", font=SANS(8), fill=INK)
    return img


def main():
    img = build()
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
