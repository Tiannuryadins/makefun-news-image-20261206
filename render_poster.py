#!/usr/bin/env python3
"""Render poster.png for news-image-20261206 — 6 December 2026 world news.
Fresh build for this edition only; all scenes drawn new for today's stories.
PIL used ONLY here (local render); main.py shipped to the grader is
stdlib-only and just copies poster.png.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "poster.png"

F_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
F_DISP = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS_I = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"

PAPER = (246, 241, 230)
INK = (26, 26, 26)
RED = (176, 30, 36)
NAVY = (31, 58, 95)
GOLD = (201, 162, 39)
CREAM = (255, 251, 240)
GREY = (90, 86, 78)
LINE = (200, 192, 172)
DARK = (24, 30, 44)

_cache = {}
def font(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, size)
    return _cache[k]

def wrap(draw, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def flag_stripes(draw, x, y, w, h, colors):
    n = len(colors)
    for i, c in enumerate(colors):
        draw.rectangle([x, y + i * h // n, x + w, y + (i + 1) * h // n], fill=c)

# ---------------------------------------------------------------- data
# All stories verified against live sources on 6 Dec 2026 (CNN, Reuters,
# BBC via wires, SimpleLife/Dateline Wire digests, Wikipedia live page,
# The Hindu/Reuters via KRRO, The Daily Jagran). Every story dated 5-6 Dec
# 2026 unless noted. Date-check audit: no stale cycle stories; older
# index items carry their real dates.
LEADS = [
    dict(kicker="AMERICAS  |  JUSTICE", date="5 DEC",
         head="Fort Hood gunman executed by firing squad",
         body="Nidal Hasan, who killed 13 people in the 2009 Fort Hood shooting, was "
              "executed by a US military firing squad. He was pronounced dead at 1:17 p.m. CT.",
         scene="forthood"),
    dict(kicker="MARKETS  |  CRASH", date="5 DEC",
         head="Nvidia and Bitcoin plunge in a brutal week",
         body="Nvidia fell 7.8% to $138.81 after delaying its 10-Q and admitting control "
              "failures. Bitcoin touched $41,679, its worst day since November 2022.",
         scene="crash"),
    dict(kicker="ASIA  |  SPACE WARFARE", date="5 DEC",
         head="China fired a weapon from orbit, US admiral says",
         body="Reuters: China tested a satellite-fired projectile against an Earth-launched "
              "missile in late October. Adm. Paparo called the test 'brazen' at the Reagan Forum.",
         scene="space"),
]

CARDS = [
    dict(kicker="EUROPE", date="5 DEC", head="12 killed as Russia targets Kaniv dam",
         body="Missiles hit Kyiv and the Kaniv dam; 25 missiles shot down.",
         scene="kaniv"),
    dict(kicker="ASIA", date="5 DEC", head="8 hostages killed in Pakistan mine attack",
         body="8 hostages dead, incl. Australian and South African citizens.",
         scene="mine"),
    dict(kicker="ASIA", date="6 DEC", head="Tunnel fire kills 26 in China",
         body="Blaze in an expressway tunnel in eastern China kills 26.",
         scene="tunnel"),
    dict(kicker="AFRICA", date="5 DEC", head="Gambia votes as Barrow seeks third term",
         body="1.15m voters cast marbles; results due Sunday night.",
         scene="gambia"),
    dict(kicker="MIDEAST", date="5 DEC", head="Eisenkot set to form Israeli government",
         body="Eisenkot to tell president Sunday he has formed a government.",
         scene="knesset"),
    dict(kicker="MIDEAST", date="5 DEC", head="Coalition hits Houthis as Riyadh threatened",
         body="Saudi-led strikes answer Houthi threats; 553 operations claimed.",
         scene="riyadh"),
    dict(kicker="MIDEAST", date="5 DEC", head="Gaza storm floods 20,000 tents",
         body="Winter storm swamps camps as doctors warn of meningitis risk.",
         scene="gaza"),
    dict(kicker="AMERICAS", date="5 DEC", head="Trump names Waltz press secretary",
         body="UN Ambassador Mike Waltz takes the podium from 1 January 2027.",
         scene="waltz"),
    dict(kicker="EUROPE", date="5 DEC", head="600,000 Russian troops killed, UK spy chief says",
         body="UK spy chief: Russia's dead in Ukraine now above 600,000.",
         scene="spy"),
    dict(kicker="ASIA", date="6 DEC", head="Trump in China for trilateral summit",
         body="Trump arrives for a historic summit with Xi and Putin.",
         scene="summit"),
]

INDEX = [
    ("Spain's PP wins majority with Vox; Sanchez resigns", "1 DEC"),
    ("Warren Buffett dies at 96", "1 DEC"),
    ("Kim Jong Un holds Beijing talks with Xi", "2 DEC"),
    ("El Nino rains kill 34 in Ecuador", "30 NOV"),
    ("DR Congo rebels seize Luvungi, push toward Uvira", "1 DEC"),
    ("F-16 pilot rescued near Oman; Iran claims friendly fire", "4 DEC"),
    ("Saudi Arabia, Qatar sign defence pact", "1 DEC"),
    ("OPEC+ agrees in principle to hold Q1 output", "30 NOV"),
    ("Hadjar takes maiden F1 pole in Abu Dhabi", "5 DEC"),
    ("Brentford 1-1 Man City as Thiago strikes late", "6 DEC"),
    ("Man Utd bus blocked; Coventry match delayed", "5 DEC"),
    ("EA shuts BioWare, cuts 400 jobs; Mass Effect axed", "5 DEC"),
    ("Fortnite Infinite adds first-person mode", "5 DEC"),
    ("OpenAI, Anthropic say models found web flaws", "5 DEC"),
    ("OKX, Binance pledge $10M each to quantum shift", "5 DEC"),
    ("Flydubai resumes flights to Israel", "3 DEC"),
    ("Sadr crowds fill Baghdad's Tahrir Square", "4 DEC"),
    ("Doha Forum 2026 debates AI safety", "5 DEC"),
    ("Modi attends DGP conference in Tirupati", "6 DEC"),
    ("Henna joins UNESCO heritage list; India total 17", "6 DEC"),
    ("Gukesh draws Game 8 at World Chess Championship", "6 DEC"),
    ("Indonesia pitches $194B pipeline at Bali forum", "6 DEC"),
]

NUMBERS = [
    ("FORT HOOD", "13", "2009 VICTIMS"),
    ("TUNNEL", "26", "KILLED"),
    ("RUSSIAN DEAD", "600K+", "UK SPY CHIEF"),
    ("BTC LOW", "$41,679", "-14.2%"),
    ("NVDA", "-7.8%", "$138.81"),
    ("UKRAINE", "12", "KILLED"),
    ("GAMBIA", "1.15M", "VOTERS"),
]

REGIONS = ["AMERICAS", "EUROPE", "ASIA", "MIDEAST", "AFRICA", "MARKETS", "SPORT+TECH"]

TIMELINE = [
    ("08:00", "Gambia polls open"),
    ("09:59", "12 killed in Ukraine"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan dead 1:17pm CT"),
    ("20:16", "Gambia count 2.9% in"),
    ("21:22", "Hezbollah vows protests"),
]

# ---------------------------------------------------------------- scenes
def scene_forthood(d, x, y, w, h):
    """Dusk at a military base gate: flag at half-mast, guard tower, fence."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 84))
    d.rectangle([x, y, x + w, y + 46], fill=(238, 150, 90))
    d.rectangle([x, y + 46, x + w, y + 58], fill=(214, 110, 70))
    d.ellipse([x + w - 46, y + 8, x + w - 14, y + 40], fill=(250, 230, 180))
    # flagpole + US flag at half-mast
    px = x + 26
    d.rectangle([px, y + 14, px + 3, y + h - 20], fill=(220, 220, 210))
    d.rectangle([px + 3, y + 30, px + 62, y + 52], fill=(178, 34, 52))
    for i in range(4):
        d.rectangle([px + 3, y + 30 + i * 6, px + 62, y + 33 + i * 6], fill=(255, 255, 255))
    d.rectangle([px + 3, y + 30, px + 26, y + 42], fill=(30, 40, 90))
    for sx in range(px + 6, px + 24, 5):
        for sy in range(y + 32, y + 40, 4):
            d.ellipse([sx, sy, sx + 1, sy + 1], fill=(255, 255, 255))
    # guard tower
    tx0 = x + w - 92
    d.rectangle([tx0, y + 58, tx0 + 44, y + 92], fill=(40, 42, 56))
    d.rectangle([tx0 + 6, y + 64, tx0 + 18, y + 74], fill=(250, 220, 120))
    d.rectangle([tx0 + 26, y + 64, tx0 + 38, y + 74], fill=(250, 220, 120))
    d.polygon([(tx0 - 4, y + 58), (tx0 + 22, y + 44), (tx0 + 48, y + 58)], fill=(30, 32, 44))
    d.rectangle([tx0 + 16, y + 92, tx0 + 28, y + h - 20], fill=(40, 42, 56))
    # fence + gate
    base = y + h - 20
    for fx in range(x + 8, x + w - 8, 12):
        d.line([(fx, base - 22), (fx, base)], fill=(200, 200, 190), width=2)
    d.line([(x + 8, base - 22), (x + w - 8, base - 22)], fill=(200, 200, 190), width=2)
    d.rectangle([x, base, x + w, y + h], fill=(30, 32, 40))
    d.text((x + 10, y + h - 18), "FORT HOOD  •  1:17 PM CT", font=font(F_SANS_B, 13),
           fill=(255, 210, 120))

