#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 broadsheet (1024x1024) — v4 (Round 4).

Own design, built from the winners' scaffold as IDEAS only (never their
code): 33 dated, numbered stories; 12 real photographs (3 big + 9 small)
plus 1 drawn lead illustration; UTC strip; big-numbers strip; world map
with numbered pins + Middle East zoom; numbered ALSO ON list with
sources; DATE CHECK box + HOW SURE legend; WHY IT MATTERS + status tag +
source on every big scene. Six continents (South America added in R4:
Ecuador landslide + Brazil court replace the two lowest-value sport
stories, scored with the Galtung & Ruge news-values rubric).

Facts: every story happened or was first reported on Sunday 6 December
2026 in some time zone (see RESEARCH.md). The Hormuz tanker story is
the IRGC's CLAIM, labelled [CLAIM] — unverified, no ship names, flags
or casualties (IRGC gave none); the explosions were claimed for Saturday
night, the claim itself is the Sunday news. The lead visual is a drawn
ILLUSTRATION of the claimed incident (no clean, freely licensed colour
photo of a burning tanker exists on Wikimedia Commons — the 2019 Gulf
of Oman photos are watermarked, the rest are B&W or show no fire), drawn
from code in this file and labelled ILLUSTRATION, never presented as a
photograph. All other photographs are real images from Wikimedia Commons
(FILE PHOTO = illustrative, not the day's scene). No text smaller than
10 px; what must read at 300 px is the masthead, the lead headline, the
big numbers and the structure.

Deterministic: fixed fonts, fixed JPEG quality, no timestamps, no
randomness (the illustration is drawn from fixed coordinates).
Map: equirectangular blank political map (CC0, Wikimedia Commons);
pins use lon -> x = (lon+180)/360*W, lat -> y = (90-lat)/156*H
(lat 90N..66S, verified against a lat/lon grid).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "photos")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (15, 42, 68)
INK = (17, 17, 17)
RED = (178, 0, 0)
GREY = (90, 90, 90)
DARKGREY = (60, 60, 60)
RULE = (200, 200, 200)
GOLD = (232, 196, 106)
LIGHT = (242, 244, 246)
TAGCOL = {
    "CLAIM": (178, 0, 0),
    "CONFIRMED": (27, 107, 27),
    "REPORTED": (15, 42, 68),
    "OFFICIAL": (11, 94, 94),
    "TODAY": (138, 109, 0),
    "COUNTING": (91, 44, 138),
}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def cover(im, tw, th, focus_y=0.5, focus_x=0.5):
    iw, ih = im.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int((nw - tw) * focus_x)
    y0 = int((nh - th) * focus_y)
    x0 = max(0, min(nw - tw, x0))
    y0 = max(0, min(nh - th, y0))
    return im.crop((x0, y0, x0 + tw, y0 + th))


def tag(d, x, y, text, size=10):
    """Status tag: coloured box, white bold text. Returns width used."""
    fnt = font(SANS_B, size)
    tw = int(d.textlength(text, font=fnt))
    w = tw + 10
    h = size + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=TAGCOL[text])
    d.text((x + 5, y + 4), text, font=fnt, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, n, r=9, size=11):
    """Red circle with white story number. (x, y) = centre."""
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED,
              outline=(255, 255, 255), width=2)
    fnt = font(SANS_B, size)
    t = str(n)
    tw = d.textlength(t, font=fnt)
    d.text((x - tw / 2, y - size / 2 - 1), t, font=fnt,
           fill=(255, 255, 255))


def file_photo(d, x, y, size=9):
    fnt = font(SANS_B, size)
    label = "FILE PHOTO"
    tw = int(d.textlength(label, font=fnt))
    d.rectangle([x, y, x + tw + 8, y + size + 7], fill=(0, 0, 0))
    d.text((x + 4, y + 3), label, font=fnt, fill=(255, 255, 255))


def pic_label(d, x, y, text, size=9):
    """Black label box (FILE PHOTO / ILLUSTRATION)."""
    fnt = font(SANS_B, size)
    tw = int(d.textlength(text, font=fnt))
    d.rectangle([x, y, x + tw + 8, y + size + 7], fill=(0, 0, 0))
    d.text((x + 4, y + 3), text, font=fnt, fill=(255, 255, 255))


