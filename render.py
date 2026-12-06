#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page (1024x1024).

Layout (own design, 300px-first): navy masthead band, one full-width
lead photo, a row of four photo cards, then ten one-line briefs and a
single footer line as the date proof. No text smaller than 13 px.
Photos are honest file photos from Wikimedia Commons (see RESEARCH.md).
Deterministic: fixed fonts, fixed JPEG quality, no timestamps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "photos")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (15, 42, 68)
INK = (17, 17, 17)
RED = (139, 0, 0)
GREY = (90, 90, 90)
RULE = (200, 200, 200)
GOLD = (232, 196, 106)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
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


def cover(im, tw, th, focus_y=0.5):
    """Centre-crop (with vertical focus) then resize to tw x th."""
    iw, ih = im.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - tw) // 2
    y0 = int((nh - th) * focus_y)
    y0 = max(0, min(nh - th, y0))
    return im.crop((x0, y0, x0 + tw, y0 + th))


def tag_file_photo(draw, x, y):
    """Small honest 'FILE PHOTO' tag in the corner of a photo."""
    fnt = font(SANS_B, 13)
    label = "FILE PHOTO"
    tw = int(draw.textlength(label, font=fnt))
    draw.rectangle([x, y, x + tw + 12, y + 20], fill=(0, 0, 0))
    draw.text((x + 6, y + 3), label, font=fnt, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # ---- Masthead band ----
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.text((W // 2, 8), "THE WORLD TODAY", font=font(SERIF_B, 56),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 70), "SUNDAY, 6 DECEMBER 2026",
           font=font(SANS_B, 20), fill=GOLD, anchor="ma")

    # ---- Lead photo (Gaza) ----
    gaza = Image.open(os.path.join(PHOTOS, "gaza.jpg")).convert("RGB")
    img.paste(cover(gaza, 1024, 228, focus_y=0.45), (0, 104))
    tag_file_photo(d, 8, 104 + 228 - 28)

    # ---- Lead text ----
    d.text((16, 340), "GAZA  ·  THE LEAD STORY", font=font(SANS_B, 13),
           fill=RED)
    d.text((16, 358), "ISRAEL SAYS HAMAS MILITARY CHIEF KILLED",
           font=font(SANS_B, 30), fill=INK)
    sub = ("Nafez Sbeih, the fifth commander of the armed wing since "
           "October 2023, dies in an overnight strike on a Gaza City "
           "flat; three others killed.")
    y = 396
    for line in wrap(d, sub, font(SANS, 18), 992):
        d.text((16, y), line, font=font(SANS, 18), fill=(40, 40, 40))
        y += 22

    # ---- Divider ----
    d.line([(16, 452), (1008, 452)], fill=RULE, width=2)

    # ---- Four photo cards ----
    cards = [
        ("kyiv.jpg", "24 HURT AS DRONES HIT UKRAINE",
         "Russian strikes wound 24, incl. 4 children, in "
         "Zaporizhzhia; 127 drones fired, 117 downed.", 0.5),
        ("barrow.jpg", "BARROW LEADS GAMBIA COUNT",
         "49.9% with 64% of results in; 1,146,474 registered "
         "to vote; official result due today.", 0.25),
        ("azores.jpg", "FLOODS SWAMP SÃO MIGUEL",
         "At least 5 hurt, dozens displaced as overnight rain "
         "sweeps cars away on the Azores island.", 0.5),
        ("doha.jpg", "DOHA MINISTERS URGE DIALOGUE",
         "Foreign ministers of 5 states meet at the Doha "
         "Forum; mediation pact adopted.", 0.5),
    ]
    cw, gap = 240, 16
    x0 = 16
    for i, (fname, head, detail, fy) in enumerate(cards):
        x = x0 + i * (cw + gap)
        ph = Image.open(os.path.join(PHOTOS, fname)).convert("RGB")
        img.paste(cover(ph, cw, 148, focus_y=fy), (x, 464))
        tag_file_photo(d, x + 4, 464 + 148 - 24)
        y = 620
        for line in wrap(d, head, font(SANS_B, 19), cw):
            d.text((x, y), line, font=font(SANS_B, 19), fill=INK)
            y += 23
        y += 4
        for line in wrap(d, detail, font(SANS, 14), cw):
            d.text((x, y), line, font=font(SANS, 14), fill=(40, 40, 40))
            y += 17

    # ---- Divider ----
    d.line([(16, 748), (1008, 748)], fill=RULE, width=2)

    # ---- Ten briefs, two columns x five rows ----
    briefs = [
        ("EISENKOT FACES MIDNIGHT DEADLINE",
         "6 MPs defect to Yashar; blocs hold 53–48, 61 needed."),
        ("F1 SEASON FINALE TODAY IN ABU DHABI",
         "Hadjar on maiden pole, 1:23.956; 58 laps from 5 p.m. local."),
        ("BANK SLASHES BITCOIN TARGET",
         "Standard Chartered cuts its end-2026 target to $60,000."),
        ("WEST URGES RUSSIA TO SET TALK DATE",
         "EU, NATO and Ukraine press Moscow to name a date."),
        ("KREMLIN: EUROPE ROLE “POINTLESS”",
         "Peskov dismisses a European role in future talks."),
        ("UKRAINIAN DRONES HIT RUSSIAN FACTORY",
         "Fire at the Redkino missile-fuel plant in Tver; no injuries."),
        ("BARCELONA BEAT CELTA 4–1",
         "Raphinha scores twice to reach 100 goals for the club."),
        ("KYIV CLAIMS GAINS IN OPERATION KYT",
         "Army says it retook about 800 sq km and 37 settlements."),
        ("GAZA TOLL SINCE TRUCE TOPS 1,700",
         "Gazan health officials count the dead since October 2025."),
        ("MALAYSIA, QATAR WEIGH DEFENCE TIES",
         "Joint exercises and staff exchanges discussed in Doha."),
    ]
    col_w = 480
    for i, (head, detail) in enumerate(briefs):
        col, row = i % 2, i // 2
        x = 16 + col * (col_w + 32)
        y = 760 + row * 44
        d.text((x, y), head, font=font(SANS_B, 16), fill=INK)
        d.text((x, y + 21), detail, font=font(SANS, 14), fill=(40, 40, 40))

    # ---- Footer: single-line date proof ----
    d.line([(16, 984), (1008, 984)], fill=RULE, width=2)
    d.text((W // 2, 994),
           "Every story above happened or was first reported Sunday 6 December 2026  ·  "
           "Sources: Reuters, AP, AFP, Al Jazeera, Xinhua",
           font=font(SANS, 13), fill=GREY, anchor="ma")

    img.save(OUT, "JPEG", quality=88, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
