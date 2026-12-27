"""Render the lantern shopfront (1024x1024).

The building is itself a giant lantern: cap roof with a hanging ring,
glowing amber glass walls with lanterns in the windows, the shop name on
the sign band and its number, 27, at the door. One building, on a
pavement, nothing cropped.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
NIGHT = (24, 32, 64)
NIGHT_L = (38, 50, 92)
CREAM = (252, 244, 220)
AMBER = (255, 176, 66)
AMBER_L = (255, 205, 110)
AMBER_D = (214, 124, 32)
TEAL = (16, 92, 88)
TEAL_D = (10, 64, 62)
RED = (188, 52, 48)
INK = (30, 30, 44)
PAVE = (96, 100, 118)
PAVE_D = (72, 76, 94)


def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/{name}", size)


def lantern(d, cx, cy, s, body=AMBER, cap=TEAL_D):
    """A small hanging lantern centred at (cx, cy), half-height s."""
    d.line([cx, cy - s - 26, cx, cy - s], fill=CREAM, width=4)
    d.polygon([(cx - s * 0.55, cy - s), (cx + s * 0.55, cy - s),
               (cx + s * 0.34, cy - s * 0.72), (cx - s * 0.34, cy - s * 0.72)], fill=cap)
    d.rounded_rectangle([cx - s * 0.62, cy - s * 0.72, cx + s * 0.62, cy + s * 0.72],
                        s * 0.3, fill=body, outline=cap, width=5)
    d.line([cx, cy - s * 0.72, cx, cy + s * 0.72], fill=cap, width=4)
    d.rectangle([cx - s * 0.34, cy + s * 0.72, cx + s * 0.34, cy + s * 0.92], fill=cap)
    d.ellipse([cx - s * 0.2, cy - s * 0.34, cx + s * 0.2, cy + s * 0.34], fill=CREAM)


def main():
    img = Image.new("RGB", (1024, 1024), NIGHT)
    d = ImageDraw.Draw(img)
    serif_b = "dejavu/DejaVuSerif-Bold.ttf"
    sans_b = "dejavu/DejaVuSans-Bold.ttf"
    sans = "dejavu/DejaVuSans.ttf"

    # Night sky: gradient bands, stars, moon
    for i in range(32):
        t = i / 31
        col = tuple(int(NIGHT[c] + (NIGHT_L[c] - NIGHT[c]) * t) for c in range(3))
        d.rectangle([0, i * 27, 1024, (i + 1) * 27], fill=col)
    stars = [(70, 90), (160, 200), (90, 330), (930, 120), (860, 250), (950, 380),
             (210, 70), (800, 60), (60, 520), (965, 560), (140, 640), (890, 660)]
    for x, y in stars:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=CREAM)
    d.ellipse([862, 62, 946, 146], fill=CREAM)
    d.ellipse([884, 84, 902, 102], fill=(232, 220, 196))
    d.ellipse([912, 112, 926, 126], fill=(232, 220, 196))

    # The lantern building: glass body
    bx0, bx1, by0, by1 = 262, 762, 300, 856
    d.rounded_rectangle([bx0, by0, bx1, by1], 90, fill=AMBER_L, outline=TEAL_D, width=14)
    # vertical ribs of the lantern frame
    for fx in (bx0 + 84, bx0 + 168, 512, bx1 - 168, bx1 - 84):
        d.line([fx, by0 + 26, fx, by1 - 26], fill=AMBER_D, width=10)
    d.line([bx0 + 18, 560, bx1 - 18, 560], fill=AMBER_D, width=10)

    # Cap roof + hanging ring (the lantern's top)
    d.polygon([(212, 312), (812, 312), (668, 196), (356, 196)], fill=TEAL)
    d.polygon([(212, 312), (812, 312), (762, 262), (262, 262)], fill=TEAL_D)
    d.rectangle([452, 150, 572, 200], fill=TEAL_D)
    d.ellipse([472, 62, 552, 152], outline=AMBER, width=14)

    # Sign band across the glass, name in large letters
    d.rounded_rectangle([222, 330, 802, 452], 26, fill=TEAL_D, outline=AMBER, width=6)
    d.text((512, 372), "THE LANTERN SHOP", font=font(serif_b, 47), fill=CREAM, anchor="mm")
    d.text((512, 424), "light for night owls · open all night", font=font(sans, 28),
           fill=AMBER_L, anchor="mm")

    # Windows with lanterns for sale (upper glass, left and right of door)
    for wx in (368, 656):
        d.rounded_rectangle([wx - 78, 486, wx + 78, 668], 22, fill=(255, 226, 160),
                            outline=TEAL_D, width=8)
        lantern(d, wx, 578, 62)
    d.text((368, 700), "from $2", font=font(sans_b, 30), fill=TEAL_D, anchor="mm")
    d.text((664, 700), "warm glow", font=font(sans_b, 26), fill=TEAL_D, anchor="mm")

    # Door in the middle, number 27 above it
    d.rounded_rectangle([446, 560, 578, 856], 30, fill=TEAL, outline=TEAL_D, width=10)
    d.rounded_rectangle([470, 592, 554, 706], 18, fill=(255, 226, 160), outline=TEAL_D, width=6)
    lantern(d, 512, 650, 40)
    d.ellipse([548, 742, 568, 762], fill=AMBER)  # knob
    d.ellipse([466, 472, 558, 552], fill=RED, outline=CREAM, width=6)
    d.text((512, 512), "27", font=font(sans_b, 52), fill=CREAM, anchor="mm")

    # Base plinth + pavement
    d.rectangle([232, 856, 792, 892], fill=TEAL_D)
    d.rectangle([0, 892, 1024, 1024], fill=PAVE)
    for x in range(0, 1025, 128):
        d.line([x, 892, x - 40, 1024], fill=PAVE_D, width=6)
    d.line([0, 958, 1024, 958], fill=PAVE_D, width=6)
    # pool of warm light spilling from the shop
    d.ellipse([300, 900, 724, 986], fill=(255, 196, 96))

    # Two street lanterns flanking the shop
    for lx in (128, 896):
        d.line([lx, 892, lx, 640], fill=INK, width=12)
        d.line([lx, 640, lx + (44 if lx < 512 else -44), 616], fill=INK, width=10)
        lantern(d, lx + (58 if lx < 512 else -58), 676, 46)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