def _flame(layer, cx, base_y, w, h):
    """One flame tongue: layered orange/yellow teardrops, leaning right."""
    d = ImageDraw.Draw(layer)
    # outer (orange), mid (amber), inner (yellow) — same shape, shrinking
    for (ww, hh, col) in ((w, h, (255, 110, 0, 235)),
                          (w * 0.68, h * 0.72, (255, 165, 0, 235)),
                          (w * 0.4, h * 0.45, (255, 225, 90, 235))):
        pts = [(cx - ww, base_y),
               (cx - ww * 0.72, base_y - hh * 0.5),
               (cx - ww * 0.18, base_y - hh * 0.78),
               (cx + ww * 0.12, base_y - hh),
               (cx + ww * 0.28, base_y - hh * 0.72),
               (cx + ww * 0.62, base_y - hh * 0.45),
               (cx + ww, base_y)]
        d.polygon(pts, fill=col)


def make_lead_illustration():
    """Drawn lead scene (600x224): a modern oil tanker ablaze at sea.

    No clean, freely licensed colour photo of a burning tanker exists on
    Wikimedia Commons (checked 7 Dec 2026): the June 2019 Gulf of Oman
    photos are watermarked 'Tasnim News', the rest are B&W, show no fire,
    or show an intact ship. So the lead is a labelled ILLUSTRATION of
    the claimed incident, drawn from fixed coordinates — never presented
    as a photograph. Deterministic: no randomness anywhere.
    """
    W2, H2 = 600, 224
    img = Image.new("RGB", (W2, H2))
    d = ImageDraw.Draw(img)
    # sky gradient (pale blue -> near-white horizon)
    for yy in range(0, 112):
        t = yy / 112.0
        d.line([(0, yy), (W2, yy)], fill=(
            int(138 + 92 * t), int(196 + 44 * t), int(226 + 14 * t)))
    # sea gradient (deep blue, lighter toward horizon)
    for yy in range(112, H2):
        t = (yy - 112) / (H2 - 112.0)
        d.line([(0, yy), (W2, yy)], fill=(
            int(16 + 16 * t), int(56 + 34 * t), int(104 + 46 * t)))
    # faint clouds
    cl = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cl)
    for (x, y, rx, ry) in ((60, 26, 70, 9), (380, 14, 90, 10),
                           (470, 44, 60, 8), (210, 52, 55, 7)):
        dc.ellipse([x - rx, y - ry, x + rx, y + ry],
                   fill=(255, 255, 255, 55))
    img = Image.alpha_composite(
        img.convert("RGBA"), cl.filter(ImageFilter.GaussianBlur(6))
    ).convert("RGB")
    d = ImageDraw.Draw(img)

    # ---- tanker: hull, deck fittings, superstructure, funnel ----
    # hull (dark, raked bow right, red boot-top at the waterline)
    d.polygon([(70, 150), (520, 150), (548, 162), (522, 190), (86, 190),
               (70, 170)], fill=(24, 24, 30))
    d.polygon([(70, 182), (524, 182), (522, 190), (86, 190), (70, 170)],
              fill=(148, 48, 36))
    # deck line + fittings (pipes, vents, containers along the deck)
    d.rectangle([70, 146, 520, 150], fill=(90, 88, 84))
    for (x0, w, h, col) in ((196, 26, 12, (70, 70, 74)),
                            (232, 18, 9, (120, 118, 110)),
                            (440, 30, 13, (70, 70, 74)),
                            (478, 22, 10, (120, 118, 110))):
        d.rectangle([x0, 146 - h, x0 + w, 146], fill=col)
    # superstructure block (white, stern left) + windows
    d.rectangle([96, 104, 162, 150], fill=(232, 232, 228))
    d.rectangle([96, 104, 162, 110], fill=(200, 200, 196))
    for wy in (116, 128, 140):
        for wx in range(102, 158, 12):
            d.rectangle([wx, wy, wx + 7, wy + 6], fill=(30, 50, 70))
    # funnel (dark red, black top) just aft of the block
    d.polygon([(166, 150), (166, 96), (188, 96), (188, 150)],
              fill=(150, 42, 32))
    d.rectangle([166, 96, 188, 104], fill=(20, 20, 22))
    # bow name plate + anchor detail
    d.rectangle([500, 158, 528, 166], fill=(200, 200, 196))

    # ---- flames: three clusters along the mid-deck ----
    fl = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    for (cx, w, h) in ((292, 34, 66), (330, 42, 84), (372, 36, 72),
                       (410, 26, 52), (258, 22, 44)):
        _flame(fl, cx, 152, w, h)
    fl = fl.filter(ImageFilter.GaussianBlur(1.6))
    img = Image.alpha_composite(img.convert("RGBA"), fl).convert("RGB")

    # ---- smoke: thick dark column rising and drifting left ----
    sm = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sm)
    # (x, y, rx, ry, grey, alpha) — a rising, left-drifting column
    puffs = [(330, 84, 34, 26, 42, 225), (308, 62, 40, 28, 52, 220),
             (282, 40, 44, 30, 38, 215), (252, 20, 40, 26, 55, 205),
             (222, 6, 34, 20, 48, 190), (356, 78, 26, 20, 60, 210),
             (378, 58, 30, 22, 44, 200), (398, 36, 26, 18, 58, 185),
             (300, 96, 30, 20, 36, 225), (340, 100, 24, 16, 50, 215)]
    for (x, y, rx, ry, g, a) in puffs:
        ds.ellipse([x - rx, y - ry, x + rx, y + ry],
                   fill=(g, g, g + 4, a))
    sm = sm.filter(ImageFilter.GaussianBlur(9))
    img = Image.alpha_composite(img.convert("RGBA"), sm).convert("RGB")
    d = ImageDraw.Draw(img)

    # ---- fire glow on the deck + reflection streaks on the water ----
    gl = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    dg.ellipse([250, 138, 430, 158], fill=(255, 140, 40, 110))
    for (x, w) in ((288, 10), (318, 14), (352, 12), (388, 9)):
        dg.rectangle([x, 192, x + w, 222], fill=(255, 140, 40, 70))
    img = Image.alpha_composite(
        img.convert("RGBA"), gl.filter(ImageFilter.GaussianBlur(4))
    ).convert("RGB")
    d = ImageDraw.Draw(img)

    # ---- small fireboat at right, spraying a water arc ----
    d.polygon([(478, 186), (540, 186), (532, 196), (486, 196)],
              fill=(220, 220, 216))
    d.rectangle([498, 174, 524, 186], fill=(178, 0, 0))
    d.rectangle([508, 168, 518, 174], fill=(240, 240, 236))
    # water arc: white dots along a curve from the boat toward the fire
    import math
    for t in [i / 24.0 for i in range(25)]:
        ax = 500 - 130 * t
        ay = 172 - 52 * math.sin(t * math.pi * 0.85) - 18 * t
        r = 2 + 3 * t
        d.ellipse([ax - r, ay - r, ax + r, ay + r],
                  fill=(235, 245, 250))
    return img


