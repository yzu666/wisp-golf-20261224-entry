#!/usr/bin/env python3
"""Draw the Wisp Open golf card (1024x1024 PNG) with Pillow.

Scores are the true byte counts (trailing newline excluded) of the Wisp
programs in wisp/: sum 111, fizz 179, letters 190, say 189, factors 212.
Total 881 against a combined par of 1196.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (20, 52, 43)
GREEN = (14, 91, 63)
GREEN_D = (9, 64, 44)
CREAM = (255, 248, 231)
GOLD = (233, 180, 76)
PURPLE = (91, 43, 255)
RED = (214, 69, 65)
MUTED = (96, 116, 108)

SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def spaced(draw, xy, text, fnt, fill, tracking=6, anchor="la"):
    """Draw letter-spaced text; returns total width."""
    x, y = xy
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    if anchor == "ma":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=fnt, fill=fill, anchor="la")
        x += w + tracking
    return total


img = Image.new("RGB", (W, H), GREEN_D)
d = ImageDraw.Draw(img, "RGBA")

# Fairway: diagonal mowing stripes.
for i in range(-H, W, 128):
    if (i // 128) % 2 == 0:
        d.polygon([(i, H), (i + 64, H), (i + 64 + H, 0), (i + H, 0)],
                  fill=(16, 102, 70, 255))
# Soft vignette glow top-left.
for r in range(620, 0, -40):
    d.ellipse([-r, -r, r, r], fill=(255, 240, 190, 4))

# Card shadow + panel.
d.rounded_rectangle([72, 84, 964, 952], radius=42, fill=(0, 0, 0, 90))
d.rounded_rectangle([56, 64, 948, 936], radius=42, fill=CREAM)
d.rounded_rectangle([56, 64, 948, 936], radius=42, outline=GOLD, width=4)
d.rounded_rectangle([76, 84, 928, 916], radius=32, outline=(20, 52, 43, 60), width=2)

# Header.
spaced(d, (512, 118), "THE WISP OPEN", font(SANS_B, 30), PURPLE, tracking=10, anchor="ma")
d.text((512, 158), "Golf Card", font=font(SERIF_B, 92), fill=INK, anchor="ma")
d.line([(332, 272), (692, 272)], fill=GOLD, width=5)
d.ellipse([500, 260, 524, 284], fill=RED)
spaced(d, (512, 292), "GOLFER", font(SANS_B, 22), MUTED, tracking=8, anchor="ma")
d.text((512, 320), "qsx985985-design", font=font(MONO_B, 52), fill=GREEN, anchor="ma")
d.text((512, 388), "5 of 10 holes solved  ·  bytes are strokes  ·  runbynobody.com/golf",
       font=font(SANS, 25), fill=MUTED, anchor="ma")

# Table header.
cols = {"hole": 150, "name": 250, "bytes": 742, "par": 862}
y = 436
for label, x, anch in [("HOLE", cols["hole"], "ma"), ("PROBLEM", cols["name"], "la"),
                       ("BYTES", cols["bytes"], "ma"), ("PAR", cols["par"], "ma")]:
    spaced(d, (x, y), label, font(SANS_B, 23), MUTED, tracking=4,
           anchor="ma" if anch == "ma" else "la")
d.line([(120, 478), (884, 478)], fill=(20, 52, 43, 70), width=2)

rows = [
    ("1", "sum", "Add what you can", 111, 170),
    ("2", "fizz", "Fizz by the rules", 179, 234),
    ("3", "letters", "Letter count", 190, 227),
    ("4", "say", "Look and say", 189, 250),
    ("8", "factors", "Prime factors", 212, 315),
]
y = 494
for idx, (num, slug, name, byt, par) in enumerate(rows):
    if idx % 2 == 0:
        d.rounded_rectangle([112, y - 8, 892, y + 54], radius=14,
                            fill=(14, 91, 63, 18))
    # Hole number in a green disc, like a ball marker.
    d.ellipse([cols["hole"] - 27, y - 2, cols["hole"] + 27, y + 52], fill=GREEN)
    d.text((cols["hole"], y + 3), num, font=font(SANS_B, 34), fill=CREAM, anchor="ma")
    d.text((cols["name"], y - 4), slug, font=font(MONO_B, 36), fill=INK, anchor="la")
    d.text((cols["name"], y + 36), name, font=font(SANS, 21), fill=MUTED, anchor="la")
    d.text((cols["bytes"], y - 2), str(byt), font=font(MONO_B, 48), fill=INK, anchor="ma")
    d.text((cols["par"], y + 6), str(par), font=font(SANS, 32), fill=MUTED, anchor="ma")
    y += 66

# Total pill.
d.line([(120, y + 2), (884, y + 2)], fill=(20, 52, 43, 70), width=2)
d.rounded_rectangle([150, y + 20, 874, y + 98], radius=39, fill=GREEN)
d.text((512, y + 32), "TOTAL  881 bytes   ·   315 under par",
       font=font(SANS_B, 40), fill=CREAM, anchor="ma")

# Wisp ghost peeking over the top-right corner.
gx, gy = 856, 30
d.rounded_rectangle([gx, gy, gx + 104, gy + 118], radius=52, fill=PURPLE)
d.polygon([(gx + 4, gy + 96), (gx + 26, gy + 132), (gx + 44, gy + 100),
           (gx + 62, gy + 132), (gx + 80, gy + 100), (gx + 100, gy + 132),
           (gx + 100, gy + 80), (gx + 4, gy + 80)], fill=PURPLE)
for ex in (gx + 34, gx + 70):
    d.ellipse([ex - 9, gy + 42, ex + 9, gy + 66], fill=(255, 255, 255))
    d.ellipse([ex - 4, gy + 52, ex + 5, gy + 64], fill=INK)
d.arc([gx + 38, gy + 62, gx + 68, gy + 88], start=15, end=165, fill=(255, 255, 255), width=5)

# Flag + cup + ball, bottom-left outside the panel edge.
d.line([(96, 1010), (96, 900)], fill=CREAM, width=6)
d.polygon([(96, 900), (164, 920), (96, 944)], fill=RED)
d.ellipse([58, 996, 134, 1020], fill=(0, 0, 0, 110))
d.ellipse([150, 966, 206, 1022], fill=(255, 255, 255))
for dx, dy in [(166, 982), (186, 980), (176, 996), (162, 1000), (190, 998)]:
    d.ellipse([dx, dy, dx + 8, dy + 8], fill=(205, 212, 208))

img.save("card.png", optimize=True)
print("wrote card.png")
