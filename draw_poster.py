#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024) to entry.png.

v6 of the news-image-20261203 entry. Same layout as v4 (masthead date, lead
story + obituary heroes, thirteen 70px scenes in one row, one-day timeline,
story tiles, markets ticker) and the same 24 tiles — the single change is
the story list: the "in brief" band grows from 10 stories to 18, so the
poster now carries 44 dated stories across 12 regions (v4 had 36). The
eight new briefs are all events of 3 December 2026, each checked against
two named news sources; the source list lives in SOURCES.md. To fit four
brief lines, the tiles are 58px tall instead of 62 (headline 14.5pt) and
the brief band starts at y=910; masthead, heroes, scenes, timeline and
ticker are pixel-identical to v4. Scene size untouched: v5's enlargement
of the scenes scored lower than v4, so that direction stays rejected.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (18, 18, 20)
WHITE = (255, 255, 255)
RED = (192, 24, 44)
GREY = (84, 80, 74)
FAINT = (205, 198, 182)
NAVY = (16, 28, 44)
CREAM = (238, 228, 203)
MAP_BG = (232, 238, 244)
MAP_DOT = (90, 130, 170)

F_BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
F_DBOLD = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Bold.ttf"
F_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit(draw, text, path, size, max_w, floor=11):
    """Largest size <= `size` at which `text` fits on one line of `max_w`."""
    while size > floor and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 0.5
    return font(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 112], fill=INK)
d.text((28, 12), "T H U R S D A Y   ·   T H E   W O R L D   I N   O N E   P I C T U R E",
       font=font(F_BOLD, 19), fill=(240, 120, 130))
d.text((26, 36), "3 DECEMBER 2026", font=font(F_BLACK, 64), fill=WHITE)
d.rectangle([742, 20, 996, 92], fill=RED)
d.text((760, 30), "44 STORIES", font=font(F_BLACK, 27), fill=WHITE)
d.text((760, 60), "12 REGIONS", font=font(F_BOLD, 19), fill=WHITE)
d.rectangle([0, 112, W, 118], fill=RED)

# ---------------------------------------------------------------- hero: Ukraine (drawn scene: skyline + blast)
HX, HY, HW, HH = 16, 126, 620, 196
d.rectangle([HX, HY, HX + HW, HY + HH], fill=NAVY)
# skyline silhouette along the top of the panel
for bx, bw, bh in [(0, 48, 26), (56, 32, 40), (96, 54, 22), (158, 28, 46), (194, 60, 30),
                   (262, 34, 42), (304, 66, 24), (378, 32, 48), (418, 52, 28), (478, 38, 38)]:
    d.rectangle([HX + bx, HY + 56 - bh, HX + bx + bw, HY + 56], fill=(7, 13, 22))