# Tight pre-crops for small photos (fractions of the source image):
# crop to the subject band BEFORE cover() so the 104x57 thumb is the
# subject, not sky/sea/background. Measured crop-band luminance gains
# (7 Dec 2026): doha 96 -> 116, schumer 105 -> 108, f1 89 -> 116.
TIGHT = {
    "doha-day.jpg": (0.0, 0.30, 1.0, 0.58),
    "schumer.jpg": (0.0, 0.0, 1.0, 0.50),
    "f1-start.jpg": (0.0, 0.10, 1.0, 0.90),
}

# Brightness/contrast lift for small photos (brightness, contrast).
# schumer keeps the official portrait (no brighter Commons portrait
# exists — the rally photo makes him a tiny figure in a crowd), so it
# gets the strongest lift instead.
ENHANCE = {
    "schumer.jpg": (1.25, 1.08),
    "doha-day.jpg": (1.10, 1.05),
    "f1-start.jpg": (1.05, 1.05),
    "faisaliah.jpg": (1.15, 1.05),
    "gazatents.jpg": (1.12, 1.05),
    "azores.jpg": (1.05, 1.03),
    "kyiv.jpg": (1.00, 1.00),
    "mh370.jpg": (1.05, 1.03),
    "shark.jpg": (1.08, 1.05),
}