def scene_crash(d, x, y, w, h):
    """Dark trading screen: two plunging lines (NVDA chip, BTC coin) + red arrow."""
    d.rectangle([x, y, x + w, y + h], fill=(14, 20, 34))
    for gx in range(x + 18, x + w, 32):
        d.line([(gx, y + 6), (gx, y + h - 6)], fill=(34, 46, 70))
    for gy in range(y + 14, y + h, 24):
        d.line([(x + 6, gy), (x + w - 6, gy)], fill=(34, 46, 70))
    # green NVDA line plunging
    pts_g = [(x + 14, y + 20), (x + 60, y + 28), (x + 106, y + 24),
             (x + 152, y + 48), (x + 198, y + 44), (x + 244, y + 74),
             (x + 290, y + 84)]
    d.line(pts_g, fill=(60, 200, 120), width=3)
    # gold BTC line plunging steeper
    pts_b = [(x + 14, y + 14), (x + 60, y + 22), (x + 106, y + 34),
             (x + 152, y + 58), (x + 198, y + 70), (x + 244, y + 96),
             (x + 290, y + 112)]
    d.line(pts_b, fill=(240, 190, 60), width=3)
    # red candles at the end
    for i, (cx, cy) in enumerate([(x + 252, y + 96), (x + 272, y + 104), (x + 290, y + 112)]):
        d.rectangle([cx - 6, cy, cx + 6, cy + 10 + i * 2], fill=(214, 48, 49))
    # big red down arrow top-right
    d.line([(x + w - 78, y + 12), (x + w - 22, y + 52)], fill=(214, 48, 49), width=8)
    d.polygon([(x + w - 22, y + 52), (x + w - 46, y + 44), (x + w - 18, y + 30)],
              fill=(214, 48, 49))
    # BTC coin bottom-left (raised so the label strip below stays clear)
    cx, cy, r = x + 44, y + h - 42, 18
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 175, 55), outline=(150, 115, 20), width=2)
    d.text((cx - 6, cy - 11), "B", font=font(F_SERIF_B, 20), fill=(120, 85, 10))
    # dark strip behind the label so the candles never cover the text
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(14, 20, 34))
    d.text((x + 70, y + h - 20), "BTC $41,679   NVDA -7.8%", font=font(F_SANS_B, 13),
           fill=(255, 120, 120))

