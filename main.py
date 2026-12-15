#!/usr/bin/env python3
"""Deny Everything: a golden retriever in exploded sofa fluff.

Draws one 1024x1024 editorial cartoon with Pillow only and writes it to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png for local checks).
"""
import math
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (43, 36, 32)
WALL = (246, 238, 222)
FLOOR = (196, 154, 112)
SOFA = (88, 122, 140)
SOFA_DARK = (63, 93, 110)
FLUFF = (255, 253, 247)
FLUFF_SHADE = (232, 226, 210)
GOLD = (222, 164, 74)
GOLD_LIGHT = (240, 196, 116)
GOLD_DARK = (184, 124, 52)
CREAM = (250, 226, 178)
PINK = (226, 132, 140)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def puff(draw, cx, cy, r, rng):
    for _ in range(7):
        a = rng.uniform(0, math.tau)
        d = rng.uniform(0, r * 0.55)
        rr = r * rng.uniform(0.45, 0.8)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.7
        draw.ellipse([x - rr, y - rr * 0.72, x + rr, y + rr * 0.72],
                     fill=FLUFF, outline=FLUFF_SHADE, width=3)


def draw_room(draw):
    draw.rectangle([0, 0, W, 720], fill=WALL)
    draw.rectangle([0, 720, W, H], fill=FLOOR)
    for x in range(-200, W + 200, 170):
        draw.line([x, H, x + 260, 720], fill=(176, 134, 94), width=5)
    # crooked picture frame: collateral damage
    draw.polygon([(96, 120), (330, 92), (352, 300), (118, 330)],
                 fill=(255, 252, 244), outline=INK, width=10)
    draw.ellipse([180, 150, 268, 238], fill=(244, 205, 92), outline=INK, width=6)
    draw.polygon([(120, 322), (220, 240), (300, 310), (340, 292), (348, 312)],
                 fill=(150, 178, 140))
    draw.line([96, 120, 352, 300], fill=INK, width=4)


def draw_sofa(draw, rng):
    draw.rounded_rectangle([150, 430, 874, 760], 70, fill=SOFA, outline=INK, width=9)
    draw.rounded_rectangle([105, 545, 285, 845], 65, fill=SOFA_DARK, outline=INK, width=9)
    draw.rounded_rectangle([739, 545, 919, 845], 65, fill=SOFA_DARK, outline=INK, width=9)
    draw.rounded_rectangle([235, 690, 789, 865], 45, fill=SOFA, outline=INK, width=9)
    # burst centre cushion: torn fabric flaps around a dark crater
    draw.ellipse([330, 520, 700, 800], fill=(52, 70, 82), outline=INK, width=8)
    for pts in [
        [(360, 560), (470, 610), (390, 680)],
        [(670, 555), (565, 615), (650, 690)],
        [(420, 790), (515, 690), (610, 792)],
        [(345, 690), (455, 665), (400, 780)],
        [(685, 685), (580, 660), (640, 780)],
    ]:
        draw.polygon(pts, fill=SOFA_DARK, outline=INK, width=6)
    draw.line([300, 470, 300, 690], fill=SOFA_DARK, width=7)
    draw.line([724, 470, 724, 690], fill=SOFA_DARK, width=7)
    for x, y in [(240, 560), (784, 560), (240, 640), (784, 640)]:
        draw.ellipse([x - 11, y - 11, x + 11, y + 11], fill=SOFA_DARK, outline=INK, width=4)
    for x in (245, 745):
        draw.rectangle([x, 858, x + 34, 915], fill=(92, 62, 40), outline=INK, width=6)


def draw_fluff_field(draw, rng):
    spots = [
        (512, 640, 150), (390, 590, 95), (640, 585, 100), (300, 700, 85),
        (725, 705, 90), (455, 760, 105), (585, 765, 100), (210, 820, 80),
        (815, 825, 85), (350, 880, 95), (675, 885, 95), (512, 915, 110),
        (150, 650, 60), (880, 640, 62), (255, 480, 55), (775, 470, 58),
        (420, 430, 50), (620, 425, 52), (120, 930, 70), (905, 935, 72),
    ]
    for cx, cy, r in spots:
        puff(draw, cx, cy, r, rng)
    for _ in range(90):
        x, y = rng.uniform(40, 984), rng.uniform(360, 985)
        r = rng.uniform(7, 22)
        draw.ellipse([x - r, y - r * 0.65, x + r, y + r * 0.65],
                     fill=FLUFF, outline=FLUFF_SHADE, width=2)