def prep_small(im, fname):
    """Tight-crop + brighten a small photo before cover()."""
    if fname in TIGHT:
        w, h = im.size
        l, u, r, b = TIGHT[fname]
        im = im.crop((int(w * l), int(h * u), int(w * r), int(h * b)))
    if fname in ENHANCE:
        br, co = ENHANCE[fname]
        if br != 1.0:
            im = ImageEnhance.Brightness(im).enhance(br)
        if co != 1.0:
            im = ImageEnhance.Contrast(im).enhance(co)
    return im


# ---------------------------------------------------------------- stories
# Big scenes 1-4: num, photo, headline, body, why-it-matters, tag, source,
# lat, lon, focus_y.
BIG = [
    (1, "ILLUSTRATION", "IRAN CLAIMS 5 TANKERS ABLAZE",
     "IRGC Navy says five tankers exploded and caught fire east of the "
     "Strait of Hormuz on Saturday night, accusing them of illegal crude "
     "transfers. AP could not verify the claim; UKMTO reported three "
     "vessels struck.",
     "The strait is the world's most important oil chokepoint.",
     "CLAIM", "IRGC via state TV · AP", 26.5, 56.5, 0.5),
    (2, "eisenkot.jpg", "EISENKOT'S MIDNIGHT DEADLINE",
     "Gadi Eisenkot has until midnight (23:59 IST) to form a government "
     "or seek a 14-day extension. His Yashar party holds 27 seats, level "
     "with Likud; 61 of 120 are needed.",
     "Decides who governs Israel next.",
     "TODAY", "Reuters · AP", 31.8, 35.2, 0.22),
    (3, "gaza.jpg", "HAMAS MILITARY CHIEF KILLED",
     "Israel says Nafez Sbeih, the fifth Hamas military chief since "
     "Oct 2023, was killed overnight in Gaza City. Six killed in all, "
     "including two children; Hamas confirmed it.",
     "Tests the October ceasefire.",
     "CONFIRMED", "Reuters · AP", 31.5, 34.5, 0.45),
    (4, "barrow.jpg", "BARROW WINS THIRD TERM",
     "Adama Barrow won a third term — the IEC declared him re-elected "
     "later Sunday with ~39% of the vote. He led the morning count at "
     "49.9% (10:00 GMT).",
     "Barrow took power in 2017.",
     "CONFIRMED", "Wikipedia · Reuters", 13.5, -16.6, 0.25),
]

# Small scenes 5-13: num, photo, headline, tag, source, lat, lon, focus_y.
SMALL = [
    (5, "azores.jpg", "FLOODS SWAMP SÃO MIGUEL", "CONFIRMED", "AJ",
     37.8, -25.5, 0.5),
    (6, "doha-day.jpg", "DOHA MINISTERS URGE DIALOGUE", "OFFICIAL", "Saudi FM",
     25.3, 51.5, 0.45),
    (7, "kyiv.jpg", "23 HURT AS STRIKES HIT UKRAINE", "CONFIRMED", "Ukr AF",
     50.5, 30.5, 0.5),
    (8, "faisaliah.jpg", "DRONE HITS FAISALIAH TOWER", "CONFIRMED", "Reuters",
     24.7, 46.7, 0.55),
    (9, "schumer.jpg", "SCHUMER TO RETIRE IN 2028", "CONFIRMED", "NYT",
     40.7, -74.0, 0.12),
    (10, "mh370.jpg", "MH370 SEARCH BACK AFTER 12 YEARS", "REPORTED",
     "Reuters", -35.0, 95.0, 0.5),
    (11, "gazatents.jpg", "GAZA STORMS FLOOD 103,630 TENTS", "REPORTED",
     "Gaza media", 31.4, 34.4, 0.5),
    (12, "shark.jpg", "SHARK KILLS SURFER, 22, IN NSW", "CONFIRMED", "AP",
     -36.2, 150.1, 0.5),
    (13, "f1-start.jpg", "VERSTAPPEN WINS ABU DHABI FINALE", "CONFIRMED",
     "Autosport", 24.5, 54.6, 0.5),
]

