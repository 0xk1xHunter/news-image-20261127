"""Draw the 27 November 2026 front page. Deterministic: no dates from
the clock, no randomness, no network. Run: python3 draw.py [out.png]
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (17, 17, 17)
RED = (163, 18, 18)
NAVY = (26, 46, 74)
BLUE = (30, 80, 140)
GREY = (90, 86, 76)
LIGHT = (238, 231, 214)
GOLD = (198, 154, 52)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns lines that fit inside width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=6):
    """Draw wrapped paragraph; return y just below it."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def rule(draw, x0, x1, y, fill=INK, w=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(draw, x, y, text, fill=RED):
    f = font(SANS_B, 20)
    draw.text((x, y), text, font=f, fill=fill)
    return y + 28


def story_card(draw, x, y, w, tag, headline, summary, source, hsize=29):
    """One boxed story. Headline + summary + source, all wrapped."""
    hf = font(SERIF_B, hsize)
    sf = font(SERIF, 21)
    srcf = font(SANS, 15)
    y = kicker(draw, x, y, tag)
    y = para(draw, x, y, headline, hf, w, leading=3)
    y += 4
    y = para(draw, x, y, summary, sf, w, leading=4)
    y += 6
    draw.text((x, y), source, font=srcf, fill=GREY)
    return y + 18