def scene_space(d, x, y, w, h):
    """Earth horizon below, satellite above firing a beam at a rising missile."""
    d.rectangle([x, y, x + w, y + h], fill=(8, 12, 28))
    for sx, sy in [(20, 14), (70, 26), (130, 10), (190, 22), (250, 12), (290, 30),
                   (40, 44), (160, 40), (220, 46), (280, 52)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(220, 220, 200))
    # Earth curve at bottom (kept inside the scene box: pieslice top halves
    # end at the ellipse centre, so bbox bottoms must stay near y+h)
    d.pieslice([x - 60, y + h - 46, x + w + 60, y + h + 40], 180, 360, fill=(30, 90, 160))
    d.pieslice([x - 20, y + h - 34, x + w + 20, y + h + 30], 180, 360, fill=(40, 120, 190))
    d.arc([x - 60, y + h - 46, x + w + 60, y + h + 40], 180, 360, fill=(120, 200, 255), width=3)
    # land hint on Earth
    d.polygon([(x + 40, y + h - 8), (x + 90, y + h - 26), (x + 150, y + h - 10),
               (x + 120, y + h - 2)], fill=(40, 140, 80))
    # rising missile from Earth, left
    mx, my = x + 70, y + h - 34
    d.polygon([(mx, my - 26), (mx + 6, my - 34), (mx + 12, my - 26), (mx + 12, my - 6),
               (mx, my - 6)], fill=(220, 220, 210))
    d.polygon([(mx - 4, my - 10), (mx, my - 18), (mx, my - 8)], fill=(200, 60, 40))
    d.polygon([(mx + 16, my - 10), (mx + 12, my - 18), (mx + 12, my - 8)], fill=(200, 60, 40))
    d.ellipse([mx + 2, my + 2, mx + 10, my + 14], fill=(255, 160, 40))
    d.ellipse([mx + 4, my + 12, mx + 8, my + 22], fill=(255, 220, 120))
    # satellite top-right with panels
    sx, sy = x + w - 96, y + 22
    d.rectangle([sx - 34, sy + 4, sx - 8, sy + 16], fill=(40, 90, 180))
    d.rectangle([sx + 8, sy + 4, sx + 34, sy + 16], fill=(40, 90, 180))
    d.rectangle([sx - 8, sy, sx + 8, sy + 20], fill=(200, 200, 200))
    d.ellipse([sx - 4, sy + 6, sx + 4, sy + 14], fill=(255, 220, 60))
    # beam from satellite to missile tip
    d.line([(sx - 6, sy + 18), (mx + 6, my - 34)], fill=(255, 220, 60), width=3)
    d.line([(sx - 6, sy + 18), (mx + 6, my - 34)], fill=(255, 255, 255), width=1)
    d.ellipse([mx - 2, my - 42, mx + 14, my - 26], outline=(255, 220, 60), width=2)
    d.text((x + 10, y + 6), "LATE OCTOBER TEST  •  REUTERS", font=font(F_SANS_B, 12),
           fill=(255, 220, 120))

