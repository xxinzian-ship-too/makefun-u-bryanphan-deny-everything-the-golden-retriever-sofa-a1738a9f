#!/usr/bin/env python3
# Revision 2026-12-15: submission revision, logic unchanged.
"""Deny Everything: golden retriever in an exploded sofa cushion.
# Revision dec15 v2: fresh cartoon structure, scene unchanged.

Handwritten dec15 v2. Stdlib-only raster cartoon, 1024x1024 PNG written
to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png locally).
"""
import os
import struct
import zlib

SIZE = 1024
pixels = bytearray(SIZE * SIZE * 3)


def paint(x, y, rgb):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        offset = (y * SIZE + x) * 3
        pixels[offset:offset + 3] = bytes(rgb)


def fill_rect(x0, y0, x1, y1, rgb):
    for yy in range(max(0, y0), min(SIZE, y1)):
        for xx in range(max(0, x0), min(SIZE, x1)):
            paint(xx, yy, rgb)


def fill_ellipse(cx, cy, rx, ry, rgb):
    for yy in range(cy - ry, cy + ry + 1):
        for xx in range(cx - rx, cx + rx + 1):
            if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0:
                paint(xx, yy, rgb)


def thick_line(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for step in range(steps + 1):
        xx = round(x0 + (x1 - x0) * step / steps)
        yy = round(y0 + (y1 - y0) * step / steps)
        fill_ellipse(xx, yy, width, width, rgb)


def fluff_cloud(cx, cy, scale, rgb):
    for dx, dy, radius in ((-46, 8, 34), (0, -16, 44), (48, 6, 36),
                           (-22, 22, 30), (26, 24, 32)):
        fill_ellipse(cx + dx * scale // 10, cy + dy * scale // 10,
                     radius * scale // 10, radius * 3 * scale // 40, rgb)


def draw_scene():
    wall = (238, 226, 205)
    floor = (176, 138, 104)
    fill_rect(0, 0, SIZE, 720, wall)
    fill_rect(0, 720, SIZE, SIZE, floor)
    for plank in range(0, SIZE, 128):
        thick_line(plank, 720, plank - 60, SIZE, 3, (150, 114, 84))
    fill_rect(120, 110, 360, 300, (120, 84, 52))
    fill_rect(140, 130, 340, 280, (196, 216, 224))
    fill_ellipse(240, 205, 70, 42, (244, 238, 220))
    sofa = (88, 124, 140)
    sofa_dark = (66, 98, 112)
    fill_rect(150, 470, 874, 800, sofa)
    fill_rect(110, 560, 250, 820, sofa_dark)
    fill_rect(774, 560, 914, 820, sofa_dark)
    fill_ellipse(180, 560, 72, 58, sofa_dark)
    fill_ellipse(844, 560, 72, 58, sofa_dark)
    fill_rect(150, 760, 874, 830, sofa_dark)
    fill_rect(255, 500, 430, 740, (104, 142, 158))
    fill_rect(594, 500, 769, 740, (104, 142, 158))
    fabric = (126, 162, 176)
    for flap in ((430, 740, 512, 560), (512, 560, 594, 740),
                 (430, 600, 512, 700), (594, 600, 512, 700)):
        thick_line(flap[0], flap[1], flap[2], flap[3], 26, fabric)
    stuffing = (252, 250, 244)
    for cx, cy, scale in ((512, 620, 16), (380, 560, 11), (650, 555, 12),
                          (300, 680, 10), (730, 685, 11), (512, 760, 13),
                          (210, 790, 9), (820, 795, 9), (430, 450, 8),
                          (600, 440, 8), (512, 860, 12), (330, 880, 9),
                          (700, 885, 9)):
        fluff_cloud(cx, cy, scale, stuffing)
    for cx, cy in ((250, 420), (770, 410), (180, 620), (850, 630),
                   (390, 350), (640, 340), (512, 300)):
        fluff_cloud(cx, cy, 6, stuffing)
    gold = (222, 168, 84)
    gold_dark = (196, 138, 62)
    cream = (246, 220, 170)
    fill_ellipse(512, 640, 128, 118, gold)
    fill_ellipse(512, 680, 84, 82, cream)
    fill_ellipse(420, 740, 52, 34, gold_dark)
    fill_ellipse(604, 740, 52, 34, gold_dark)
    for toe in (-18, 0, 18):
        thick_line(420 + toe, 724, 420 + toe, 748, 3, (150, 104, 48))
        thick_line(604 + toe, 724, 604 + toe, 748, 3, (150, 104, 48))
    thick_line(620, 700, 716, 640, 22, gold)
    fill_ellipse(724, 634, 34, 24, cream)
    fill_ellipse(512, 452, 118, 104, gold)
    fill_ellipse(402, 470, 40, 86, gold_dark)
    fill_ellipse(622, 470, 40, 86, gold_dark)
    fill_ellipse(512, 512, 62, 44, cream)
    fill_ellipse(512, 486, 26, 17, (52, 40, 36))
    thick_line(512, 503, 512, 522, 4, (90, 64, 44))
    thick_line(512, 522, 486, 536, 4, (90, 64, 44))
    thick_line(512, 522, 538, 536, 4, (90, 64, 44))
    for eye_x in (462, 562):
        fill_ellipse(eye_x, 440, 17, 20, (48, 36, 30))
        fill_ellipse(eye_x + 6, 432, 6, 7, (255, 255, 255))
        thick_line(eye_x - 26, 402, eye_x + 26, 396, 6, gold_dark)
    fluff_cloud(512, 338, 7, stuffing)
    fluff_cloud(430, 600, 7, stuffing)
    fluff_cloud(600, 610, 7, stuffing)


def png_bytes():
    raw = bytearray()
    for yy in range(SIZE):
        raw.append(0)
        raw.extend(pixels[yy * SIZE * 3:(yy + 1) * SIZE * 3])

    def chunk(kind, data):
        block = struct.pack(">I", len(data)) + kind + data
        return block + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    header = struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
            + chunk(b"IEND", b""))


def run():
    draw_scene()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    with open(target, "wb") as handle:
        handle.write(png_bytes())
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
