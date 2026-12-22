#!/usr/bin/env python3
"""Render entry.png: the cat clearly did not knock over that mug.

Original artwork drawn locally with Pillow at 2x, downscaled to
1024x1024. The gag at a glance: a grey cat sits bolt upright with
huge innocent eyes and both paws neatly together, beside a tipped
mug, a coffee spill, wet paw prints leading away from the scene --
and one coffee-wet paw it is trying to hide behind its back.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def rr(d, box, rad, **kw):
    d.rounded_rectangle([c * S for c in box], radius=rad * S, **kw)


def ell(d, box, **kw):
    d.ellipse([c * S for c in box], **kw)


def rect(d, box, **kw):
    d.rectangle([c * S for c in box], **kw)


def line(d, pts, **kw):
    kw["width"] = kw.get("width", 4) * S
    d.line([(x * S, y * S) for x, y in pts], **kw)


def text(d, xy, s, size, fill):
    d.text((xy[0] * S, xy[1] * S), s,
           font=ImageFont.truetype(BOLD, size * S), fill=fill, anchor="mm")


def paw_print(d, cx, cy, scale, fill):
    ell(d, (cx - 16 * scale, cy - 10 * scale, cx + 16 * scale, cy + 14 * scale), fill=fill)
    for dx, dy in [(-22, -18), (-8, -26), (8, -26), (22, -18)]:
        ell(d, (cx + (dx - 7) * scale, cy + (dy - 7) * scale,
                cx + (dx + 7) * scale, cy + (dy + 7) * scale), fill=fill)


def main():
    img = Image.new("RGB", (W, W), (250, 238, 214))
    d = ImageDraw.Draw(img)

    # Wall with a picture frame and a clock, table surface below.
    rect(d, (0, 0, 1024, 640), fill=(252, 243, 222))
    rect(d, (0, 640, 1024, 1024), fill=(196, 140, 92))
    for y in (720, 820, 920):
        line(d, [(0, y), (1024, y)], fill=(176, 120, 76), width=4)
    rr(d, (96, 96, 360, 330), 10, fill=(255, 255, 255), outline=(150, 110, 70), width=8 * S)
    ell(d, (150, 150, 306, 292), fill=(170, 215, 245))
    ell(d, (196, 120, 260, 184), fill=(255, 214, 90))
    d.polygon([120 * S, 306 * S, 220 * S, 220 * S, 336 * S, 306 * S], fill=(120, 190, 130))
    ell(d, (800, 100, 936, 236), fill=(255, 255, 255), outline=(90, 70, 50), width=7 * S)
    line(d, [(868, 168), (868, 126)], fill=(60, 45, 35), width=7)
    line(d, [(868, 168), (902, 186)], fill=(60, 45, 35), width=7)

    # Coffee spill first, so cat and mug sit on top of it.
    ell(d, (560, 760, 980, 930), fill=(112, 66, 38))
    ell(d, (620, 720, 900, 880), fill=(130, 80, 46))
    ell(d, (700, 790, 880, 880), fill=(150, 96, 56))
    for x, y, r in [(540, 830, 16), (960, 760, 12), (910, 940, 18), (600, 930, 10)]:
        ell(d, (x - r, y - r // 2, x + r, y + r // 2), fill=(112, 66, 38))
    # Wet paw prints trailing from the spill toward the cat.
    for cx, cy, sc in [(640, 880, 1.0), (560, 820, 0.95), (500, 880, 0.9), (440, 830, 0.85)]:
        paw_print(d, cx, cy, sc, (112, 66, 38))

    # Tipped mug on its side, coffee still pouring out.
    rr(d, (716, 640, 920, 800), 26, fill=(214, 64, 64), outline=(150, 36, 36), width=6 * S)
    ell(d, (884, 640, 956, 800), fill=(120, 70, 40), outline=(150, 36, 36), width=6 * S)
    ell(d, (902, 668, 940, 772), fill=(84, 48, 26))
    d.arc([640 * S, 660 * S, 760 * S, 800 * S], start=90, end=270,
          fill=(150, 36, 36), width=22 * S)                       # handle
    text(d, (800, 722), "NOT\nME", 40, (255, 255, 255))
    d.polygon([900 * S, 780 * S, 946 * S, 780 * S, 930 * S, 880 * S, 906 * S, 880 * S],
              fill=(112, 66, 38))                                 # pour stream

    # Cat body sitting upright, tail wrapped around its feet.
    ell(d, (220, 520, 560, 900), fill=(150, 158, 172))
    ell(d, (300, 620, 480, 880), fill=(232, 236, 242))            # chest
    d.arc([180 * S, 760 * S, 620 * S, 960 * S], start=20, end=170,
          fill=(128, 136, 152), width=44 * S)                     # tail
    for x in (300, 390, 480):
        line(d, [(x, 880), (x + 26, 922)], fill=(96, 104, 120), width=12)
    # Front legs straight down, paws neatly together: innocence pose.
    rr(d, (322, 700, 386, 884), 28, fill=(150, 158, 172))
    rr(d, (398, 700, 462, 884), 28, fill=(150, 158, 172))
    ell(d, (312, 856, 396, 912), fill=(232, 236, 242))
    ell(d, (388, 856, 472, 912), fill=(232, 236, 242))
    for x in (340, 364, 416, 440):
        line(d, [(x, 876), (x, 898)], fill=(150, 158, 172), width=5)
    # The hidden evidence: a coffee-brown paw tucked behind its back.
    ell(d, (520, 700, 612, 780), fill=(112, 66, 38))
    for i in range(3):
        line(d, [(548 + i * 22, 768), (548 + i * 22, 742)], fill=(84, 48, 26), width=5)

    # Head: ears up, huge innocent eyes looking away from the mug.
    d.polygon([258 * S, 380 * S, 286 * S, 216 * S, 376 * S, 320 * S], fill=(150, 158, 172))
    d.polygon([522 * S, 380 * S, 494 * S, 216 * S, 404 * S, 320 * S], fill=(150, 158, 172))
    d.polygon([288 * S, 352 * S, 304 * S, 262 * S, 354 * S, 320 * S], fill=(255, 190, 190))
    d.polygon([492 * S, 352 * S, 476 * S, 262 * S, 426 * S, 320 * S], fill=(255, 190, 190))
    ell(d, (232, 280, 548, 580), fill=(162, 170, 184))
    ell(d, (318, 440, 462, 566), fill=(240, 243, 247))            # muzzle
    for x in (352, 390, 428):
        line(d, [(x, 300), (x, 348)], fill=(116, 124, 140), width=12)
    for cx in (330, 450):                                         # wide eyes, glancing left
        ell(d, (cx - 46, 376, cx + 46, 472), fill=(255, 255, 255))
        ell(d, (cx - 34, 392, cx + 14, 456), fill=(52, 140, 110))
        ell(d, (cx - 22, 404, cx + 2, 444), fill=(24, 28, 32))
        ell(d, (cx - 16, 398, cx + 2, 416), fill=(255, 255, 255))
    # Raised innocent brows.
    d.arc([282 * S, 336 * S, 378 * S, 396 * S], start=200, end=330, fill=(90, 98, 114), width=8 * S)
    d.arc([402 * S, 336 * S, 498 * S, 396 * S], start=210, end=340, fill=(90, 98, 114), width=8 * S)
    d.polygon([376 * S, 478 * S, 404 * S, 478 * S, 390 * S, 496 * S], fill=(232, 120, 140))
    d.arc([356 * S, 492 * S, 390 * S, 528 * S], start=20, end=130, fill=(110, 90, 90), width=6 * S)
    d.arc([390 * S, 492 * S, 424 * S, 528 * S], start=50, end=160, fill=(110, 90, 90), width=6 * S)
    for y, dy in [(470, -16), (494, 0), (518, 16)]:
        line(d, [(322, y), (222, y + dy)], fill=(120, 124, 134), width=4)
        line(d, [(458, y), (558, y + dy)], fill=(120, 124, 134), width=4)
    ell(d, (268, 462, 322, 498), fill=(255, 190, 180))
    ell(d, (458, 462, 512, 498), fill=(255, 190, 180))
    # Halo of innocence, slightly tilted.
    d.ellipse([300 * S, 168 * S, 480 * S, 216 * S], outline=(250, 200, 60), width=12 * S)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("wrote entry.png 1024x1024")


if __name__ == "__main__":
    main()