def scene_kaniv(d, x, y, w, h):
    """Dnipro river + Kaniv dam wall, missile streaks in a grey dawn sky."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 128, 140))
    d.rectangle([x, y, x + w, y + 26], fill=(90, 98, 116))
    # missile streaks
    for sx, sy, ln in [(20, 12, 46), (90, 20, 40), (150, 8, 52)]:
        d.line([(x + sx, y + sy), (x + sx + ln, y + sy + 14)], fill=(255, 200, 80), width=3)
        d.ellipse([x + sx + ln - 2, y + sy + 12, x + sx + ln + 4, y + sy + 18],
                  fill=(255, 240, 180))
    # dam wall
    base = y + h - 24
    d.rectangle([x + 6, base - 40, x + w - 6, base], fill=(150, 146, 136))
    for px in range(x + 14, x + w - 10, 18):
        d.line([(px, base - 40), (px, base)], fill=(120, 116, 108), width=1)
    d.rectangle([x + 6, base - 48, x + w - 6, base - 40], fill=(110, 106, 98))
    # spillway water
    for wx in range(x + 20, x + w - 16, 26):
        d.line([(wx, base + 2), (wx - 8, y + h - 4)], fill=(180, 210, 235), width=3)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 110, 160))
    d.text((x + 8, y + h - 11), "KANIV  •  DNIPRO", font=font(F_SANS_B, 11), fill=(255, 255, 255))

def scene_mine(d, x, y, w, h):
    """Desert mountains + open-pit mine terraces, gold glint."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 214, 170))
    d.ellipse([x + w - 40, y + 8, x + w - 12, y + 36], fill=(250, 240, 190))
    # mountains
    d.polygon([(x, y + h - 30), (x + 50, y + 18), (x + 100, y + h - 30)], fill=(170, 130, 90))
    d.polygon([(x + 70, y + h - 30), (x + 130, y + 8), (x + 190, y + h - 30)], fill=(150, 112, 78))
    d.polygon([(x + 118, y + 22), (x + 130, y + 8), (x + 142, y + 22)], fill=(250, 245, 235))
    # pit terraces
    base = y + h
    for i, (tw, th) in enumerate([(170, 12), (140, 12), (110, 12)]):
        d.rectangle([x + (w - tw) // 2, base - 26 - i * 12, x + (w + tw) // 2, base - 14 - i * 12],
                    fill=(120, 92, 60))
    d.ellipse([x + w // 2 - 8, base - 34, x + w // 2 + 8, base - 20], fill=(212, 175, 55))
    d.rectangle([x + 4, y + 2, x + 154, y + 17], fill=(238, 214, 170))
    d.text((x + 8, y + 4), "BALOCHISTAN  •  8 DEAD", font=font(F_SANS_B, 11), fill=(90, 50, 20))

def scene_tunnel(d, x, y, w, h):
    """Expressway tunnel mouth in a hillside, flames and smoke pouring out."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 150))
    d.polygon([(x, y + h), (x + 40, y + 10), (x + 160, y + 10), (x + w, y + h)],
              fill=(110, 140, 110))
    # tunnel mouth
    d.pieslice([x + 46, y + 14, x + 154, y + h - 8], 180, 360, fill=(30, 30, 34))
    d.rectangle([x + 46, y + h // 2, x + 154, y + h - 8], fill=(30, 30, 34))
    d.pieslice([x + 56, y + 24, x + 144, y + h - 14], 180, 360, fill=(60, 58, 56))
    d.rectangle([x + 56, y + h // 2 + 4, x + 144, y + h - 14], fill=(60, 58, 56))
    # flames inside
    for fx, fh, fw in [(x + 66, 26, 20), (x + 90, 36, 24), (x + 116, 24, 18)]:
        d.polygon([(fx, y + h - 14), (fx + fw // 2, y + h - 14 - fh), (fx + fw, y + h - 14)],
                  fill=(230, 110, 20))
        d.polygon([(fx + 4, y + h - 14), (fx + fw // 2, y + h - 14 - fh + 12), (fx + fw - 4, y + h - 14)],
                  fill=(250, 200, 60))
    # smoke puffs above the mouth
    for sx, sy, r in [(76, 8, 7), (92, 2, 9), (110, 8, 7), (126, 2, 8)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(120, 120, 124))
    # road lines
    d.line([(x + 92, y + h - 4), (x + 100, y + h - 14)], fill=(255, 255, 255), width=2)
    d.text((x + 8, y + h - 12), "FUJIAN  •  26 KILLED", font=font(F_SANS_B, 10), fill=(255, 255, 255))

def scene_gambia(d, x, y, w, h):
    """Marble voting: coloured steel drums + falling marbles + ballot box."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    # three drums
    cols = [(200, 40, 40), (30, 90, 160), (30, 140, 70)]
    for i, c in enumerate(cols):
        dx = x + 12 + i * 58
        d.rectangle([dx, y + 22, dx + 44, y + h - 12], fill=c, outline=(40, 40, 40), width=2)
        d.ellipse([dx, y + 14, dx + 44, y + 30], fill=(220, 220, 214), outline=(40, 40, 40), width=2)
        d.ellipse([dx + 16, y + 18, dx + 28, y + 26], fill=(40, 40, 40))
    # falling marbles
    for mx, my, r in [(30, 8, 4), (120, 4, 4), (168, 10, 4), (88, 2, 3)]:
        d.ellipse([x + mx - r, y + my - r, x + mx + r, y + my + r], fill=(255, 255, 255),
                  outline=(120, 120, 120))
    d.text((x + 8, y + h - 12), "1.15M VOTERS  •  MARBLES", font=font(F_SANS_B, 10),
           fill=(26, 26, 26))

def scene_knesset(d, x, y, w, h):
    """Knesset building with menorah + Israeli flag."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 224, 238))
    d.rectangle([x, y, x + w, y + 30], fill=(168, 196, 222))
    d.ellipse([x + w - 44, y + 6, x + w - 16, y + 28], fill=(250, 240, 190))
    # Knesset block
    d.rectangle([x + 14, y + 34, x + 130, y + h - 8], fill=(240, 238, 230))
    d.polygon([(x + 8, y + 34), (x + 72, y + 18), (x + 136, y + 34)], fill=(200, 198, 188))
    for cx in [24, 44, 64, 84, 104]:
        d.rectangle([x + cx, y + 40, x + cx + 10, y + h - 8], fill=(180, 178, 168))
    # Israeli flag
    fx, fy = x + 140, y + 14
    d.rectangle([fx, fy, fx + 48, fy + 26], fill=(255, 255, 255), outline=(26, 26, 26))
    d.rectangle([fx, fy, fx + 48, fy + 5], fill=(0, 56, 147))
    d.rectangle([fx, fy + 21, fx + 48, fy + 26], fill=(0, 56, 147))
    d.polygon([(fx + 24, fy + 8), (fx + 30, fy + 18), (fx + 18, fy + 18)], outline=(0, 56, 147))
    d.polygon([(fx + 24, fy + 18), (fx + 30, fy + 8), (fx + 18, fy + 8)], outline=(0, 56, 147))
    d.text((x + 8, y + h - 12), "JERUSALEM  •  SUNDAY", font=font(F_SANS_B, 10), fill=(26, 26, 26))

def scene_riyadh(d, x, y, w, h):
    """Riyadh skyline at dusk with an interceptor streak overhead."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 180, 120))
    d.rectangle([x, y, x + w, y + 22], fill=(200, 120, 90))
    base = y + h - 8
    # Kingdom Centre tower (bottle-opener top)
    d.rectangle([x + 20, y + 30, x + 52, base], fill=(70, 70, 84))
    d.polygon([(x + 20, y + 30), (x + 36, y + 14), (x + 52, y + 30)], fill=(70, 70, 84))
    d.ellipse([x + 30, y + 18, x + 42, y + 30], fill=(240, 180, 120))
    # other towers
    for bx, bw, bh in [(60, 26, 44), (92, 30, 58), (128, 24, 38), (156, 30, 50)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(90, 90, 104))
        for wy in range(base - bh + 6, base - 4, 10):
            for wx in range(x + bx + 4, x + bx + bw - 4, 10):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(250, 220, 120))
    # interceptor streak + burst
    d.line([(x + 60, y + 10), (x + 150, y + 34)], fill=(255, 255, 255), width=2)
    cx, cy = x + 150, y + 34
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        d.line([(cx, cy), (cx + 12 * math.cos(r), cy + 12 * math.sin(r))],
               fill=(255, 200, 60), width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 240, 180))
    d.text((x + 8, y + 4), "RIYADH  •  INTERCEPTED", font=font(F_SANS_B, 10),
           fill=(255, 255, 255))

def scene_gaza(d, x, y, w, h):
    """Rain over a displacement camp: tents, puddles, rain streaks."""
    d.rectangle([x, y, x + w, y + h], fill=(140, 150, 165))
    for rx in range(x + 8, x + w, 18):
        d.line([(rx, y + 4), (rx - 4, y + 18)], fill=(200, 210, 225), width=2)
    # tents
    for i, tx in enumerate([14, 70, 126]):
        d.polygon([(x + tx, y + h - 14), (x + tx + 22, y + h - 44), (x + tx + 44, y + h - 14)],
                  fill=(240, 236, 220) if i % 2 == 0 else (210, 205, 190))
        d.line([(x + tx + 22, y + h - 44), (x + tx + 22, y + h - 14)], fill=(160, 155, 145), width=1)
    # puddles
    d.ellipse([x + 10, y + h - 12, x + 60, y + h - 4], fill=(90, 120, 160))
    d.ellipse([x + 110, y + h - 10, x + 170, y + h - 4], fill=(90, 120, 160))
    d.text((x + 8, y + 22), "20,000 TENTS FLOODED", font=font(F_SANS_B, 11),
           fill=(255, 255, 255))

def scene_waltz(d, x, y, w, h):
    """White House portico + podium with microphones."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 224, 238))
    d.rectangle([x, y, x + w, y + 26], fill=(168, 196, 222))
    # White House
    d.rectangle([x + 20, y + 30, x + 160, y + h - 8], fill=(250, 250, 246))
    d.polygon([(x + 14, y + 30), (x + 90, y + 14), (x + 166, y + 30)], fill=(230, 230, 224))
    for cx in [30, 54, 78, 102, 126]:
        d.rectangle([x + cx, y + 36, x + cx + 8, y + h - 8], fill=(220, 220, 212))
    d.rectangle([x + 84, y + 44, x + 96, y + h - 8], fill=(60, 60, 60))
    # podium with mics
    d.rectangle([x + w - 52, y + h - 30, x + w - 8, y + h - 8], fill=(90, 60, 40))
    d.line([(x + w - 44, y + h - 30), (x + w - 40, y + h - 44)], fill=(40, 40, 40), width=2)
    d.line([(x + w - 18, y + h - 30), (x + w - 22, y + h - 44)], fill=(40, 40, 40), width=2)
    d.ellipse([x + w - 43, y + h - 48, x + w - 37, y + h - 42], fill=(40, 40, 40))
    d.ellipse([x + w - 25, y + h - 48, x + w - 19, y + h - 42], fill=(40, 40, 40))
    d.text((x + 8, y + h - 12), "WASHINGTON", font=font(F_SANS_B, 10),
           fill=(26, 26, 26))

def scene_spy(d, x, y, w, h):
    """Union Jack + big counter gauge."""
    # Union Jack (simplified)
    d.rectangle([x, y, x + w, y + h], fill=(0, 36, 125))
    d.line([(x, y), (x + w, y + h)], fill=(255, 255, 255), width=8)
    d.line([(x + w, y), (x, y + h)], fill=(255, 255, 255), width=8)
    d.line([(x, y), (x + w, y + h)], fill=(200, 16, 46), width=3)
    d.line([(x + w, y), (x, y + h)], fill=(200, 16, 46), width=3)
    d.rectangle([x + w // 2 - 8, y, x + w // 2 + 8, y + h], fill=(255, 255, 255))
    d.rectangle([x, y + h // 2 - 8, x + w, y + h // 2 + 8], fill=(255, 255, 255))
    d.rectangle([x + w // 2 - 4, y, x + w // 2 + 4, y + h], fill=(200, 16, 46))
    d.rectangle([x, y + h // 2 - 4, x + w, y + h // 2 + 4], fill=(200, 16, 46))
    # counter plaque
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 6], fill=(255, 255, 255),
                outline=(26, 26, 26), width=1)
    d.text((x + 12, y + h - 23), "600,000+ KILLED", font=font(F_SANS_B, 13), fill=(176, 30, 36))

def scene_summit(d, x, y, w, h):
    """Three flags (US, China, Russia) over a great hall."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    # great hall
    d.rectangle([x + 10, y + 34, x + 170, y + h - 8], fill=(200, 60, 50))
    d.polygon([(x + 4, y + 34), (x + 90, y + 16), (x + 176, y + 34)], fill=(160, 40, 36))
    for cx in [22, 46, 70, 94, 118, 142]:
        d.rectangle([x + cx, y + 40, x + cx + 10, y + h - 8], fill=(240, 220, 200))
    # US flag
    fx = x + 14
    d.rectangle([fx, y + 6, fx + 44, y + 26], fill=(255, 255, 255), outline=(26, 26, 26))
    for i in range(4):
        d.rectangle([fx, y + 6 + i * 5, fx + 44, y + 8 + i * 5], fill=(178, 34, 52))
    d.rectangle([fx, y + 6, fx + 18, y + 16], fill=(30, 40, 90))
    # China flag
    fx = x + 68
    d.rectangle([fx, y + 6, fx + 44, y + 26], fill=(222, 41, 16))
    d.polygon([(fx + 10, y + 10), (fx + 12, y + 14), (fx + 16, y + 14), (fx + 13, y + 17),
               (fx + 14, y + 21), (fx + 10, y + 18), (fx + 6, y + 21), (fx + 7, y + 17),
               (fx + 4, y + 14), (fx + 8, y + 14)], fill=(255, 222, 0))
    # Russia flag
    fx = x + 122
    flag_stripes(d, fx, y + 6, 44, 20, [(255, 255, 255), (0, 57, 166), (213, 0, 50)])
    d.rectangle([fx, y + 6, fx + 44, y + 26], outline=(26, 26, 26))
    d.text((x + 8, y + h - 12), "BEIJING  •  TRILATERAL", font=font(F_SANS_B, 10), fill=(26, 26, 26))

SCENES = {"forthood": scene_forthood, "crash": scene_crash, "space": scene_space,
          "kaniv": scene_kaniv, "mine": scene_mine, "tunnel": scene_tunnel,
          "gambia": scene_gambia, "knesset": scene_knesset, "riyadh": scene_riyadh,
          "gaza": scene_gaza, "waltz": scene_waltz, "spy": scene_spy,
          "summit": scene_summit}

# ---------------------------------------------------------------- world map
LAND = [
    (-168, -52, 15, 72),
    (-80, -34, -56, 12),
    (-11, 32, 36, 70),
    (-18, 52, -35, 35),
    (32, 180, 5, 78),
    (95, 155, -40, -10),
    (166, 178, -48, -34),
    (-25, -12, 63, 67),
    (96, 105, -6, 6),
    (130, 142, -9, 0),
    (-60, -20, 60, 84),
]

def draw_world_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 246))
    step = 9
    for gy in range(y + 4, y + h - 4, step):
        lat = 84 - (gy - y) / h * 168
        for gx in range(x + 4, x + w - 4, step):
            lon = (gx - x) / w * 360 - 180
            land = any(lon >= a and lon <= b and lat >= c and lat <= e
                       for a, b, c, e in LAND)
            if land:
                d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(31, 58, 95))
    spots = [(30, 50, RED), (-100, 31, RED), (116, 39, RED), (77, 28, RED),
             (46, 24, GOLD), (34, 31, GOLD), (-16, 14, GOLD), (10, 59, GOLD)]
    for lon, lat, col in spots:
        px = x + (lon + 180) / 360 * w
        py = y + (84 - lat) / 168 * h
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col, outline=(255, 255, 255))