def draw_drone_panel(draw, x, y, w, h):
    """Geometric night illustration: moon, Kuwait Towers skyline, drone."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    draw.rectangle([x, y, x + w, y + 34], fill=(20, 36, 60))
    # crescent moon, top left
    draw.ellipse([x + 16, y + 12, x + 44, y + 40], fill=(240, 230, 180))
    draw.ellipse([x + 26, y + 8, x + 54, y + 36], fill=NAVY)
    # stars
    for sx, sy in [(70, 14), (120, 26), (180, 12), (235, 22), (290, 14),
                   (310, 30), (95, 42), (155, 38), (215, 44), (265, 40),
                   (60, 58), (200, 56), (320, 52)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(240, 230, 180))
    # skyline silhouettes along the bottom, with lit windows
    base = y + h
    for bx, bw, bh in [(0, 44, 48), (50, 32, 68), (88, 46, 42)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(12, 24, 46))
        for wy in range(base - bh + 8, base - 8, 16):
            draw.rectangle([x + bx + 8, wy, x + bx + 14, wy + 8],
                           fill=(198, 154, 52))
    # Kuwait Towers: three slender towers with spheres, right of centre.
    # Kept short enough that the drone flies clear above them.
    for tx, th, r in [(150, 60, 11), (196, 70, 13), (246, 86, 16)]:
        draw.rectangle([x + tx - 3, base - th, x + tx + 3, base],
                       fill=(12, 24, 46))
        draw.ellipse([x + tx - r, base - th - r, x + tx + r, base - th + r],
                     fill=(16, 30, 54))
        draw.ellipse([x + tx - r + 3, base - th - r + 3,
                      x + tx + r - 3, base - th + r - 3],
                     fill=(70, 100, 140))
    for bx, bw, bh in [(286, 46, 56)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(12, 24, 46))
        for wy in range(base - bh + 8, base - 8, 16):
            draw.rectangle([x + bx + 8, wy, x + bx + 14, wy + 8],
                           fill=(198, 154, 52))
    # impact glow at the foot of the tallest tower, clear of the label
    gx, gy = x + 246, base - 6
    for rr, col in [(26, (198, 120, 40)), (18, (220, 150, 50)),
                    (10, (240, 190, 90))]:
        draw.ellipse([gx - rr, gy - rr // 2, gx + rr, gy + rr // 2], fill=col)
    # drone: larger body, camera lens, rotor blur arcs, nav light
    cx, cy = x + w // 2, y + 66
    # faint smoke trail behind it
    for i, (sx, sy) in enumerate([(cx - 88, cy + 6), (cx - 104, cy + 12),
                                  (cx - 118, cy + 18)]):
        r = 5 - i
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 130, 150))
    for dx in (-58, 58):
        draw.line([(cx - 30, cy), (cx + dx, cy - 24)], fill=(210, 210, 205),
                  width=5)
        # spinning rotor: blurred arc above each arm tip
        draw.arc([cx + dx - 26, cy - 38, cx + dx + 26, cy - 14],
                 start=200, end=340, fill=(235, 235, 230), width=4)
        draw.line([(cx + dx - 26, cy - 26), (cx + dx + 26, cy - 26)],
                  fill=(230, 230, 225), width=3)
    draw.ellipse([cx - 40, cy - 12, cx + 40, cy + 12], fill=(215, 215, 210))
    draw.ellipse([cx - 40, cy - 12, cx + 40, cy - 2], fill=(228, 228, 224))
    draw.ellipse([cx - 13, cy - 7, cx + 13, cy + 7], fill=RED)
    draw.ellipse([cx - 5, cy - 3, cx + 5, cy + 3], fill=(255, 90, 90))
    # red navigation light under the body
    draw.ellipse([cx - 4, cy + 14, cx + 4, cy + 22], fill=(255, 60, 60))
    lab = font(SANS_B, 18)
    txt = "KUWAIT"
    tw = draw.textlength(txt, font=lab)
    draw.text((x + (w - tw) / 2, y + h - 30), txt, font=lab,
              fill=(240, 235, 220))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)
    # masthead
    rule(d, 36, W - 36, 28, fill=RED, w=5)
    mast = font(SERIF_B, 76)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 40), title, font=mast, fill=INK)
    datef = font(SANS_B, 27)
    date = "FRIDAY 27 NOVEMBER 2026"
    tw = d.textlength(date, font=datef)
    d.text(((W - tw) / 2, 128), date, font=datef, fill=RED)
    sub = font(SERIF_I, 21)
    tagline = "Six stories from around the world  \u2014  all first reported today"
    tw = d.textlength(tagline, font=sub)
    d.text(((W - tw) / 2, 162), tagline, font=sub, fill=GREY)
    rule(d, 36, W - 36, 196, w=2)
    rule(d, 36, W - 36, 201, w=1)

    # ---- LEAD (story 1) ----
    lx, ly, lw = 36, 218, 596
    ly = kicker(d, lx, ly, "LEAD  \u2014  MIDDLE EAST")
    ly = para(d, lx, ly, "Two Italians killed in drone attack on Kuwait",
              font(SERIF_B, 38), lw, leading=4)
    ly += 6
    ly = para(d, lx, ly,
              "Iran denies responsibility for the strike, which killed "
              "two Italian nationals.",
              font(SERIF, 21), lw, leading=5)
    ly += 8
    d.text((lx, ly), "Sources: New York Times, BBC",
           font=font(SANS, 16), fill=GREY)
    draw_drone_panel(d, 656, 218, 332, 168)
    d.text((656, 392), "A drone strike on Kuwait.",
           font=font(SERIF_I, 17), fill=GREY)
    rule(d, 36, W - 36, 424, w=2)

    # ---- Row A: stories 2 and 3 ----
    # Rules sit just below the taller card, so no dead band is left.
    ya = 442
    end_l = story_card(d, 36, ya, 466, "GAZA",
                       "Hamas weighs reply after Israel kills 10 in Gaza",
                       "Hamas is weighing its response after Israeli strikes "
                       "killed 10 people in Gaza.",
                       "Source: Reuters")
    end_r = story_card(d, 522, ya, 466, "MEDITERRANEAN",
                       "Diesel tanker capsizes near Ibiza, killing one",
                       "A tanker carrying up to 7,000 tonnes of diesel capsized "
                       "near Ibiza, killing one person.",
                       "Source: BBC")
    row_end = max(end_l, end_r)
    d.line([(504, ya + 6), (504, row_end - 6)], fill=(190, 184, 168), width=1)
    rule(d, 36, W - 36, row_end + 12, w=1)

    # ---- Row B: stories 4 and 5 ----
    yb = row_end + 30
    end_l = story_card(d, 36, yb, 466, "UNITED STATES",
                       "Musk: every US child will get two SpaceX shares",
                       "Elon Musk says every child in the United States will "
                       "receive two shares in SpaceX.",
                       "Source: The Hindu / Reuters")
    end_r = story_card(d, 522, yb, 466, "TECH  \u2014  JAPAN",
                       "JERA in talks with Anthropic and Meta on data centres",
                       "Japan's JERA has entered talks with Anthropic and Meta "
                       "to build data centres.",
                       "Source: Nikkei via Reuters")
    row_end = max(end_l, end_r)
    d.line([(504, yb + 6), (504, row_end - 6)], fill=(190, 184, 168), width=1)
    rule(d, 36, W - 36, row_end + 12, w=2)

    # ---- Bottom strip: story 6 ----
    y = row_end + 26
    y = kicker(d, 36, y, "ECONOMY  \u2014  UNITED KINGDOM")
    y = para(d, 36, y, "UK car output rises 4.8% in October",
             font(SERIF_B, 34), 952, leading=3)
    y += 4
    y = para(d, 36, y,
             "UK car production rose 4.8% year on year in October, "
             "industry figures show.",
             font(SERIF, 22), 952, leading=4)
    y += 4
    d.text((36, y), "Source: SMMT via Reuters",
           font=font(SANS, 16), fill=GREY)
    y += 16
    rule(d, 36, W - 36, y + 14, w=1)
    foot = font(SANS, 14)
    ft = "All six stories were first reported on Friday 27 November 2026."
    tw = d.textlength(ft, font=foot)
    d.text(((W - tw) / 2, y + 22), ft, font=foot, fill=GREY)
    return img


def main():
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    build().save(out, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
