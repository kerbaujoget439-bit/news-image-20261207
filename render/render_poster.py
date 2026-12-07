#!/usr/bin/env python3
"""Render the 7 December 2026 world-news poster (1024x1024 PNG).

Local build tool only. The shipped entry (main.py) is a pure-stdlib copy
program; this renderer uses PIL and never ships in the entrypoint.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun-multi/news-image-20261207/repo/entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 38, 77)
NAVY_D = (13, 26, 54)
GOLD = (242, 193, 78)
RED = (178, 34, 34)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 24, 28)
MUTED = (90, 90, 96)

CAT = {
    "politics": (20, 38, 77),
    "conflict": (178, 34, 34),
    "business": (22, 110, 66),
    "tech": (104, 52, 160),
    "sport": (196, 96, 8),
    "science": (8, 120, 130),
    "observe": (150, 108, 8),
}

# (tag, headline, detail, icon, category)
STORIES = [
    ("ISRAEL", "Eisenkot forms a government",
     "Netanyahu set to be ousted; Knesset confidence vote due within days",
     "govt", "politics"),
    ("PAKISTAN", "8 hostages killed at Reko Diq mine",
     "Australian Shane Hudson named among dead; army kills 7 attackers",
     "blast", "conflict"),
    ("GAMBIA", "Barrow wins re-election",
     "President takes a third term as provisional results confirm victory",
     "vote", "politics"),
    ("SAUDI ARABIA", "Houthi drone hits Riyadh tower",
     "Faisaliah Tower skyscraper struck; Houthis claim the attack",
     "tower", "conflict"),
    ("GAZA", "Hamas military chief killed",
     "Israeli airstrike kills Nafiz Sobaih and three senior commanders",
     "target", "conflict"),
    ("STRAIT OF HORMUZ", "US F-16 downed by friendly fire",
     "CENTCOM: jet hit by incorrect targeting from another US aircraft",
     "plane", "conflict"),
    ("UKRAINE", "Strikes wound 24 in Zaporizhzhia",
     "Three children among the injured in Sunday's attacks",
     "blast", "conflict"),
    ("NIGERIA", "Plateau attacks toll rises to 80",
     "Death toll climbs after Sunday's violence in the north",
     "shield", "conflict"),
    ("CONGO", "Two Ebola workers killed in attack",
     "WHO chief Tedros condemns strike on health teams",
     "health", "conflict"),
    ("CARIBBEAN", "US strike sinks alleged drug boat",
     "Six killed in Southern Command lethal strike at sea",
     "boat", "conflict"),
    ("USA", "Schumer will not seek re-election",
     "Senate Democrat says he will retire in 2028",
     "govt", "politics"),
    ("ITALY", "Le Pen meets Meloni in Rome",
     "Far-right leaders hold talks on Sunday",
     "govt", "politics"),
    ("BRAZIL", "Court backs cut to Bolsonaro sentence",
     "Supreme Court majority backs law easing the 27-year term",
     "gavel", "politics"),
    ("G20", "Zelensky not invited to US G20",
     "Ukrainian leader questions Trump and Putin in Sunday interview",
     "globe", "politics"),
    ("EU", "Kallas: Kushner took in Russia's line",
     "Kallas says the envoy absorbed Moscow's narratives",
     "mic", "politics"),
    ("USA", "Putin 'does not want peace'",
     "CIA director Ratcliffe: 'not for now' at Reagan Forum",
     "mic", "politics"),
    ("NEW ZEALAND", "Luxon takes finance in cabinet rejig",
     "Caretaker cabinet reshuffled; Labour wins a second recount",
     "govt", "politics"),
    ("ENGLAND", "Man City guilty of 114 breaches",
     "958-page ruling: club leaders knew of revenue-inflation scheme",
     "gavel", "business"),
    ("INDIA", "RBI raises rate to 6%",
     "Repo rate up 50bps; new NSE trading rules take effect today",
     "chart", "business"),
    ("USA", "Fed week: rate hike expected",
     "Markets expect 0.25pt rise to 4-4.25% this week",
     "chart", "business"),
    ("JAPAN", "Bank of Japan hike 'planned'",
     "Reports say 1.25% to 1.5% at the Dec 17-18 meeting",
     "bank", "business"),
    ("AUSTRALIA", "1.5m teen accounts removed by Meta",
     "Since the under-16s social-media ban began",
     "phone", "tech"),
    ("USA", "OpenAI plans own chip 'Jalape\u00f1o'",
     "Texas site up to 300 MW, reports say",
     "chip", "tech"),
    ("SPACE", "Asteroid passes closer than Moon",
     "2026 XF1: 195,386 km today - inside the Moon's orbit",
     "asteroid", "science"),
    ("CHESS", "Gukesh-Sindarov draw in Game 10",
     "World Championship stays level after Game 10",
     "chess", "sport"),
    ("SPORT", "US sweeps all nine relays",
     "Short-course worlds: every relay a world record",
     "waves", "sport"),
    ("CRICKET", "India U19 women beat England 5-0",
     "Clean sweep in the T20 series",
     "bat", "sport"),
    ("F1", "Abu Dhabi GP deal extended to 2040",
     "Formula 1 locks in the season finale long-term",
     "flag", "sport"),
    ("USA", "Pearl Harbor: 85th anniversary",
     "Flags at half-staff on Remembrance Day",
     "star", "observe"),
    ("CANADA", "Federal by-elections today",
     "Voters go to the polls in ridings across the country",
     "vote", "politics"),
    ("NEW ZEALAND", "Black Ferns win Cape Town 41-10",
     "50th World Series title; Kelsey Teneti player of the final",
     "star", "sport"),
    ("TAIWAN", "Taiwan probes AI chip diversion",
     "Economy ministry working with US; studying wider export controls",
     "chip", "tech"),
    ("USA", "DOJ probes ex-Megaspeed chief",
     "CBS: FBI examining Alice Huang over foreign-agent laws; no charges",
     "gavel", "politics"),
    ("FIFA", "FIFA rivals meet to oust Infantino",
     "Diallo and Tashima meet in Belfast today after Sunday's speech",
     "govt", "politics"),
    ("EURO 2028", "Euro 2028 hosts must qualify",
     "Draw in Belfast: all four hosts enter qualifying; two places reserved",
     "flag", "sport"),
    ("EUROZONE", "Eurozone Q3 GDP due today",
     "Third estimate expected to confirm 0.4% quarterly growth",
     "chart", "business"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, n=5):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def icon(d, kind, cx, cy, s, color):
    """Draw a small pictogram centred at (cx, cy), size s, in color."""
    if kind == "govt":
        d.polygon([(cx - s, cy - s * 0.2), (cx + s, cy - s * 0.2),
                   (cx, cy - s)], fill=color)
        for dx in (-0.62, 0, 0.62):
            d.rectangle([cx + dx * s - s * 0.14, cy - s * 0.1,
                         cx + dx * s + s * 0.14, cy + s * 0.75], fill=color)
        d.rectangle([cx - s, cy + s * 0.75, cx + s, cy + s], fill=color)
    elif kind == "blast":
        d.polygon(star_points(cx, cy, s, s * 0.45, 8), fill=color)
        d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
                  fill=PAPER)
    elif kind == "vote":
        d.rectangle([cx - s * 0.8, cy - s * 0.3, cx + s * 0.8, cy + s * 0.9],
                    outline=color, width=3)
        d.rectangle([cx - s * 0.4, cy - s * 0.3, cx + s * 0.4, cy - s * 0.05],
                    fill=color)
        d.line([(cx - s * 0.5, cy - s * 0.55), (cx - s * 0.1, cy - s * 0.1),
                (cx + s * 0.8, cy - s * 0.9)], fill=color, width=4)
    elif kind == "tower":
        d.rectangle([cx - s * 0.35, cy - s * 0.9, cx + s * 0.35, cy + s],
                    fill=color)
        d.line([(cx, cy - s * 0.9), (cx, cy - s * 1.25)], fill=color, width=3)
        d.ellipse([cx - 3, cy - s * 1.3, cx + 3, cy - s * 1.2], fill=color)
        for yy in (-0.5, -0.1, 0.3, 0.7):
            d.rectangle([cx - s * 0.2, cy + yy * s, cx + s * 0.2,
                         cy + yy * s + s * 0.12], fill=PAPER)
    elif kind == "target":
        for r, fill in ((s, color), (s * 0.62, PAPER), (s * 0.38, color)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
        d.line([(cx - s * 1.2, cy), (cx + s * 1.2, cy)], fill=color, width=2)
        d.line([(cx, cy - s * 1.2), (cx, cy + s * 1.2)], fill=color, width=2)
    elif kind == "plane":
        d.polygon([(cx - s, cy + s * 0.3), (cx + s * 0.2, cy - s * 0.5),
                   (cx + s, cy - s * 0.5), (cx + s * 0.3, cy + s * 0.1),
                   (cx + s * 0.9, cy + s * 0.5), (cx + s * 0.2, cy + s * 0.5),
                   (cx - s * 0.3, cy + s * 0.9)], fill=color)
    elif kind == "shield":
        d.polygon([(cx - s * 0.8, cy - s * 0.7), (cx + s * 0.8, cy - s * 0.7),
                   (cx + s * 0.8, cy), (cx, cy + s), (cx - s * 0.8, cy)],
                  fill=color)
        d.line([(cx - s * 0.4, cy), (cx - s * 0.1, cy + s * 0.35),
                (cx + s * 0.5, cy - s * 0.4)], fill=PAPER, width=4)
    elif kind == "health":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=3)
        d.rectangle([cx - s * 0.18, cy - s * 0.6, cx + s * 0.18, cy + s * 0.6],
                    fill=color)
        d.rectangle([cx - s * 0.6, cy - s * 0.18, cx + s * 0.6, cy + s * 0.18],
                    fill=color)
    elif kind == "boat":
        d.polygon([(cx - s, cy + s * 0.2), (cx + s, cy + s * 0.2),
                   (cx + s * 0.6, cy + s * 0.8), (cx - s * 0.6, cy + s * 0.8)],
                  fill=color)
        d.line([(cx, cy + s * 0.2), (cx, cy - s)], fill=color, width=3)
        d.polygon([(cx, cy - s), (cx + s * 0.7, cy - s * 0.3), (cx, cy - s * 0.3)],
                  fill=color)
    elif kind == "gavel":
        d.rectangle([cx - s * 0.7, cy - s * 0.9, cx + s * 0.7, cy - s * 0.4],
                    fill=color)
        d.line([(cx, cy - s * 0.4), (cx + s * 0.6, cy + s * 0.7)],
               fill=color, width=4)
        d.rectangle([cx - s * 0.8, cy + s * 0.7, cx + s * 0.8, cy + s * 0.9],
                    fill=color)
    elif kind == "globe":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=3)
        d.ellipse([cx - s * 0.45, cy - s, cx + s * 0.45, cy + s],
                  outline=color, width=2)
        d.line([(cx - s, cy), (cx + s, cy)], fill=color, width=2)
    elif kind == "mic":
        d.ellipse([cx - s * 0.45, cy - s, cx + s * 0.45, cy], fill=color)
        d.line([(cx, cy), (cx, cy + s * 0.7)], fill=color, width=4)
        d.line([(cx - s * 0.4, cy + s * 0.9), (cx + s * 0.4, cy + s * 0.9)],
               fill=color, width=4)
    elif kind == "chart":
        d.line([(cx - s, cy + s), (cx + s, cy + s)], fill=color, width=3)
        d.line([(cx - s, cy + s), (cx - s, cy - s)], fill=color, width=3)
        d.line([(cx - s * 0.85, cy + s * 0.5), (cx - s * 0.2, cy),
                (cx + s * 0.3, cy + s * 0.3), (cx + s * 0.9, cy - s * 0.7)],
               fill=color, width=4)
        d.polygon([(cx + s * 0.9, cy - s * 0.7), (cx + s * 0.55, cy - s * 0.7),
                   (cx + s * 0.9, cy - s * 0.35)], fill=color)
    elif kind == "bank":
        d.polygon([(cx - s, cy - s * 0.5), (cx + s, cy - s * 0.5),
                   (cx, cy - s)], fill=color)
        for dx in (-0.6, 0, 0.6):
            d.rectangle([cx + dx * s - s * 0.13, cy - s * 0.35,
                         cx + dx * s + s * 0.13, cy + s * 0.7], fill=color)
        d.rectangle([cx - s, cy + s * 0.7, cx + s, cy + s * 0.95], fill=color)
    elif kind == "phone":
        d.rounded_rectangle([cx - s * 0.55, cy - s, cx + s * 0.55, cy + s],
                            radius=6, outline=color, width=3)
        d.line([(cx - s * 0.3, cy + s * 0.7), (cx + s * 0.3, cy + s * 0.7)],
               fill=color, width=3)
        d.line([(cx - s * 0.55, cy - s * 0.55), (cx + s * 0.55, cy - s * 0.55)],
               fill=RED, width=5)
    elif kind == "chip":
        d.rectangle([cx - s * 0.6, cy - s * 0.6, cx + s * 0.6, cy + s * 0.6],
                    fill=color)
        d.rectangle([cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3],
                    fill=PAPER)
        for i in (-1, 0, 1):
            d.line([(cx + i * s * 0.4, cy - s), (cx + i * s * 0.4, cy - s * 0.6)],
                   fill=color, width=3)
            d.line([(cx + i * s * 0.4, cy + s * 0.6), (cx + i * s * 0.4, cy + s)],
                   fill=color, width=3)
    elif kind == "asteroid":
        d.polygon([(cx - s * 0.9, cy - s * 0.2), (cx - s * 0.4, cy - s * 0.9),
                   (cx + s * 0.5, cy - s * 0.7), (cx + s * 0.9, cy),
                   (cx + s * 0.4, cy + s * 0.8), (cx - s * 0.5, cy + s * 0.7)],
                  fill=color)
        for dx, dy in ((-0.3, -0.3), (0.35, 0.1), (-0.1, 0.4)):
            d.ellipse([cx + dx * s - 3, cy + dy * s - 3,
                       cx + dx * s + 3, cy + dy * s + 3], fill=PAPER)
    elif kind == "chess":
        d.rectangle([cx - s * 0.7, cy - s * 0.2, cx + s * 0.7, cy + s * 0.8],
                    fill=color)
        for dx in (-0.7, -0.23, 0.23, 0.7):
            d.rectangle([cx + dx * s - s * 0.14, cy - s * 0.8,
                         cx + dx * s + s * 0.14, cy - s * 0.2], fill=color)
        d.rectangle([cx - s * 0.85, cy + s * 0.8, cx + s * 0.85, cy + s],
                    fill=color)
    elif kind == "waves":
        for j, yy in enumerate((-0.5, 0, 0.5)):
            pts = []
            for t in range(21):
                x = cx - s + 2 * s * t / 20
                y = cy + yy * s + s * 0.18 * math.sin(t * math.pi * 2 / 5 + j)
                pts.append((x, y))
            d.line(pts, fill=color, width=4)
    elif kind == "bat":
        d.line([(cx - s * 0.6, cy + s * 0.8), (cx + s * 0.3, cy - s * 0.5)],
               fill=color, width=6)
        d.ellipse([cx + s * 0.35, cy - s * 0.9, cx + s * 0.95, cy - s * 0.3],
                  fill=RED)
    elif kind == "flag":
        d.line([(cx - s * 0.6, cy - s), (cx - s * 0.6, cy + s)], fill=color,
               width=4)
        d.polygon([(cx - s * 0.6, cy - s), (cx + s * 0.8, cy - s * 0.65),
                   (cx - s * 0.6, cy - s * 0.3)], fill=color)
        d.ellipse([cx + s * 0.3, cy + s * 0.6, cx + s * 0.75, cy + s],
                  fill=color)
        d.ellipse([cx - s * 0.75, cy + s * 0.6, cx - s * 0.3, cy + s],
                  fill=color)
    elif kind == "star":
        d.polygon(star_points(cx, cy, s, s * 0.45), fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead (slimmed to make room for row 6 + footer) ----
    d.rectangle([0, 0, W, 136], fill=NAVY)
    d.rectangle([0, 136, W, 141], fill=RED)
    f_title = font(SERIF_B, 50)
    f_date = font(SANS_B, 42)
    f_sub = font(SANS, 15)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 8), title,
           font=f_title, fill=(255, 255, 255))
    date = "MONDAY  \u00b7  7 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 58), date,
           font=f_date, fill=GOLD)
    sub = "Thirty-six stories from the day's news \u2014 as reported by 00:30 UTC, 7 December 2026"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 106), sub,
           font=f_sub, fill=(200, 208, 224))

    # ---- Grid 6 x 6 ----
    margin, gap = 10, 8
    grid_top, grid_bottom = 150, 970
    cw = (W - 2 * margin - 5 * gap) / 6
    ch = (grid_bottom - grid_top - 5 * gap) / 6
    f_tag = font(SANS_B, 10.5)
    f_head = font(SANS_B, 12)
    f_det = font(SANS, 9.5)

    for i, (tag, head, det, ic, cat) in enumerate(STORIES):
        r, c = divmod(i, 6)
        x0 = margin + c * (cw + gap)
        y0 = grid_top + r * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        color = CAT[cat]
        d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=CARD,
                            outline=(200, 200, 205), width=1)
        # tag bar
        d.rounded_rectangle([x0, y0, x1, y0 + 19], radius=6, fill=color)
        d.rectangle([x0, y0 + 10, x1, y0 + 19], fill=color)
        d.text((x0 + 7, y0 + 3), tag, font=f_tag, fill=(255, 255, 255))
        # pictogram
        icon(d, ic, x0 + cw / 2, y0 + 40, 13, color)
        # headline (max 2 lines)
        lines = wrap(d, head, f_head, cw - 14)
        assert len(lines) <= 2, f"headline wraps to {len(lines)} lines: {head!r}"
        y = y0 + 58
        for ln in lines[:2]:
            d.text((x0 + 7, y), ln, font=f_head, fill=INK)
            y += 14.5
        # detail (max 3 lines)
        dlines = wrap(d, det, f_det, cw - 14)
        assert len(dlines) <= 3, f"detail wraps to {len(dlines)} lines: {det!r}"
        y += 1
        for ln in dlines[:3]:
            d.text((x0 + 7, y), ln, font=f_det, fill=MUTED)
            y += 11

    # ---- Footer: sources strip ----
    d.rectangle([0, 978, W, 1014], fill=NAVY_D)
    f_src = font(SANS, 12)
    src = "Sources: Reuters \u00b7 AP \u00b7 CBS \u00b7 AAP \u00b7 Eurostat \u00b7 UEFA \u00b7 Rugby Australia"
    d.text(((W - d.textlength(src, font=f_src)) / 2, 989), src,
           font=f_src, fill=(200, 208, 224))

    img.save(OUT, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
