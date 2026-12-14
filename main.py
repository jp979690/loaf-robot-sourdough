#!/usr/bin/env python3
"""Draw one PNG: a flour-dusted kitchen robot hoisting its first loaf.

Revised composition: loaf raised so the proud face stays visible.

The joke in one glance: a tiny round robot, apron and face white
with flour, one glowing eye squinting with pride, both stubby arms
hoisting a hilariously lopsided sourdough that leans hard to one
side, with a flour handprint on the board and a dusting of flour
footprints behind it. Warm kitchen, nothing else competing.
Writes /output/entry.png at 1024x1024.
"""

import math
import os

from PIL import Image, ImageDraw

SIZE = 1024  # the gate wants a 1024x1024 image
OUT = "/output/entry.png"

WALL = (252, 238, 214)
WALL_DARK = (240, 216, 178)
COUNTER = (196, 138, 92)
COUNTER_DARK = (168, 112, 70)
INK = (52, 44, 48)
METAL = (168, 184, 196)
METAL_DARK = (116, 134, 150)
METAL_LIGHT = (214, 226, 234)
APRON = (250, 248, 240)
APRON_SHADE = (226, 220, 204)
FLOUR = (255, 253, 246)
EYE = (255, 196, 64)
CHEEK = (250, 170, 150)
CRUST = (196, 124, 58)
CRUST_DARK = (158, 92, 40)
CRUMB = (244, 214, 164)
BOARD = (222, 178, 122)
BOARD_DARK = (188, 144, 92)
RED = (206, 84, 72)
GREEN = (122, 168, 104)


def ellipse(draw, box, fill, outline=None, width=1):
    draw.ellipse(box, fill=fill, outline=outline, width=width)


def draw_kitchen(draw):
    draw.rectangle([0, 0, SIZE, 720], fill=WALL)
    # Warm wall tiles, kept quiet behind the star.
    for x in range(0, SIZE, 128):
        draw.line([x, 0, x, 720], fill=WALL_DARK, width=3)
    for y in range(0, 720, 128):
        draw.line([0, y, SIZE, y], fill=WALL_DARK, width=3)
    # A round window with evening light, upper left.
    ellipse(draw, [70, 60, 300, 290], (255, 226, 160), INK, 6)
    draw.line([185, 66, 185, 284], fill=INK, width=5)
    draw.line([76, 175, 294, 175], fill=INK, width=5)
    ellipse(draw, [120, 100, 170, 150], (255, 244, 200))
    # Hanging utensils, upper right, small and tidy.
    for x, kind in ((800, "spoon"), (880, "whisk"), (950, "ladle")):
        draw.line([x, 40, x, 150], fill=METAL_DARK, width=8)
        if kind == "spoon":
            ellipse(draw, [x - 26, 150, x + 26, 226], METAL, INK, 4)
        elif kind == "whisk":
            for dx in (-24, -8, 8, 24):
                draw.arc([x + dx - 22, 150, x + dx + 22, 268],
                         300, 240, fill=METAL_DARK, width=4)
        else:
            ellipse(draw, [x - 34, 150, x + 34, 214], METAL, INK, 4)
    # Counter the robot stands behind.
    draw.rectangle([0, 720, SIZE, SIZE], fill=COUNTER)
    draw.rectangle([0, 720, SIZE, 756], fill=COUNTER_DARK)
    for x in range(60, SIZE, 170):
        draw.line([x, 800, x + 90, 800], fill=COUNTER_DARK, width=4)
    # A potted herb and a flour sack, framing the scene.
    draw.polygon([(96, 720), (196, 720), (178, 620), (114, 620)],
                 fill=RED, outline=INK)
    for dx, dy in ((-30, -70), (0, -96), (30, -70), (-14, -50), (16, -52)):
        ellipse(draw, [146 + dx - 26, 620 + dy - 26,
                       146 + dx + 26, 620 + dy + 26], GREEN, INK, 3)
    draw.rounded_rectangle([826, 596, 972, 726], radius=26,
                           fill=(238, 224, 196), outline=INK, width=5)
    draw.rectangle([826, 596, 972, 640], fill=(222, 202, 164))
    ellipse(draw, [856, 560, 942, 620], FLOUR, INK, 4)
    draw.text((862, 664), "FLOUR", fill=CRUST_DARK)