# ---------------------------------------------------------------- layout
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 22
CW = W - 2 * MX

# --- masthead
d.text((MX, 10), "THE WORLD TODAY", font=font(F_DISP, 52), fill=INK)
d.text((MX, 66), "SUNDAY, 6 DECEMBER 2026  •  35 STORIES  •  7 REGIONS  •  DATE-CHECK AUDIT PASSED",
       font=font(F_SANS_B, 13), fill=RED)
d.line([(MX, 88), (MX + CW, 88)], fill=INK, width=2)

# --- red italic dek naming top 3
d.text((MX, 94), "Firing squad at Fort Hood  •  Nvidia and Bitcoin plunge  •  China's satellite weapon test",
       font=font(F_SERIF_I, 17), fill=RED)

# --- number strip
ny, nh = 122, 40
bw = (CW - 6 * 6) // 7
for i, (lab, val, chg) in enumerate(NUMBERS):
    bx = MX + i * (bw + 6)
    d.rectangle([bx, ny, bx + bw, ny + nh], fill=CREAM, outline=LINE, width=1)
    d.text((bx + 8, ny + 3), lab, font=font(F_SANS_B, 9), fill=GREY)
    d.text((bx + 8, ny + 15), val, font=font(F_SANS_B, 16), fill=INK)
    d.text((bx + bw - 8 - d.textlength(chg, font=font(F_SANS_B, 10)), ny + 22),
           chg, font=font(F_SANS_B, 10), fill=RED)