def draw_dog(draw):
    # feathery tail sweeping out behind the fluff, mid-thump
    draw.polygon([(635, 720), (720, 640), (815, 600), (855, 625),
                  (790, 700), (705, 775), (650, 770)],
                 fill=GOLD, outline=INK, width=8)
    for x0, y0, x1, y1 in [(690, 705, 790, 640), (700, 735, 800, 675),
                           (680, 680, 765, 625)]:
        draw.line([x0, y0, x1, y1], fill=GOLD_DARK, width=5)
    # seated body, chest out, planted in the crater
    draw.ellipse([382, 520, 642, 830], fill=GOLD, outline=INK, width=9)
    draw.ellipse([445, 575, 580, 800], fill=CREAM)
    for x0 in (420, 548):
        draw.rounded_rectangle([x0, 665, x0 + 58, 845], 26, fill=GOLD,
                               outline=INK, width=8)
        draw.ellipse([x0 - 12, 828, x0 + 72, 878], fill=GOLD_LIGHT,
                     outline=INK, width=8)
        for dx in (14, 36):
            draw.line([x0 + dx, 842, x0 + dx, 866], fill=INK, width=4)
    draw.polygon([(408, 330), (330, 400), (355, 590), (445, 545)],
                 fill=GOLD_DARK, outline=INK, width=9)
    draw.polygon([(616, 330), (694, 400), (669, 590), (579, 545)],
                 fill=GOLD_DARK, outline=INK, width=9)
    draw.ellipse([385, 285, 639, 575], fill=GOLD, outline=INK, width=10)
    draw.ellipse([445, 430, 580, 565], fill=CREAM)
    # one tuft of fluff worn like a hat, unacknowledged
    puff(draw, 512, 278, 46, random.Random(7))
    # eyes looking pointedly away from the evidence
    for cx in (465, 560):
        draw.ellipse([cx - 34, 385, cx + 34, 445], fill=(255, 255, 255),
                     outline=INK, width=7)
        draw.ellipse([cx + 2, 400, cx + 30, 432], fill=INK)
        draw.ellipse([cx + 18, 404, cx + 27, 414], fill=(255, 255, 255))
    draw.arc([425, 345, 505, 395], 200, 330, fill=INK, width=9)
    draw.arc([520, 345, 600, 395], 210, 340, fill=INK, width=9)
    draw.ellipse([478, 455, 547, 512], fill=INK)
    draw.ellipse([493, 464, 522, 482], fill=(105, 96, 92))
    draw.line([512, 512, 512, 535], fill=INK, width=7)
    draw.arc([462, 505, 512, 552], 20, 95, fill=INK, width=7)
    draw.arc([512, 505, 562, 552], 85, 160, fill=INK, width=7)
    draw.ellipse([402, 470, 458, 512], fill=PINK)
    draw.ellipse([566, 470, 622, 512], fill=PINK)
    draw.arc([420, 520, 605, 625], 25, 155, fill=(178, 58, 62), width=22)
    draw.ellipse([492, 592, 534, 634], fill=(244, 205, 92), outline=INK, width=5)


def draw_caption(draw):
    draw.rounded_rectangle([238, 58, 786, 168], 48, fill=(255, 255, 255),
                           outline=INK, width=8)
    draw.polygon([(585, 160), (650, 160), (612, 235)], fill=(255, 255, 255))
    draw.line([585, 162, 612, 235], fill=INK, width=7)
    draw.line([650, 162, 612, 235], fill=INK, width=7)
    text = "It was like this\nwhen I got here."
    draw.multiline_text((512, 112), text, font=font(43), fill=INK,
                        anchor="mm", align="center", spacing=2)


# Revision 2026-12-15: rewritten in the submitting session; preview checked.
def main():
    rng = random.Random(20261215)
    img = Image.new("RGB", (W, H), WALL)
    draw = ImageDraw.Draw(img)
    draw_room(draw)
    draw_sofa(draw, rng)
    draw_fluff_field(draw, rng)
    draw_dog(draw)
    for cx, cy, r in [(430, 865, 55), (600, 868, 58), (512, 895, 62)]:
        puff(draw, cx, cy, r, rng)
    draw_caption(draw)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.png"
    img.save(path, format="PNG", optimize=True)
    path.chmod(0o644)
    print(f"wrote {path} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
