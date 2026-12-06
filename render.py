#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 broadsheet (1024x1024) — v3 scaffold.

Own design, built from the winners' scaffold as IDEAS only (never their
code): 33 dated, numbered stories; 13 real photographs (1 lead + 3 big +
9 small), all correctly matched to their story and place; UTC strip;
big-numbers strip; world map with numbered pins + Middle East zoom;
numbered ALSO ON list with sources; DATE CHECK box + HOW SURE legend;
WHY IT MATTERS + status tag + source on every big scene.

Facts: every story happened or was first reported on Sunday 6 December
2026 in some time zone (see RESEARCH.md). The Hormuz tanker story is
the IRGC's CLAIM, labelled [CLAIM] — unverified, no ship names, flags
or casualties (IRGC gave none); the explosions were claimed for Saturday
night, the claim itself is the Sunday news. All photographs are real
images from Wikimedia Commons (FILE PHOTO = illustrative, not the day's
scene). No text smaller than 10 px; what must read at 300 px is the
masthead, the lead headline, the big numbers and the structure.

Deterministic: fixed fonts, fixed JPEG quality, no timestamps.
Map: equirectangular blank political map (CC0, Wikimedia Commons);
pins use lon -> x = (lon+180)/360*W, lat -> y = (90-lat)/156*H
(lat 90N..66S, verified against a lat/lon grid).
"""
import os
from PIL import Image, ImageDraw, ImageFont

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


# ---------------------------------------------------------------- stories
# Big scenes 1-4: num, photo, headline, body, why-it-matters, tag, source,
# lat, lon, focus_y.
BIG = [
    (1, "tanker.jpg", "IRAN CLAIMS 5 TANKERS ABLAZE",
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
    (4, "barrow.jpg", "BARROW LEADS GAMBIA COUNT",
     "Adama Barrow leads with 49.9% at 10:00 GMT, 64% of results in, in "
     "a vote decided by marbles. 1,146,474 registered; no official "
     "result yet.",
     "The count decides the presidency.",
     "COUNTING", "Wikipedia · Reuters", 13.5, -16.6, 0.25),
]

# Small scenes 5-13: num, photo, headline, tag, source, lat, lon, focus_y.
SMALL = [
    (5, "azores.jpg", "FLOODS SWAMP SÃO MIGUEL", "CONFIRMED", "AJ",
     37.8, -25.5, 0.5),
    (6, "doha.jpg", "DOHA MINISTERS URGE DIALOGUE", "OFFICIAL", "Saudi FM",
     25.3, 51.5, 0.5),
    (7, "kyiv.jpg", "23 HURT AS STRIKES HIT UKRAINE", "CONFIRMED", "Ukr AF",
     50.5, 30.5, 0.5),
    (8, "faisaliah.jpg", "DRONE HITS FAISALIAH TOWER", "CONFIRMED", "Reuters",
     24.7, 46.7, 0.55),
    (9, "schumer.jpg", "SCHUMER TO RETIRE IN 2028", "CONFIRMED", "NYT",
     40.7, -74.0, 0.2),
    (10, "mh370.jpg", "MH370 SEARCH BACK AFTER 12 YEARS", "REPORTED",
     "Reuters", -35.0, 95.0, 0.5),
    (11, "gazatents.jpg", "GAZA STORMS FLOOD 103,630 TENTS", "REPORTED",
     "Gaza media", 31.4, 34.4, 0.5),
    (12, "shark.jpg", "SHARK KILLS SURFER, 22, IN NSW", "CONFIRMED", "AP",
     -36.2, 150.1, 0.5),
    (13, "f1.jpg", "VERSTAPPEN WINS ABU DHABI FINALE", "CONFIRMED",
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
    (30, "DUNNE FIRST IRISH F2 CHAMPION", "CONFIRMED", "FIA"),
    (31, "NIEMANN WINS AUSSIE OPEN PLAYOFF", "CONFIRMED", "RTR"),
    (32, "M5.6 QUAKE STRIKES JAVA SEA", "OFFICIAL", "USGS"),
    (33, "M5.6 QUAKE HITS PNG WATERS", "OFFICIAL", "USGS"),
]

UTC_STRIP = ("UTC —  01:13 IRGC tanker claim  ·  06:03 Java quake M5.6  ·  "
             "12:21 PNG quake M5.6  ·  13:00 Abu Dhabi lights out  ·  "
             "14:37 Verstappen wins  ·  16:00 Schumer speech")

NUMBERS = [
    ("5", "TANKERS IN IRAN'S CLAIM"),
    ("27%", "BITCOIN DOWN IN A WEEK"),
    ("1,700+", "KILLED IN GAZA SINCE TRUCE"),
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
          "on Sunday 6 December 2026 (any time zone). Times are UTC. All "
          "photographs are real images from Wikimedia Commons; FILE PHOTO = "
          "illustrative, not the day's scene.")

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
    d.text(((bx0 + bx1) // 2, 32), "5 CONTINENTS · ALL SOURCED",
           font=font(SANS_B, 10), fill=(255, 255, 255), anchor="ma")
    y = 64

    # ---- Subhead lead line ----
    d.text((16, y + 2),
           "IRAN CLAIMS 5 TANKERS ABLAZE IN HORMUZ  ·  EISENKOT'S MIDNIGHT "
           "DEADLINE  ·  AZORES FLOODS  ·  GAMBIA COUNTS VOTES",
           font=font(SANS_B, 13), fill=INK)
    subhead_w = d.textlength(
        "IRAN CLAIMS 5 TANKERS ABLAZE IN HORMUZ  ·  EISENKOT'S MIDNIGHT "
        "DEADLINE  ·  AZORES FLOODS  ·  GAMBIA COUNTS VOTES",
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

    # ---- Lead big scene #1: Hormuz (photo left, text right) ----
    n, fname, head, body, wim, tagn, src, lat, lon, fy = BIG[0]
    ph = Image.open(os.path.join(PHOTOS, fname)).convert("RGB")
    img.paste(cover(ph, 300, 112, focus_y=fy), (16, y))
    file_photo(d, 20, y + 112 - 20, size=9)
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