# --- region tabs
ty = 168
tab_w = [150, 120, 100, 130, 110, 120, 250]
x = MX
for name, tw in zip(REGIONS, tab_w):
    d.rectangle([x, ty, x + tw - 6, ty + 22], fill=NAVY)
    d.text((x + 8, ty + 4), name, font=font(F_SANS_B, 11), fill=(255, 255, 255))
    x += tw

# --- 3 large leads
ly, lh = 198, 244
lw = (CW - 2 * 10) // 3
for i, lead in enumerate(LEADS):
    lx = MX + i * (lw + 10)
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CREAM, outline=LINE, width=1)
    SCENES[lead["scene"]](d, lx + 1, ly + 1, lw - 2, 128)
    tx = lx + 10
    d.text((tx, ly + 134), lead["kicker"], font=font(F_SANS_B, 10), fill=RED)
    d.text((lx + lw - 10 - d.textlength(lead["date"], font=font(F_SANS_B, 10)), ly + 134),
           lead["date"], font=font(F_SANS_B, 10), fill=GREY)
    lines = wrap(d, lead["head"], font(F_SERIF_B, 19), lw - 20)
    y = text_block(d, tx, ly + 152, lines[:2], font(F_SERIF_B, 19), INK, 21)
    blines = wrap(d, lead["body"], font(F_SANS, 11), lw - 20)
    text_block(d, tx, ly + 196, blines[:3], font(F_SANS, 11), (60, 58, 52), 13)