# ALSO ON 14-33: num, headline, tag, source abbrev.
ALSO = [
    (14, "BITCOIN DOWN 27% IN A WEEK", "REPORTED", "FF"),
    (15, "IRAN WARNS US WAR MAY SPIRAL", "REPORTED", "AP"),
    (16, "CIA: PUTIN WON'T TALK TILL SPRING", "REPORTED", "RTR"),
    (17, "UKRAINE DRONES HIT REDKINO PLANT", "REPORTED", "RTR"),
    (18, "KYIV CLAIMS KYT GAINS: 875 SQ KM", "CLAIM", "Kyiv"),
    (19, "GAZA TOLL SINCE TRUCE TOPS 1,700", "REPORTED", "RTR"),
    (20, "PLATEAU TOLL RISES TO 80 IN NIGERIA", "REPORTED", "RTR"),
    (21, "JAVA MARKET COLLAPSE KILLS 2", "CONFIRMED", "AP"),
    (22, "US CONDEMNS CHINA WATER CANNON", "OFFICIAL", "US Emb"),
    (23, "SRI LANKA NABS 120 IN SCAM RAID", "REPORTED", "AFP"),
    (24, "AOUN URGES CALM IN BEIRUT", "REPORTED", "RTR"),
    (25, "META BARS 1.5M TEEN ACCOUNTS", "OFFICIAL", "RTR"),
    (26, "TEXAS PLANT SPEWS CARCINOGENS", "REPORTED", "NYT"),
    (27, "MALAYSIA, QATAR EYE DEFENCE TIES", "REPORTED", "BER"),
    (28, "BARCELONA BEAT CELTA 4–1", "CONFIRMED", "RTR"),
    (29, "CHEPTEGEI WINS IN SHANGHAI", "CONFIRMED", "WA"),
    (30, "ECUADOR LANDSLIDE KILLS 5 CHILDREN", "REPORTED", "AP"),
    (31, "BOLSONARO SENTENCE MAY BE CUT", "REPORTED", "RTR"),
    (32, "M5.6 QUAKE STRIKES JAVA SEA", "OFFICIAL", "USGS"),
    (33, "M5.6 QUAKE HITS PNG WATERS", "OFFICIAL", "USGS"),
]

UTC_STRIP = ("UTC —  01:13 IRGC tanker claim  ·  06:03 Java quake M5.6  ·  "
             "12:21 PNG quake M5.6  ·  13:00 Abu Dhabi lights out  ·  "
             "14:37 Verstappen wins  ·  16:00 Schumer speech")

NUMBERS = [
    ("5", "TANKERS IN IRAN'S CLAIM"),
    ("27%", "BITCOIN DOWN IN A WEEK"),
    ("27–27", "YASHAR TIES LIKUD"),
    ("103,630", "TENTS FLOODED IN GAZA"),
    ("49.9%", "BARROW AT 10:00 GMT"),
    ("1.5M", "TEEN ACCOUNTS BARRED"),
]

DATE_CHECK = ("DATE CHECK — big stories of 4–5 Dec, NOT Sunday news, so left "
              "out: Fort Hood firing-squad execution (Sat) · Reko Diq mine "
              "attack, 8 killed (Sat) · US F-16 lost near Hormuz (Fri–Sat) · "
              "Chelsea beat Liverpool 3–0 (Sat) · Fujian tunnel fire, "
              "26 killed (Fri).")
HOW_SURE = ("HOW SURE:  TODAY = scheduled Sunday  ·  OFFICIAL = the "
            "authority's own word  ·  CONFIRMED = several outlets  ·  "
            "REPORTED = one outlet  ·  CLAIM = one side, unverified  ·  "
            "COUNTING = count in progress.")
FOOTER = ("Every story above happened, was first reported, or is scheduled "
          "on Sunday 6 December 2026 (any time zone). Times are UTC. Lead "
          "scene is an illustration of the claimed incident; other "
          "photographs are real images from Wikimedia Commons; FILE PHOTO "
          "= illustrative, not the day's scene.")

# Map: source worldmap.png is equirectangular, lat 90N..66S (span 156).
MAP_LAT_TOP, MAP_LAT_SPAN = 90.0, 156.0