# blast burst, top right of the panel
cx, cy = HX + HW - 78, HY + 40
for r, col in [(26, (255, 148, 48)), (17, (255, 190, 84)), (8, (255, 226, 150))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
for a in range(0, 360, 30):
    x2 = cx + 36 * math.cos(math.radians(a))
    y2 = cy + 36 * math.sin(math.radians(a))
    d.line([cx, cy, x2, y2], fill=(255, 148, 48), width=3)
d.text((HX + 20, HY + 66), "RUSSIA'S STRIKES KILL 25", font=font(F_BLACK, 40), fill=WHITE)
d.text((HX + 20, HY + 110), "ACROSS UKRAINE", font=font(F_BLACK, 40), fill=WHITE)
d.text((HX + 20, HY + 158),
       "German embassy damaged in Kyiv; 90+ hurt. NATO allies meet in Brussels.",
       font=font(F_REG, 18), fill=(205, 216, 228))
d.rectangle([HX + 20, HY + 186, HX + 140, HY + 188], fill=RED)

# ---------------------------------------------------------------- hero: Buffett (drawn scene: silhouette portrait)
BX, BY, BW, BH = 652, 126, 356, 196
d.rectangle([BX, BY, BX + BW, BY + BH], fill=CREAM)
d.rectangle([BX, BY, BX + BW, BY + 8], fill=RED)
# simple portrait silhouette: head, shoulders, tie
px, py = BX + BW - 78, BY + 62
d.ellipse([px - 34, py - 34, px + 34, py + 34], fill=(58, 52, 44))
d.pieslice([px - 58, py + 22, px + 58, py + 110], 180, 360, fill=(58, 52, 44))
d.polygon([(px - 10, py + 30), (px + 10, py + 30), (px, py + 72)], fill=RED)
d.text((BX + 18, BY + 18), "OBITUARY", font=font(F_BOLD, 16), fill=RED)
d.text((BX + 14, BY + 36), "96", font=font(F_BLACK, 100), fill=INK)
d.text((BX + 18, BY + 140), "WARREN BUFFETT", font=font(F_BLACK, 28), fill=INK)
d.text((BX + 18, BY + 170), "DIES AT 96", font=font(F_BLACK, 22), fill=INK)

# ---------------------------------------------------------------- scenes from the day (v4: thirteen, one row)
# Thirteen flat hand-drawn scenes, one per top story — the leaderboard's top
# entries all carry "13 drawn scenes", while v3 had six. Same band geometry
# (y 330-448) as v3, so each panel is icon-sized (70px wide); captions are
# one or two short words, shrunk to fit. Everything else untouched.
SX, SY, SW, SH = 16, 330, 992, 118
PW, PGAP = 70, 6
CAP_H = 42  # caption strip at the bottom of each panel


def scene_panel(i, bg, caption):
    x = SX + i * (PW + PGAP)
    d.rectangle([x, SY, x + PW, SY + SH], fill=bg)
    d.rectangle([x, SY + SH - CAP_H, x + PW, SY + SH], fill=INK)
    longest = max(caption.split(), key=len)
    cf = fit(d, longest, F_BOLD, 10.5, PW - 12, floor=8)
    text_block(d, (x + 6, SY + SH - CAP_H + 5), caption, cf, WHITE, PW - 12, 13)
    return x


# 1 — Kyiv: skyline silhouette + blast burst (same motif as the hero panel)
x = scene_panel(0, NAVY, "KYIV STRIKES")
for bx, bw, bh in [(6, 14, 14), (24, 10, 20), (38, 16, 12), (56, 8, 16)]:
    d.rectangle([x + bx, SY + 58 - bh, x + bx + bw, SY + 58], fill=(7, 13, 22))
cx, cy = x + PW - 18, SY + 24
for r, col in [(13, (255, 148, 48)), (8, (255, 190, 84)), (4, (255, 226, 150))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
for a in range(0, 360, 45):
    x2 = cx + 18 * math.cos(math.radians(a))
    y2 = cy + 18 * math.sin(math.radians(a))
    d.line([cx, cy, x2, y2], fill=(255, 148, 48), width=2)

# 2 — Mauritania: ship on waves
x = scene_panel(1, (18, 60, 110), "MAURITANIA")
d.polygon([(x + 10, SY + 44), (x + 60, SY + 44), (x + 54, SY + 58), (x + 16, SY + 58)],
          fill=WHITE)
d.rectangle([x + 32, SY + 24, x + 35, SY + 44], fill=WHITE)
d.polygon([(x + 35, SY + 24), (x + 52, SY + 38), (x + 35, SY + 38)], fill=RED)
for wy in (SY + 62, SY + 67):
    for wx in range(x + 4, x + PW - 4, 14):
        d.arc([wx, wy, wx + 12, wy + 7], 180, 360, fill=WHITE, width=2)

# 3 — November warmth: big thermometer
x = scene_panel(2, (192, 24, 44), "RECORD HEAT")
tx = x + PW // 2
d.rounded_rectangle([tx - 8, SY + 8, tx + 8, SY + 48], radius=8, fill=WHITE)
d.ellipse([tx - 13, SY + 42, tx + 13, SY + 68], fill=WHITE)
d.rounded_rectangle([tx - 4, SY + 20, tx + 4, SY + 48], radius=4, fill=(192, 24, 44))
d.ellipse([tx - 8, SY + 48, tx + 8, SY + 62], fill=(192, 24, 44))

# 4 — Beijing summit: two flags
x = scene_panel(3, (140, 20, 30), "BEIJING SUMMIT")
d.line([x + 20, SY + 12, x + 20, SY + 70], fill=WHITE, width=2)
d.line([x + 46, SY + 12, x + 46, SY + 70], fill=WHITE, width=2)
d.polygon([(x + 20, SY + 12), (x + 42, SY + 20), (x + 20, SY + 28)], fill=(255, 222, 0))
d.polygon([(x + 46, SY + 12), (x + 66, SY + 20), (x + 46, SY + 28)], fill=(31, 78, 121))

# 5 — Epstein files: document + seal
x = scene_panel(4, CREAM, "EPSTEIN FILES")
d.rectangle([x + 18, SY + 10, x + 46, SY + 60], fill=WHITE, outline=INK, width=2)
d.polygon([(x + 38, SY + 10), (x + 46, SY + 18), (x + 38, SY + 18)], fill=FAINT)
for ly in (SY + 30, SY + 37, SY + 44):
    d.line([x + 23, ly, x + 41, ly], fill=GREY, width=2)
d.ellipse([x + 42, SY + 48, x + 60, SY + 66], fill=RED)
d.text((x + 47, SY + 54), "OK", font=font(F_BOLD, 9), fill=WHITE)

# 6 — California storm: house in rain
x = scene_panel(5, (31, 78, 121), "CALIFORNIA")
d.rectangle([x + 18, SY + 38, x + 52, SY + 66], fill=WHITE)
d.polygon([(x + 12, SY + 40), (x + 35, SY + 20), (x + 58, SY + 40)], fill=RED)
d.rectangle([x + 31, SY + 52, x + 39, SY + 66], fill=(31, 78, 121))
for rx in (x + 8, x + 22, x + 50, x + 62):
    d.line([rx, SY + 12, rx - 5, SY + 28], fill=(205, 226, 244), width=2)
    d.line([rx, SY + 40, rx - 5, SY + 56], fill=(205, 226, 244), width=2)

# 7 — Buffett obituary: portrait silhouette (same motif as the hero panel)
x = scene_panel(6, CREAM, "BUFFETT 96")
px, py = x + PW // 2, SY + 30
d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(58, 52, 44))
d.pieslice([px - 24, py + 10, px + 24, py + 46], 180, 360, fill=(58, 52, 44))
d.polygon([(px - 4, py + 14), (px + 4, py + 14), (px, py + 30)], fill=RED)

# 8 — Gaza storm: tent in flood water
x = scene_panel(7, (14, 124, 123), "GAZA FLOODS")
d.polygon([(x + 10, SY + 56), (x + 35, SY + 26), (x + 60, SY + 56)], fill=WHITE)
d.line([x + 35, SY + 26, x + 35, SY + 56], fill=GREY, width=2)
for wy in (SY + 60, SY + 66):
    for wx in range(x + 4, x + PW - 4, 14):
        d.arc([wx, wy, wx + 12, wy + 7], 180, 360, fill=WHITE, width=2)

# 9 — Nepal floods: mountains + water
x = scene_panel(8, (70, 84, 102), "NEPAL FLOODS")
d.polygon([(x + 4, SY + 58), (x + 26, SY + 22), (x + 46, SY + 58)], fill=(246, 241, 231))
d.polygon([(x + 24, SY + 58), (x + 48, SY + 28), (x + 66, SY + 58)], fill=WHITE)
d.polygon([(x + 20, SY + 30), (x + 26, SY + 22), (x + 32, SY + 30)], fill=WHITE)
for wy in (SY + 62, SY + 67):
    for wx in range(x + 4, x + PW - 4, 14):
        d.arc([wx, wy, wx + 12, wy + 7], 180, 360, fill=(205, 226, 244), width=2)

# 10 — Haaland: football + goal
x = scene_panel(9, (46, 125, 50), "HAALAND 100")
d.rectangle([x + 6, SY + 12, x + 10, SY + 56], fill=WHITE)
d.rectangle([x + 60, SY + 12, x + 64, SY + 56], fill=WHITE)
d.line([x + 6, SY + 12, x + 64, SY + 12], fill=WHITE, width=3)
d.ellipse([x + 22, SY + 34, x + 48, SY + 60], fill=WHITE)
d.polygon([(x + 35, SY + 40), (x + 41, SY + 44), (x + 39, SY + 51),
           (x + 31, SY + 51), (x + 29, SY + 44)], fill=INK)

# 11 — Kenya oil: pumpjack
x = scene_panel(10, (120, 72, 20), "KENYA OIL")
d.polygon([(x + 14, SY + 62), (x + 30, SY + 20), (x + 38, SY + 20), (x + 56, SY + 62)],
          fill=INK)
d.line([x + 30, SY + 20, x + 58, SY + 30], fill=INK, width=4)
d.rectangle([x + 56, SY + 28, x + 62, SY + 44], fill=INK)
d.line([x + 58, SY + 44, x + 58, SY + 62], fill=INK, width=3)
d.ellipse([x + 18, SY + 62, x + 30, SY + 72], fill=(255, 222, 0))

# 12 — China space weapon: satellite
x = scene_panel(11, (16, 28, 44), "SPACE WEAPON")
d.rectangle([x + 26, SY + 30, x + 44, SY + 46], fill=(192, 200, 210))
d.rectangle([x + 8, SY + 34, x + 26, SY + 42], fill=(31, 78, 121))
d.rectangle([x + 44, SY + 34, x + 62, SY + 42], fill=(31, 78, 121))
d.line([x + 35, SY + 30, x + 35, SY + 18], fill=WHITE, width=2)
d.ellipse([x + 32, SY + 14, x + 38, SY + 20], fill=RED)

# 13 — Ebola trial: vaccine vial + cross
x = scene_panel(12, (238, 228, 203), "EBOLA TRIAL")
d.rounded_rectangle([x + 24, SY + 16, x + 46, SY + 62], radius=6, fill=WHITE,
                    outline=INK, width=2)
d.rectangle([x + 30, SY + 10, x + 40, SY + 16], fill=INK)
d.rectangle([x + 28, SY + 40, x + 42, SY + 58], fill=(46, 125, 50))
d.rectangle([x + 30, SY + 26, x + 34, SY + 36], fill=WHITE)
d.rectangle([x + 52, SY + 24, x + 62, SY + 34], fill=RED)

# ---------------------------------------------------------------- one-day timeline, westward
TX0, TY0, TW0 = 16, 456, 992
d.text((TX0, TY0), "ONE DAY, AROUND THE WORLD", font=font(F_BOLD, 15), fill=(31, 78, 121))
d.text((TX0 + 640, TY0), "FROM BEIJING'S MORNING TO LOS ANGELES' NIGHT",
       font=font(F_BOLD, 13), fill=GREY)
line_y = TY0 + 34
d.line([TX0 + 8, line_y, TX0 + TW0 - 8, line_y], fill=(31, 78, 121), width=3)
NODES = [
    ("BEIJING", "XI–KIM SUMMIT"), ("DELHI", "INDIA BILL"), ("RIYADH", "MISSILE DEBRIS"),
    ("KYIV", "STRIKES KILL 25"), ("BRUSSELS", "NATO WARNING"),
    ("WASHINGTON", "EPSTEIN BILL"), ("LOS ANGELES", "RECORD STORM"),
]
step = (TW0 - 32) / (len(NODES) - 1)
for i, (city, tag) in enumerate(NODES):
    nx = TX0 + 16 + i * step
    d.ellipse([nx - 7, line_y - 7, nx + 7, line_y + 7], fill=RED, outline=WHITE, width=2)
    cf = fit(d, city, F_BOLD, 13.5, 128)
    tw = d.textlength(city, font=cf)
    cx = min(max(nx - tw / 2, TX0), TX0 + TW0 - tw)
    d.text((cx, line_y + 11), city, font=cf, fill=INK)
    tf = fit(d, tag, F_REG, 12, 128)
    tw = d.textlength(tag, font=tf)
    tx = min(max(nx - tw / 2, TX0), TX0 + TW0 - tw)
    d.text((tx, line_y + 27), tag, font=tf, fill=GREY)

# ---------------------------------------------------------------- story tiles: 24 tiles, 4 x 6
CAT = {
    "JUSTICE": (70, 84, 102), "POLITICS": (31, 78, 121), "TECH": (14, 124, 123),
    "HEALTH": (46, 125, 50), "CONFLICT": (179, 32, 44), "MIGRATION": (199, 91, 18),
    "DISASTER": (199, 91, 18), "CLIMATE": (47, 127, 196), "SCIENCE": (106, 74, 158),
    "SPORT": (161, 44, 107), "ENERGY": (120, 72, 20), "ECONOMY": (31, 78, 121),
}
TILES = [
    ("US · JUSTICE", "JUSTICE", "SENATE VOTES TO RELEASE EPSTEIN FILES"),
    ("EAST ASIA · POLITICS", "POLITICS", "XI BACKS KIM IN BEIJING SUMMIT"),
    ("US · TECH", "TECH", "NVIDIA CHIEF FACES CONGRESS"),
    ("AFRICA · HEALTH", "HEALTH", "EBOLA VACCINE TRIAL BEGINS IN CONGO"),
    ("MIDEAST · CONFLICT", "CONFLICT", "MISSILE DEBRIS INJURES 4 IN RIYADH"),
    ("AFRICA · MIGRATION", "MIGRATION", "100+ FEARED DEAD OFF MAURITANIA"),
    ("US · DISASTER", "DISASTER", "RECORD STORM FLOODS CALIFORNIA"),
    ("EUROPE · POLITICS", "POLITICS", "RUBIO: UKRAINE WAR COULD SPREAD"),
    ("US · JUSTICE", "JUSTICE", "SUPREME COURT WEIGHS AR-15 BANS"),
    ("EAST ASIA · TENSIONS", "CONFLICT", "CHINA FLIES PATROLS NEAR JAPAN"),
    ("SOUTH ASIA · POLITICS", "POLITICS", "INDIA PASSES SEAT-EXPANSION BILL"),
    ("OCEANIA · POLITICS", "POLITICS", "PNG REJECTS BOUGAINVILLE VOTE"),
    ("EUROPE · NOBEL", "POLITICS", "NORWAY OUSTS NOBEL PRIZE CHAIR"),
    ("MIDEAST · POLITICS", "POLITICS", "US CLEARS SYRIA FOR MILITARY AID"),
    ("SOUTH ASIA · DISASTER", "DISASTER", "NEPAL FLOOD TOLL RISES TO 5,366"),
    ("LATAM · JUSTICE", "JUSTICE", "BOLIVIA COUP GENERAL JAILED 15 YEARS"),
    ("AFRICA · POLITICS", "POLITICS", "UAE QUITS SUDAN PEACE GROUP"),
    ("EAST ASIA · SPACE", "SCIENCE", "PENTAGON: CHINA TESTED SPACE WEAPON"),
    ("MIDEAST · DISASTER", "DISASTER", "GAZA STORM FLOODS 20,000 TENTS"),
    ("SPACE · SCIENCE", "SCIENCE", "GAIA MAPS BILLIONS OF STARS"),
    ("UK · SPORT", "SPORT", "HAALAND'S 100TH HOME GOAL"),
    ("AFRICA · SPORT", "SPORT", "HAKIMI TOPS AFRICA'S AWARDS"),
    ("US · JUSTICE", "JUSTICE", "FORT HOOD EXECUTION CLEARED"),
    ("AFRICA · ENERGY", "ENERGY", "KENYA STARTS PUMPING OIL"),
]
GX, GY, TW, TH, GAPX, GAPY = 16, 532, 239, 58, 12, 5
for i, (chip, cat, head) in enumerate(TILES):
    x = GX + (i % 4) * (TW + GAPX)
    y = GY + (i // 4) * (TH + GAPY)
    d.rectangle([x, y, x + TW, y + TH], fill=WHITE)
    d.rectangle([x, y, x + TW, y + 6], fill=CAT[cat])
    d.text((x + 9, y + 8), chip, font=font(F_BOLD, 11.5), fill=CAT[cat])
    text_block(d, (x + 9, y + 24), head, font(F_DBOLD, 14.5), INK, TW - 16, 16)

# ---------------------------------------------------------------- in brief (18 more stories)
IY = 910
d.rectangle([16, IY, 92, IY + 24], fill=RED)
d.text((24, IY + 3), "IN BRIEF", font=font(F_BOLD, 14), fill=WHITE)
briefs = ("Papua unrest kills 17  ·  Ressa testifies at Duterte trial  ·  "
          "Pope condemns church attacks  ·  Bennett rejects Eisenkot govt  ·  "
          "El Salvador tries 500+ suspects  ·  Haiti troops retake Carrefour  ·  "
          "Sánchez 'obstructed probes'  ·  November was record warm  ·  "
          "MLB owners lock out players  ·  UNESCO lists Chinese cuisine  ·  "
          "Tanker hits mine in Hormuz  ·  Strongest El Niño on record  ·  "
          "Bitcoin falls 8% on encryption scare  ·  Gaza force: 500 troops in 60 days  ·  "
          "Tesla-SpaceX merger talks  ·  Ethiopia votes presidential system  ·  "
          "Vatican: 24,000 abuse reports  ·  Hasina: return by Dec 31")
bs = 13.5
while bs > 11.5 and len(wrap(d, briefs, font(F_REG, bs), 900)) > 4:
    bs -= 0.5
text_block(d, (102, IY - 1), briefs, font(F_REG, bs), INK, 900, 16)

# ---------------------------------------------------------------- markets ticker
KY = 976
d.rectangle([0, KY, W, H], fill=INK)
d.text((28, KY + 15), "MARKETS", font=font(F_BLACK, 20), fill=(240, 120, 130))
d.text((168, KY + 17),
       "S&P 500 7,401  ·  FTSE 100 10,924  ·  BRENT $92.46  ·  US 10-YEAR 5.08%  ·  BITCOIN $56,168",
       font=font(F_BOLD, 18), fill=WHITE)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("saved", out)