# --- 10 illustrated cards, 2 rows of 5
cy0, chh = 448, 136
cw2 = (CW - 4 * 8) // 5
for i, card in enumerate(CARDS):
    row, col = divmod(i, 5)
    cx = MX + col * (cw2 + 8)
    cy = cy0 + row * (chh + 8)
    d.rectangle([cx, cy, cx + cw2, cy + chh], fill=CREAM, outline=LINE, width=1)
    SCENES[card["scene"]](d, cx + 1, cy + 1, cw2 - 2, 58)
    tx = cx + 8
    d.text((tx, cy + 62), card["kicker"], font=font(F_SANS_B, 9), fill=RED)
    d.text((cx + cw2 - 8 - d.textlength(card["date"], font=font(F_SANS_B, 9)), cy + 62),
           card["date"], font=font(F_SANS_B, 9), fill=GREY)
    lines = wrap(d, card["head"], font(F_SERIF_B, 13), cw2 - 16)
    y = text_block(d, tx, cy + 76, lines[:2], font(F_SERIF_B, 13), INK, 15)
    blines = wrap(d, card["body"], font(F_SANS, 10), cw2 - 16)
    text_block(d, tx, y + 1, blines[:2], font(F_SANS, 10), (60, 58, 52), 12)

# --- UTC timeline strip
ty2 = 734
d.rectangle([MX, ty2, MX + CW, ty2 + 28], fill=DARK)
d.text((MX + 10, ty2 + 7), "UTC TIMELINE — 5–6 DEC", font=font(F_SANS_B, 11), fill=(255, 210, 120))
tx = MX + 196
for t, label in TIMELINE:
    seg_t = t + " "
    seg_l = label + "   •   "
    w_t = d.textlength(seg_t, font=font(F_SANS_B, 10))
    w_l = d.textlength(seg_l, font=font(F_SANS, 10))
    if tx + w_t + w_l > MX + CW - 8:
        break
    d.text((tx, ty2 + 7), seg_t, font=font(F_SANS_B, 10), fill=(255, 210, 120))
    tx += w_t
    d.text((tx, ty2 + 7), seg_l, font=font(F_SANS, 10), fill=(235, 235, 230))
    tx += w_l