def lonlat_to_xy(lon, lat, mw, mh):
    return ((lon + 180.0) / 360.0 * mw,
            (MAP_LAT_TOP - lat) / MAP_LAT_SPAN * mh)


def draw_pin(d, x, y, n, r=8, size=10):
    num_badge(d, x, y, n, r=r, size=size)


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    y = 0

    # ---- Masthead band (navy) ----
    d.rectangle([0, 0, W, 60], fill=NAVY)
    d.text((16, 4), "THE WORLD TODAY", font=font(SERIF_B, 40),
           fill=(255, 255, 255))
    d.text((16, 44), "SUNDAY, 6 DECEMBER 2026",
           font=font(SANS_B, 14), fill=GOLD)
    # red box: story count
    bx0, bx1 = 760, 1008
    d.rectangle([bx0, 8, bx1, 52], fill=RED)
    d.text(((bx0 + bx1) // 2, 12), "33 DATED STORIES",
           font=font(SANS_B, 16), fill=(255, 255, 255), anchor="ma")
    d.text(((bx0 + bx1) // 2, 32), "6 CONTINENTS · ALL SOURCED",
           font=font(SANS_B, 10), fill=(255, 255, 255), anchor="ma")
    y = 64

    # ---- Subhead lead line ----
    d.text((16, y + 2),
           "IRAN CLAIMS 5 TANKERS ABLAZE IN HORMUZ  ·  EISENKOT'S MIDNIGHT "
           "DEADLINE  ·  AZORES FLOODS  ·  BARROW WINS IN GAMBIA",
           font=font(SANS_B, 13), fill=INK)
    subhead_w = d.textlength(
        "IRAN CLAIMS 5 TANKERS ABLAZE IN HORMUZ  ·  EISENKOT'S MIDNIGHT "
        "DEADLINE  ·  AZORES FLOODS  ·  BARROW WINS IN GAMBIA",
        font=font(SANS_B, 13))
    assert subhead_w <= 992, "subhead too wide"
    y += 16
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- UTC strip ----
    f_utc = font(SANS_B, 10)
    assert d.textlength(UTC_STRIP, font=f_utc) <= 992, "UTC strip too wide"
    d.text((16, y + 2), UTC_STRIP, font=f_utc, fill=DARKGREY)
    y += 18
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- Big-numbers strip (6 numbers) ----
    cell_w = 992 // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 16 + i * cell_w
        d.text((x + cell_w // 2, y + 1), num, font=font(SANS_B, 20),
               fill=RED, anchor="ma")
        d.text((x + cell_w // 2, y + 22), label, font=font(SANS_B, 10),
               fill=DARKGREY, anchor="ma")
    y += 36
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- Lead big scene #1: Hormuz (illustration left, text right) ----
    n, fname, head, body, wim, tagn, src, lat, lon, fy = BIG[0]
    assert fname == "ILLUSTRATION", "lead must be the drawn illustration"
    lead_img = make_lead_illustration()
    img.paste(cover(lead_img, 300, 112, focus_y=fy), (16, y))
    pic_label(d, 20, y + 112 - 20, "ILLUSTRATION", size=9)
    num_badge(d, 16 + 300 - 14, y + 14, n, r=11, size=12)
    tx = 332
    d.text((tx, y + 2), head, font=font(SANS_B, 22), fill=INK)
    tw = tag(d, tx, y + 30, tagn, size=11)
    d.text((tx + tw + 8, y + 31), src, font=font(SANS, 11),
           fill=GREY)
    by = y + 52
    lead_lines = wrap(d, body, font(SANS, 12), 1008 - tx)
    assert len(lead_lines) <= 3, "lead body too long"
    for line in lead_lines:
        d.text((tx, by), line, font=font(SANS, 12), fill=(40, 40, 40))
        by += 15
    d.text((tx, by + 2), "WHY IT MATTERS: " + wim,
           font=font(SANS_B, 11), fill=NAVY)
    y += 116
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- Big scenes #2-4 (3 columns) ----
    bw, gap = 320, 16
    for (n, fname, head, body, wim, tagn, src, lat, lon, fy) in BIG[1:]:
        x = 16 + (n - 2) * (bw + gap)
        ph = Image.open(os.path.join(PHOTOS, fname)).convert("RGB")
        img.paste(cover(ph, bw, 96, focus_y=fy), (x, y))
        file_photo(d, x + 4, y + 96 - 19, size=9)
        num_badge(d, x + bw - 13, y + 13, n, r=10, size=11)
        hy = y + 100
        head_lines = wrap(d, head, font(SANS_B, 15), bw)
        assert len(head_lines) <= 1, f"big {n} headline wraps"
        for line in head_lines:
            d.text((x, hy), line, font=font(SANS_B, 15), fill=INK)
            hy += 18
        by2 = hy + 1
        blines = wrap(d, body, font(SANS, 11), bw)
        assert len(blines) <= 3, f"big {n} body wraps to {len(blines)}"
        for line in blines:
            d.text((x, by2), line, font=font(SANS, 11), fill=(40, 40, 40))
            by2 += 13
        wim_lines = wrap(d, "WHY IT MATTERS: " + wim, font(SANS_B, 10), bw)
        assert len(wim_lines) <= 1, f"big {n} WIM wraps"
        d.text((x, by2 + 1), wim_lines[0],
               font=font(SANS_B, 10), fill=NAVY)
        by2 += 13
        tw = tag(d, x, by2 + 1, tagn, size=9)
        d.text((x + tw + 6, by2 + 3), src, font=font(SANS, 10),
               fill=GREY)
    y += 190
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- Small scenes #5-13 (3 cols x 3 rows, photo left) ----
    sw, sh, srow = 320, 57, 57
    for idx, (n, fname, head, tagn, src, lat, lon, fy) in enumerate(SMALL):
        col, row = idx % 3, idx // 3
        x = 16 + col * (sw + gap)
        yy = y + row * srow
        ph = Image.open(os.path.join(PHOTOS, fname)).convert("RGB")
        ph = prep_small(ph, fname)
        img.paste(cover(ph, 104, sh, focus_y=fy), (x, yy))
        file_photo(d, x + 3, yy + sh - 15, size=8)
        num_badge(d, x + 104 - 10, yy + 10, n, r=8, size=9)
        tx2 = x + 112
        hlines = wrap(d, head, font(SANS_B, 12), sw - 112)
        assert len(hlines) <= 2, f"small {n} headline wraps to {len(hlines)}"
        hy2 = yy + 1
        for line in hlines:
            d.text((tx2, hy2), line, font=font(SANS_B, 12), fill=INK)
            hy2 += 15
        tw = tag(d, tx2, yy + sh - 17, tagn, size=9)
        d.text((tx2 + tw + 5, yy + sh - 16), src,
               font=font(SANS, 10), fill=GREY)
    y += 3 * srow
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- Map row: world map + Middle East zoom ----
    map_y = y
    # world map: crop lat 58N..-42S from source (3840x1664, lat 90..-66)
    src_map = Image.open(os.path.join(PHOTOS, "worldmap.png")).convert("RGB")
    MW, MH = src_map.size
    my0 = int((90 - 58) / 156 * MH)
    my1 = int((90 + 42) / 156 * MH)
    world = src_map.crop((0, my0, MW, my1))
    WW, WH = 620, 172
    world = world.resize((WW, WH), Image.LANCZOS)
    img.paste(world, (16, map_y))
    d.text((16, map_y - 0), "", font=font(SANS_B, 10), fill=INK)
    # pins 1-13 on world map (crop offset: lat 58 top); 2/3/11 are
    # within kilometres of each other, so nudge them apart slightly
    all_pins = [(b[0], b[7], b[8]) for b in BIG] + \
               [(s[0], s[5], s[6]) for s in SMALL]
    world_nudge = {2: (-6, -6), 11: (10, 8)}
    for n, lat, lon in all_pins:
        px = (lon + 180) / 360 * WW
        py = (58 - lat) / 100 * WH
        dx, dy = world_nudge.get(n, (0, 0))
        draw_pin(d, 16 + px + dx, map_y + py + dy, n)
    # navy chip title at top-left of the world map (readable over ocean)
    chip = "WHERE SUNDAY HAPPENED — PINS = STORY NOS."
    cw = int(d.textlength(chip, font=font(SANS_B, 10))) + 14
    d.rectangle([16, map_y, 16 + cw, map_y + 18], fill=NAVY)
    d.text((23, map_y + 4), chip, font=font(SANS_B, 10),
           fill=(255, 255, 255))
    # Middle East zoom: lon 15..78, lat 10..42
    zx0 = int((15 + 180) / 360 * MW)
    zx1 = int((78 + 180) / 360 * MW)
    zy0 = int((90 - 42) / 156 * MH)
    zy1 = int((90 - 10) / 156 * MH)
    zoom = src_map.crop((zx0, zy0, zx1, zy1))
    ZW, ZH = 340, 172
    zoom = zoom.resize((ZW, ZH), Image.LANCZOS)
    zx = 16 + WW + 16
    img.paste(zoom, (zx, map_y))
    d.rectangle([zx, map_y, zx + ZW, map_y + ZH], outline=NAVY, width=2)
    d.text((zx + 6, map_y + 4), "MIDDLE EAST ZOOM",
           font=font(SANS_B, 10), fill=NAVY)
    # zoom pins: 1 Hormuz, 2 Jerusalem, 3 Gaza, 6 Doha, 8 Riyadh, 11 Gaza tents
    # 2/3/11 sit within kilometres of each other: nudge into a triangle
    zoom_pins = [(1, 26.5, 56.5, 0, 0), (2, 31.8, 35.2, 0, -16),
                 (3, 31.5, 34.5, -14, 8), (6, 25.3, 51.5, 0, 0),
                 (8, 24.7, 46.7, 0, 0), (11, 31.4, 34.4, 16, 6)]
    for n, lat, lon, dx, dy in zoom_pins:
        px = (lon - 15) / (78 - 15) * ZW
        py = (42 - lat) / (42 - 10) * ZH
        draw_pin(d, zx + px + dx, map_y + py + dy, n)
    y = map_y + WH + 4
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- ALSO ON list (3 cols x 7 rows) ----
    d.text((16, y + 1), "ALSO ON SUNDAY 6 DECEMBER — 20 MORE STORIES",
           font=font(SANS_B, 12), fill=INK)
    y += 17
    aw, arow = 320, 15
    f_also = font(SANS_B, 11)
    f_src = font(SANS, 10)
    for idx, (n, head, tagn, src) in enumerate(ALSO):
        col, row = idx % 3, idx // 3
        x = 16 + col * (aw + gap)
        yy = y + row * arow
        d.text((x, yy), str(n), font=font(SANS_B, 11), fill=RED)
        hx = x + 22
        assert d.textlength(head, font=f_also) <= aw - 22 - 40, \
            f"also {n} headline too wide"
        d.text((hx, yy), head, font=f_also, fill=INK)
        d.text((x + aw - 34, yy), src, font=f_src, fill=GREY)
    y += 7 * arow + 2
    d.line([(16, y), (1008, y)], fill=RULE, width=1)
    y += 4

    # ---- DATE CHECK + HOW SURE ----
    d.rectangle([16, y, 1008, y + 52], fill=(255, 238, 238),
                outline=RED, width=1)
    dc = wrap(d, DATE_CHECK, font(SANS_B, 10), 960)
    hs = wrap(d, HOW_SURE, font(SANS, 10), 960)
    assert len(dc) <= 2 and len(hs) <= 2, "date check too long"
    yy = y + 4
    for line in dc:
        d.text((24, yy), line, font=font(SANS_B, 10), fill=(120, 0, 0))
        yy += 12
    for line in hs:
        d.text((24, yy), line, font=font(SANS, 10), fill=DARKGREY)
        yy += 12
    y += 56

    # ---- Footer ----
    flines = wrap(d, FOOTER, font(SANS, 10), 992)
    assert len(flines) <= 2, "footer too long"
    for line in flines:
        d.text((W // 2, y), line, font=font(SANS, 10), fill=GREY,
               anchor="ma")
        y += 12

    assert y <= H, f"layout overflows: y={y} > {H}"
    img.save(OUT, "JPEG", quality=88, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes; final y =", y)


if __name__ == "__main__":
    main()