def draw_board_and_flour(draw):
    # Wooden board in front, dusted with flour and one handprint.
    draw.rounded_rectangle([212, 806, 812, 934], radius=44,
                           fill=BOARD, outline=INK, width=6)
    draw.arc([260, 826, 764, 916], 10, 170, fill=BOARD_DARK, width=4)
    for cx, cy, r in ((330, 872, 52), (520, 852, 66), (690, 878, 48)):
        ellipse(draw, [cx - r, cy - r // 3, cx + r, cy + r // 3], FLOUR)
    # Flour handprint: a palm and four stubby finger dots.
    ellipse(draw, [612, 838, 668, 884], FLOUR)
    for dx in (-24, -8, 8, 24):
        ellipse(draw, [640 + dx - 9, 806, 640 + dx + 9, 842], FLOUR)
    # Flour footprints wandering off across the counter.
    for cx, cy in ((150, 850), (196, 904), (852, 880), (906, 936)):
        ellipse(draw, [cx - 20, cy - 12, cx + 20, cy + 12], FLOUR)


def draw_robot(draw):
    cx = 512
    # Stubby legs and feet behind the counter line.
    for sign in (-1, 1):
        draw.rounded_rectangle([cx + sign * 92 - 34, 742,
                                cx + sign * 92 + 34, 830], radius=24,
                               fill=METAL_DARK, outline=INK, width=5)
        ellipse(draw, [cx + sign * 92 - 58, 812,
                       cx + sign * 92 + 58, 856], METAL, INK, 5)
    # Round body in a floury apron.
    ellipse(draw, [cx - 196, 430, cx + 196, 790], METAL, INK, 7)
    draw.polygon([(cx - 128, 520), (cx + 128, 520),
                  (cx + 168, 768), (cx - 168, 768)],
                 fill=APRON, outline=INK)
    draw.line([cx - 128, 520, cx - 60, 452], fill=APRON_SHADE, width=16)
    draw.line([cx + 128, 520, cx + 60, 452], fill=APRON_SHADE, width=16)
    draw.rounded_rectangle([cx - 74, 650, cx + 74, 736], radius=18,
                           fill=APRON_SHADE, outline=INK, width=4)
    # Flour splodges all over the apron: the battle scars.
    for fx, fy, r in ((-96, 580, 34), (60, 612, 42), (-30, 700, 30),
                      (112, 706, 26), (8, 556, 24)):
        ellipse(draw, [cx + fx - r, fy - r // 2,
                       cx + fx + r, fy + r // 2], FLOUR)
    # Head: a friendly dome with antenna, dusted white on one side.
    ellipse(draw, [cx - 168, 196, cx + 168, 480], METAL_LIGHT, INK, 7)
    draw.line([cx, 200, cx + 26, 118], fill=METAL_DARK, width=10)
    ellipse(draw, [cx + 2, 84, cx + 54, 136], RED, INK, 5)
    ellipse(draw, [cx - 168, 196, cx + 30, 360], FLOUR)
    ellipse(draw, [cx - 60, 226, cx + 120, 316], FLOUR)
    # Ears like little dials.
    for sign in (-1, 1):
        ellipse(draw, [cx + sign * 168 - 30, 306,
                       cx + sign * 168 + 30, 372], METAL_DARK, INK, 5)
    # One eye wide and glowing, the other squinting with pride.
    ellipse(draw, [cx - 104, 300, cx - 28, 376], INK)
    ellipse(draw, [cx - 88, 316, cx - 44, 360], EYE)
    ellipse(draw, [cx - 74, 326, cx - 58, 342], FLOUR)
    draw.arc([cx + 34, 316, cx + 112, 368], 200, 340, fill=INK, width=11)
    # Flour on the squinting eyelid, cheeks, and a huge proud grin.
    draw.arc([cx + 40, 306, cx + 106, 352], 200, 330, fill=FLOUR, width=9)
    ellipse(draw, [cx - 142, 386, cx - 82, 426], CHEEK)
    ellipse(draw, [cx + 84, 386, cx + 144, 426], CHEEK)
    draw.arc([cx - 62, 368, cx + 62, 462], 15, 165, fill=INK, width=10)
    draw.polygon([(cx - 40, 424), (cx + 40, 424), (cx, 448)], fill=INK)
    # A flour moustache it has not noticed.
    ellipse(draw, [cx - 66, 398, cx - 4, 424], FLOUR)
    ellipse(draw, [cx + 4, 398, cx + 66, 424], FLOUR)


def draw_arms_and_loaf(draw):
    cx = 512
    # Both arms hoisted high, holding the loaf overhead.
    for sign in (-1, 1):
        draw.line([cx + sign * 168, 540, cx + sign * 238, 252],
                  fill=METAL_DARK, width=52)
        draw.line([cx + sign * 168, 540, cx + sign * 238, 252],
                  fill=METAL, width=34)
        ellipse(draw, [cx + sign * 238 - 42, 210,
                       cx + sign * 238 + 42, 294], METAL_LIGHT, INK, 6)
        # Floury mitten fingers gripping the crust.
        for dy in (-26, 0, 26):
            ellipse(draw, [cx + sign * 238 - 20, 252 + dy - 14,
                           cx + sign * 238 + 20, 252 + dy + 14], FLOUR)
    # The loaf: gloriously lopsided, leaning right, sagging left.
    loaf = [(300, 262), (330, 158), (470, 92), (640, 112),
            (740, 196), (724, 282), (560, 312), (380, 306)]
    draw.polygon(loaf, fill=CRUST, outline=INK)
    draw.polygon([(330, 158), (470, 92), (640, 112), (700, 174),
                  (520, 206), (380, 212)], fill=CRUMB)
    # Scoring slashes, none of them straight.
    for x, y in ((420, 152), (520, 138), (616, 158)):
        draw.arc([x - 52, y - 26, x + 52, y + 40], 200, 330,
                 fill=CRUST_DARK, width=10)
    # A droopy ear of crust flopping over the right side.
    draw.polygon([(660, 134), (770, 194), (736, 272), (664, 210)],
                 fill=CRUST_DARK, outline=INK)
    # Flour dust still falling off it, plus proud sparkles.
    for fx, fy in ((360, 420), (470, 446), (600, 430), (700, 404),
                   (300, 300), (748, 150)):
        ellipse(draw, [fx - 9, fy - 9, fx + 9, fy + 9], FLOUR)
    for sx, sy in ((212, 210), (806, 300), (760, 96)):
        for angle in (0, 90, 45, 135):
            rad = math.radians(angle)
            draw.line([sx - 26 * math.cos(rad), sy - 26 * math.sin(rad),
                       sx + 26 * math.cos(rad), sy + 26 * math.sin(rad)],
                      fill=EYE, width=7)


def main():
    canvas = Image.new("RGB", (SIZE, SIZE), WALL)
    draw = ImageDraw.Draw(canvas)
    draw_kitchen(draw)
    draw_robot(draw)
    draw_arms_and_loaf(draw)
    draw_board_and_flour(draw)
    try:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        canvas.save(OUT, "PNG")
    except OSError:
        canvas.save("entry.png", "PNG")


if __name__ == "__main__":
    main()