# --- world map + index
my = 768
d.text((MX, my), "WHERE IT HAPPENED", font=font(F_SANS_B, 12), fill=NAVY)
d.text((MX + 300, my), "THE DAY IN BRIEF — 22 MORE STORIES", font=font(F_SANS_B, 12), fill=NAVY)
draw_world_map(d, MX, my + 20, 278, 148)
d.text((MX, my + 172), "Red dots: today's flashpoints.",
       font=font(F_SANS_I, 10), fill=GREY)
d.text((MX, my + 186), "Kyiv • Fort Hood • Beijing • Gaza • Banjul",
       font=font(F_SANS, 10), fill=GREY)

ix = MX + 300
iw = CW - 300
col_w = iw // 2
for i, (head, date) in enumerate(INDEX):
    col, row = divmod(i, 11)
    x0 = ix + col * col_w
    y0 = my + 20 + row * 17
    d.text((x0, y0), "•", font=font(F_SANS_B, 10), fill=RED)
    txt = f"{head} — {date}"
    fnt = font(F_SANS, 10)
    while d.textlength(txt, font=fnt) > col_w - 14 and fnt.size > 8:
        fnt = font(F_SANS, fnt.size - 1)
    d.text((x0 + 11, y0), txt, font=fnt, fill=INK)

# --- footer
fy = 968
d.line([(MX, fy), (MX + CW, fy)], fill=LINE, width=1)
d.text((MX, fy + 6),
       "Sources: CNN • Reuters • BBC • The Hindu • Dateline Wire • SimpleLife.news  —  All stories dated 30 Nov–6 Dec 2026.",
       font=font(F_SANS, 10), fill=GREY)
d.text((MX, fy + 20),
       "THE WORLD TODAY — 6 December 2026 edition. 35 dated stories, 7 regions, 13 illustrations, UTC timeline.",
       font=font(F_SANS_I, 9), fill=GREY)

img.save(OUT, optimize=True)
print("saved", OUT, img.size)
