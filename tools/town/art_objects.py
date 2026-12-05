"""Outdoor objects, buildings, furniture and item icons."""
import random

from pix import Img, shade, mix, rgba

OUT = "#2b2230"


def box(img, x, y, w, h, c, hi=1.18, lo=0.78):
    img.rect(x, y, w, h, c)
    img.hline(x, y, w, shade(c, hi))
    img.vline(x, y, h, shade(c, hi))
    img.hline(x, y + h - 1, w, shade(c, lo))
    img.vline(x + w - 1, y, h, shade(c, lo))


# ---------------------------------------------------------------- outdoors
def tree(kind="round"):
    t = Img(32, 32)
    t.shadow(16, 28, 11, 3)
    if kind == "pine":
        t.rect(14, 22, 4, 8, "#6b4528")
        t.vline(14, 22, 8, "#8a5c36")
        for i, (y, hw) in enumerate(((2, 5), (8, 8), (14, 11), (20, 13))):
            for r in range(hw + 1):
                row = y + int(r * 0.9) if False else y + r * 6 // max(hw, 1)
            col = ["#2f7d46", "#2a7140", "#256838", "#205c31"][i]
            for k in range(7):
                yy = y + k
                half = hw * (k + 1) // 7 + 1
                t.hline(16 - half, yy, half * 2, shade(col, 1.0 - 0.0))
                t.px(16 - half, yy, shade(col, 1.25))
                t.px(16 + half - 1, yy, shade(col, 0.75))
        return t.outline(OUT)
    t.rect(14, 20, 5, 9, "#6b4528")
    t.vline(14, 20, 9, "#8a5c36")
    t.vline(18, 20, 9, "#553620")
    # canopy: three overlapping blobs, lit from the top-left
    blobs = [(10, 14, 8, 7), (22, 14, 8, 7), (16, 8, 10, 8), (16, 17, 11, 6)]
    for cx, cy, rx, ry in blobs:
        t.ellipse(cx, cy, rx, ry, "#3f9a4a")
    for cx, cy, rx, ry in blobs:
        t.ellipse(cx - 1.5, cy - 1.5, rx - 2.5, ry - 2.5, "#52b05a")
    for cx, cy, rx, ry in ((12, 9, 3, 2), (20, 11, 2.5, 2), (9, 15, 2, 1.5)):
        t.ellipse(cx, cy, rx, ry, "#78cd73")
    rnd = random.Random(4)
    for _ in range(10):
        t.px(rnd.randrange(6, 27), rnd.randrange(14, 24), "#2f7d3b")
    return t.outline(OUT)


def bush():
    t = Img(16, 16)
    t.shadow(8, 13, 6, 2)
    for cx, cy, rx, ry in ((5, 9, 4, 4), (11, 9, 4, 4), (8, 7, 5, 4)):
        t.ellipse(cx, cy, rx, ry, "#3f9a4a")
    for cx, cy, rx, ry in ((5, 8, 2.5, 2.5), (11, 8, 2.5, 2.5), (8, 6, 3, 2.5)):
        t.ellipse(cx - 0.5, cy - 0.5, rx, ry, "#58b861")
    t.px(6, 5, "#8fdc8a")
    t.px(7, 5, "#8fdc8a")
    return t.outline(OUT)


FLOWER_COLORS = {
    "red": "#e8433f", "orange": "#f28c28", "yellow": "#f7d84a", "blue": "#4a7be0",
    "purple": "#9b5de5", "pink": "#f58fb4", "white": "#f6f6f6",
}


def flowerbed(color):
    t = Img(16, 16)
    t.rect(1, 9, 14, 6, "#6e4a2e")
    t.hline(1, 9, 14, "#8a6140")
    t.hline(1, 14, 14, "#4f3320")
    stems = [(3, 5), (8, 3), (12, 5), (5, 9), (10, 9)]
    for x, y in stems:
        t.vline(x, y + 2, 12 - y - 1 if y + 2 < 13 else 1, "#3f9a4a")
        t.px(x - 1, y + 4, "#58b861")
        t.px(x + 1, y + 5, "#58b861")
    for x, y in stems:
        t.px(x, y, mix(color, "#000000", 0.0))
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            t.px(x + dx, y + dy, color)
        t.px(x, y, "#f7e07a" if color != "yellow" else "#d6a31c")
        t.px(x - 1, y - 1, shade(color, 1.2))
    return t.outline(OUT)


def mailbox():
    t = Img(16, 16)
    t.shadow(8, 14, 4, 1.5)
    t.rect(7, 8, 2, 7, "#7a5a3c")
    box(t, 3, 2, 10, 7, "#3f6fd1")
    t.hline(3, 5, 10, shade("#3f6fd1", 0.85))
    t.rect(11, 0, 2, 4, "#e8433f")
    t.px(5, 3, "#9fc0ff")
    return t.outline(OUT)


def fence(vertical=False):
    t = Img(16, 16)
    wood, lt, dk = "#d8b078", "#ecc994", "#a9814e"
    if not vertical:
        t.rect(0, 7, 16, 2, dk)
        t.hline(0, 7, 16, lt)
        t.rect(0, 11, 16, 2, dk)
        t.hline(0, 11, 16, lt)
        for x in (2, 10):
            t.rect(x, 3, 4, 11, wood)
            t.vline(x, 3, 11, lt)
            t.vline(x + 3, 3, 11, dk)
            t.px(x + 1, 2, wood)
            t.px(x + 2, 2, wood)
    else:
        t.rect(6, 0, 4, 16, "#00000000")
        t.rect(5, 0, 2, 16, dk)
        t.vline(5, 0, 16, lt)
        t.rect(9, 0, 2, 16, dk)
        for y in (2, 10):
            t.rect(4, y, 8, 4, wood)
            t.hline(4, y, 8, lt)
            t.hline(4, y + 3, 8, dk)
    return t.outline(OUT)


def bench():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 2, 4, 28, 4, "#b98a52")
    box(t, 2, 8, 28, 3, "#a67a45")
    for x in (3, 25):
        t.rect(x, 11, 3, 4, "#6e5a4a")
    for x in (3, 26):
        t.rect(x, 2, 2, 7, "#6e5a4a")
    return t.outline(OUT)


def lamp_post():
    t = Img(16, 32)
    t.shadow(8, 29, 4, 1.5)
    t.rect(7, 8, 2, 21, "#4a4f58")
    t.vline(7, 8, 21, "#6a707c")
    t.rect(5, 27, 6, 3, "#3a3e46")
    box(t, 4, 2, 8, 7, "#fff1a8", 1.1, 0.8)
    t.rect(3, 1, 10, 2, "#3a3e46")
    t.hline(5, 4, 6, "#ffffff")
    return t.outline(OUT)


def car(color):
    t = Img(32, 16)
    t.shadow(16, 14, 14, 2)
    box(t, 2, 6, 28, 7, color, 1.2, 0.72)
    t.rect(8, 2, 14, 5, shade(color, 1.05))
    t.hline(8, 2, 14, shade(color, 1.25))
    t.rect(10, 3, 4, 3, "#bfe3f6")
    t.rect(16, 3, 4, 3, "#bfe3f6")
    t.px(11, 3, "#ffffff")
    for x in (6, 22):
        t.ellipse(x + 2, 13, 3, 3, "#2a2a30")
        t.ellipse(x + 2, 13, 1.2, 1.2, "#b9bcc4")
    t.rect(28, 8, 2, 2, "#ffe58a")
    t.rect(2, 8, 2, 2, "#e8433f")
    return t.outline(OUT)


def leaves(variant):
    t = Img(16, 16)
    rnd = random.Random(40 + variant)
    cols = ["#d9772b", "#e9a23a", "#b8542a", "#c9a227"]
    cx, cy = 8, 9
    for _ in range(38):
        x, y = int(cx + rnd.gauss(0, 3.2)), int(cy + rnd.gauss(0, 2.4))
        if not (1 <= x <= 14 and 3 <= y <= 14):
            continue
        c = rnd.choice(cols)
        t.px(x, y, c)
        t.px(x + 1, y, shade(c, 0.82))
        t.px(x, y - 1, shade(c, 1.2))
    return t


def doghouse():
    t = Img(16, 16)
    t.shadow(8, 14, 7, 2)
    box(t, 2, 7, 12, 8, "#c98a52")
    for y in range(0, 6):
        t.hline(1 + (5 - y) // 2 * 0 + 1 - 0, 2 + y, 14, "#b5473f" if y else "#8f322d")
    t.rect(6, 9, 4, 6, "#2b1e1a")
    t.hline(5, 8, 6, "#7a4a2a")
    return t.outline(OUT)


def coop():
    t = Img(32, 32)
    t.shadow(16, 29, 13, 2)
    box(t, 3, 14, 26, 15, "#d6a56a")
    for x in range(5, 28, 4):
        t.vline(x, 15, 13, shade("#d6a56a", 0.85))
    for i in range(10):
        t.hline(1 + i // 3, 3 + i, 30 - 2 * (i // 3), "#b5473f" if i % 2 == 0 else "#a13d36")
    t.hline(1, 3, 30, "#d9665c")
    t.rect(12, 19, 8, 10, "#3b2a22")
    t.rect(14, 17, 4, 2, "#3b2a22")
    t.hline(10, 28, 12, "#8a6a4a")
    return t.outline(OUT)


def shed():
    t = Img(32, 32)
    t.shadow(16, 29, 13, 2)
    box(t, 3, 14, 26, 15, "#9aa3ad")
    for x in range(5, 28, 3):
        t.vline(x, 15, 13, shade("#9aa3ad", 0.88))
    for i in range(11):
        t.hline(1 + i // 4, 3 + i, 30 - 2 * (i // 4), "#6b4a38" if i % 2 == 0 else "#5d3f2f")
    t.hline(1, 3, 30, "#8a6a52")
    t.rect(11, 18, 10, 11, "#6a4a36")
    t.frame(11, 18, 10, 11, "#3b281c")
    t.px(19, 24, "#e9c46a")
    return t.outline(OUT)


def rock():
    t = Img(16, 16)
    t.shadow(8, 13, 6, 2)
    t.ellipse(8, 9, 6, 4.5, "#8e949c")
    t.ellipse(7, 8, 4, 3, "#a9afb7")
    t.hline(5, 6, 3, "#c6cbd2")
    return t.outline(OUT)


def veg(kind):
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#6e4a2e")
    t.hline(0, 14, 16, "#5a3b24")
    if kind == "carrot":
        for x in (4, 8, 12):
            t.vline(x, 7, 5, "#3f9a4a")
            t.px(x - 1, 6, "#58b861")
            t.px(x + 1, 6, "#58b861")
            t.px(x, 12, "#f28c28")
            t.px(x, 13, "#d97514")
    elif kind == "tomato":
        t.vline(5, 3, 11, "#7a5a3c")
        t.vline(11, 3, 11, "#7a5a3c")
        for (x, y) in ((4, 5), (6, 8), (10, 6), (12, 10), (5, 11)):
            t.rect(x, y, 2, 2, "#e8433f")
            t.px(x, y - 1, "#3f9a4a")
        for (x, y) in ((3, 3), (7, 4), (9, 3), (13, 5)):
            t.ellipse(x, y, 2, 1.5, "#4aa84f")
    else:  # cabbage
        for (x, y) in ((4, 9), (11, 9)):
            t.ellipse(x, y, 4, 3.5, "#6cc26f")
            t.ellipse(x - 0.5, y - 0.5, 2.5, 2, "#9be08e")
            t.px(x - 1, y - 1, "#d3f5c8")
    return t.outline(OUT)


# --------------------------------------------------------------- buildings
def building(wt, ht, wall, roof, door_col="#7a4a2a", awning=None, chimney=False, sign=None):
    """A front-on house: roof on top, wall below, door in the bottom row's middle tile."""
    W, H = wt * 16, ht * 16
    t = Img(W, H)
    t.shadow(W // 2, H - 2, W // 2 - 4, 3)
    roof_h = 32
    # walls
    wy = roof_h - 4
    box(t, 3, wy, W - 6, H - wy - 1, wall, 1.1, 0.8)
    for y in range(wy + 3, H - 2, 4):
        t.hline(4, y, W - 8, shade(wall, 0.9))
    # roof, with an overhang and shingle rows
    for r in range(roof_h):
        inset = (roof_h - 1 - r) * 3 // 8
        col = roof if (r // 4) % 2 == 0 else shade(roof, 0.9)
        t.hline(inset, r, W - 2 * inset, col)
        t.px(inset, r, shade(roof, 1.25))
        t.px(W - 1 - inset, r, shade(roof, 0.7))
    t.hline(1, roof_h - 1, W - 2, shade(roof, 0.65))
    t.hline(0, roof_h, W, "#00000040")
    t.hline(0, 0, W, "#00000000")
    for x in range(6, W - 6, 6):
        t.vline(x, 4, roof_h - 8, shade(roof, 0.84))
    if chimney:
        t.rect(W - 24, 0, 8, 12, "#b8553f")
        t.hline(W - 25, 0, 10, "#7d3a2b")
        t.vline(W - 24, 0, 12, "#d2705a")
    # windows: one upper pair, with a flower box under each
    for x in ((10, W - 26) if wt >= 5 else (8, W - 24)):
        window(t, x, wy + 6)
        t.rect(x - 1, wy + 19, 18, 3, "#8a6a4a")
        for k in range(0, 16, 4):
            t.px(x + k, wy + 18, "#e8433f" if (k // 4) % 2 == 0 else "#f58fb4")
            t.px(x + k + 1, wy + 18, "#3f9a4a")
    # door in bottom-centre tile
    dx = W // 2 - 8
    door(t, dx, H - 16, door_col)
    if awning:
        a1, a2 = awning
        ay = H - 36
        for x in range(4, W - 4):
            c = a1 if (x // 6) % 2 == 0 else a2
            t.vline(x, ay, 8, c)
        t.hline(4, ay, W - 8, "#ffffff40")
        t.hline(4, ay + 8, W - 8, "#00000040")
        for x in range(4, W - 4, 6):
            t.px(x + 2, ay + 8, a1 if (x // 6) % 2 == 0 else a2)
            t.px(x + 3, ay + 8, a1 if (x // 6) % 2 == 0 else a2)
    if sign:
        sx, sy = W // 2 - 14, 10
        box(t, sx, sy, 28, 12, "#fff7df", 1.0, 0.8)
        t.frame(sx, sy, 28, 12, "#7a5a3c")
        if sign == "coin":
            t.ellipse(sx + 14, sy + 6, 4, 4, "#f2c230")
            t.ellipse(sx + 14, sy + 6, 2.5, 2.5, "#ffe68a")
            t.px(sx + 14, sy + 6, "#c4901c")
    return t.outline(OUT)


def window(t, x, y):
    t.rect(x - 1, y - 1, 18, 14, "#fff7ef")
    t.rect(x, y, 16, 12, "#9fd3ee")
    t.hline(x, y, 16, "#cdeaf8")
    t.vline(x + 7, y, 12, "#fff7ef")
    t.hline(x, y + 5, 16, "#fff7ef")
    t.hline(x - 1, y + 12, 18, "#8a6a4a")
    t.px(x + 2, y + 2, "#ffffff")
    t.px(x + 3, y + 2, "#ffffff")


def door(t, x, y, col):
    t.rect(x + 2, y + 1, 12, 15, col)
    t.vline(x + 2, y + 1, 15, shade(col, 1.25))
    t.vline(x + 13, y + 1, 15, shade(col, 0.7))
    t.hline(x + 2, y + 1, 12, shade(col, 0.6))
    t.rect(x + 4, y + 3, 8, 5, "#cfe9f5")
    t.hline(x + 4, y + 3, 8, "#ffffff")
    t.px(x + 11, y + 10, "#f2c230")
    t.rect(x + 1, y + 15, 14, 1, "#8f8f96")


# --------------------------------------------------------------- furniture
def bed():
    t = Img(32, 32)
    box(t, 1, 2, 30, 29, "#9a6b3f", 1.2, 0.7)
    box(t, 3, 5, 26, 25, "#f4f1ea", 1.05, 0.85)
    box(t, 6, 6, 20, 7, "#ffffff", 1.0, 0.88)
    t.hline(7, 7, 18, "#e8e4dc")
    for y in range(15, 30):
        t.hline(4, y, 24, "#5b86d6" if (y // 2) % 2 == 0 else "#4f78c6")
    t.hline(4, 15, 24, "#9bb8f0")
    t.rect(4, 15, 24, 1, "#dfe8fb")
    return t.outline(OUT)


def sofa(color="#c0504d"):
    t = Img(32, 16)
    box(t, 1, 1, 30, 7, shade(color, 0.9))
    box(t, 4, 3, 11, 6, color)
    box(t, 17, 3, 11, 6, color)
    box(t, 0, 5, 5, 10, shade(color, 0.85))
    box(t, 27, 5, 5, 10, shade(color, 0.85))
    box(t, 4, 9, 24, 5, color)
    t.hline(4, 9, 24, shade(color, 1.3))
    return t.outline(OUT)


def armchair(color="#4f9d7a"):
    t = Img(16, 16)
    box(t, 2, 1, 12, 6, shade(color, 0.9))
    box(t, 4, 3, 8, 5, color)
    box(t, 1, 5, 4, 9, shade(color, 0.85))
    box(t, 11, 5, 4, 9, shade(color, 0.85))
    box(t, 4, 8, 8, 6, color)
    return t.outline(OUT)


def table(w=32):
    t = Img(w, 16)
    t.rect(2, 11, 3, 4, "#7a5230")
    t.rect(w - 5, 11, 3, 4, "#7a5230")
    box(t, 0, 2, w, 10, "#c78d57", 1.15, 0.75)
    t.hline(2, 4, w - 4, "#d9a56f")
    # a plate and a cup
    t.ellipse(9, 7, 3.5, 2.2, "#f4f4f4")
    t.ellipse(9, 7, 2, 1.2, "#dcdcdc")
    t.rect(w - 10, 5, 3, 4, "#f2f2f2")
    t.px(w - 9, 6, "#b5473f")
    return t.outline(OUT)


def chair():
    t = Img(16, 16)
    t.rect(4, 1, 8, 6, "#a8743f")
    t.hline(4, 1, 8, "#c9945a")
    box(t, 3, 7, 10, 5, "#c78d57")
    for x in (3, 11):
        t.rect(x, 12, 2, 3, "#7a5230")
    return t.outline(OUT)


def fridge(color="#e9edf1", shop=False):
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, color, 1.1, 0.8)
    t.hline(2, 13, 12, "#9aa3ad")
    t.vline(12, 4, 6, "#8a929c")
    t.vline(12, 16, 9, "#8a929c")
    if shop:
        t.rect(3, 3, 10, 9, "#b7e1f5")
        for x, y, c in ((4, 5, "#f2c230"), (8, 6, "#e8433f"), (5, 9, "#6cc26f"), (10, 9, "#fafafa")):
            t.rect(x, y, 3, 3, c)
        t.rect(3, 15, 10, 13, "#b7e1f5")
        for x, y, c in ((4, 17, "#fafafa"), (8, 18, "#f2c230"), (5, 22, "#fafafa"), (9, 23, "#e8433f")):
            t.rect(x, y, 3, 4, c)
    return t.outline(OUT)


def stove():
    t = Img(16, 16)
    box(t, 1, 3, 14, 12, "#dfe3e8", 1.1, 0.8)
    t.rect(1, 1, 14, 3, "#3a3e46")
    for (x, y) in ((4, 2), (10, 2)):
        t.ellipse(x + 0.5, y + 0.5, 2.5, 1.5, "#d65a3a")
    t.rect(3, 6, 10, 7, "#2b2f36")
    t.hline(3, 5, 10, "#9aa3ad")
    t.hline(4, 7, 8, "#555b66")
    return t.outline(OUT)


def counter(sink=False, wood="#b98550"):
    t = Img(16, 16)
    box(t, 0, 3, 16, 12, wood, 1.12, 0.78)
    t.rect(0, 1, 16, 4, "#d9dde2")
    t.hline(0, 1, 16, "#f3f5f7")
    t.hline(0, 4, 16, "#9aa3ad")
    t.vline(8, 6, 8, shade(wood, 0.7))
    t.px(6, 9, "#e9c46a")
    t.px(10, 9, "#e9c46a")
    if sink:
        t.rect(3, 1, 10, 3, "#aeb6bf")
        t.rect(4, 2, 8, 2, "#7fa2bd")
        t.vline(8, 0, 2, "#c6ccd3")
    return t.outline(OUT)


def toilet():
    t = Img(16, 16)
    box(t, 3, 1, 10, 5, "#f1f3f5", 1.0, 0.85)
    t.ellipse(8, 10, 5, 4.5, "#f6f7f9")
    t.ellipse(8, 10, 3, 2.5, "#c9dbe6")
    t.rect(7, 13, 2, 2, "#d9dde2")
    return t.outline(OUT)


def bathtub():
    t = Img(32, 16)
    box(t, 0, 1, 32, 14, "#f3f5f7", 1.0, 0.85)
    t.rect(3, 3, 26, 10, "#9ed0ea")
    t.hline(3, 3, 26, "#c9e8f6")
    t.hline(5, 6, 8, "#d6f0fb")
    t.rect(27, 0, 3, 3, "#aeb6bf")
    return t.outline(OUT)


def basin():
    t = Img(16, 16)
    box(t, 2, 6, 12, 9, "#e9edf1", 1.1, 0.8)
    t.ellipse(8, 9, 4.5, 2.6, "#9ed0ea")
    t.rect(7, 5, 2, 3, "#aeb6bf")
    t.rect(3, 0, 10, 5, "#cfe6ef")
    t.frame(3, 0, 10, 5, "#8a929c")
    t.px(5, 1, "#ffffff")
    return t.outline(OUT)


def washer():
    t = Img(16, 16)
    box(t, 1, 1, 14, 14, "#e9edf1", 1.1, 0.8)
    t.ellipse(8, 9, 4.5, 4.5, "#aeb6bf")
    t.ellipse(8, 9, 3.2, 3.2, "#6fa8d6")
    t.px(5, 3, "#e8433f")
    t.px(8, 3, "#4a7be0")
    return t.outline(OUT)


def tv():
    t = Img(16, 16)
    box(t, 1, 8, 14, 7, "#7a5230")
    t.rect(1, 1, 14, 9, "#26282e")
    t.rect(2, 2, 12, 7, "#3f7cc0")
    t.hline(2, 2, 12, "#7fb4ea")
    t.px(10, 5, "#f2c230")
    t.px(5, 6, "#e8433f")
    return t.outline(OUT)


def bookshelf():
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#9a6b3f", 1.15, 0.7)
    cols = ["#e8433f", "#4a7be0", "#f2c230", "#6cc26f", "#9b5de5", "#f28c28"]
    for r, y in enumerate((3, 12, 21)):
        t.rect(2, y, 12, 8, "#6b4528")
        x = 3
        for i in range(5):
            w = 2 + (i + r) % 2
            h = 6 - (i % 2)
            t.rect(x, y + 7 - h, w, h, cols[(i + r * 2) % len(cols)])
            x += w
        t.hline(2, y + 8, 12, "#c99562")
    return t.outline(OUT)


def floor_lamp():
    t = Img(16, 32)
    t.shadow(8, 29, 4, 1.5)
    t.rect(7, 9, 2, 19, "#7a5a3c")
    t.rect(5, 27, 6, 3, "#5a4430")
    for y in range(2, 10):
        half = 3 + (y - 2) // 2
        t.hline(8 - half, y, half * 2, "#ffe9a8" if y > 3 else "#fff5cc")
    t.hline(4, 9, 8, "#d9b85a")
    return t.outline(OUT)


def plant():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    box(t, 4, 9, 8, 6, "#c0663f", 1.2, 0.75)
    t.hline(3, 9, 10, "#d98059")
    for (x, y, rx, ry) in ((5, 5, 3, 4), (11, 5, 3, 4), (8, 3, 3, 4), (8, 7, 4, 3)):
        t.ellipse(x, y, rx, ry, "#3f9a4a")
    t.ellipse(7, 3, 1.5, 2, "#78cd73")
    return t.outline(OUT)


def rug():
    t = Img(16, 16)
    t.rect(1, 2, 14, 12, "#3f6fd1")
    t.frame(1, 2, 14, 12, "#f6e7b8")
    t.rect(3, 4, 10, 8, "#7aa2f0")
    t.rect(5, 6, 6, 4, "#f6e7b8")
    return t


def painting(kind=0):
    t = Img(16, 16)
    box(t, 1, 2, 14, 11, "#8a5a2e", 1.25, 0.7)
    t.rect(3, 4, 10, 7, "#9fd3ee")
    t.rect(3, 8, 10, 3, "#6cc26f")
    t.ellipse(10, 6, 1.8, 1.8, "#f7d84a")
    t.px(5, 8, "#3f9a4a")
    t.px(6, 7, "#3f9a4a")
    return t.outline(OUT)


def clock():
    t = Img(16, 16)
    t.ellipse(8, 8, 6.5, 6.5, "#8a5a2e")
    t.ellipse(8, 8, 5, 5, "#fbf6ea")
    t.vline(8, 4, 5, "#2b2230")
    t.hline(8, 8, 3, "#2b2230")
    t.px(8, 8, "#e8433f")
    return t.outline(OUT)


def mirror():
    t = Img(16, 16)
    box(t, 3, 1, 10, 14, "#c9a45c", 1.25, 0.7)
    t.rect(5, 3, 6, 10, "#cfeaf7")
    t.vline(6, 4, 4, "#ffffff")
    t.px(7, 3, "#ffffff")
    return t.outline(OUT)


def piano():
    t = Img(32, 16)
    box(t, 0, 1, 32, 8, "#2b2f36", 1.3, 0.7)
    t.rect(2, 3, 28, 1, "#4a505c")
    box(t, 0, 9, 32, 6, "#f6f6f6", 1.0, 0.8)
    for x in range(2, 31, 3):
        t.vline(x, 10, 5, "#c8c8cc")
    for x in (3, 6, 12, 15, 18, 24, 27):
        t.rect(x, 9, 2, 3, "#2b2f36")
    return t.outline(OUT)


def desk():
    t = Img(32, 16)
    box(t, 0, 4, 32, 10, "#b98550", 1.15, 0.75)
    t.rect(1, 13, 3, 3, "#7a5230")
    t.rect(28, 13, 3, 3, "#7a5230")
    t.rect(10, 0, 10, 6, "#26282e")
    t.rect(11, 1, 8, 4, "#7fb4ea")
    t.rect(8, 6, 14, 3, "#cfd3d8")
    t.rect(24, 5, 3, 4, "#e8433f")
    return t.outline(OUT)


def fishtank():
    t = Img(16, 16)
    box(t, 1, 5, 14, 10, "#7a5230")
    t.rect(2, 1, 12, 8, "#9fd3ee")
    t.frame(2, 1, 12, 8, "#dff3fb")
    t.rect(4, 4, 3, 2, "#f28c28")
    t.px(7, 5, "#f28c28")
    t.px(5, 4, "#ffffff")
    t.px(10, 6, "#6cc26f")
    t.px(10, 5, "#6cc26f")
    return t.outline(OUT)


def window_decor():
    t = Img(16, 16)
    t.rect(1, 1, 14, 12, "#fff7ef")
    t.rect(2, 2, 12, 10, "#9fd3ee")
    t.rect(2, 8, 12, 4, "#8cd07f")
    t.vline(8, 2, 10, "#fff7ef")
    t.hline(2, 7, 12, "#fff7ef")
    t.rect(0, 13, 16, 2, "#8a6a4a")
    t.px(4, 4, "#ffffff")
    t.px(5, 4, "#ffffff")
    return t.outline(OUT)


# ----------------------------------------------------------------- the shop
def shop_shelf():
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#c9a06a", 1.15, 0.72)
    colors = ["#e8433f", "#f2c230", "#6cc26f", "#4a7be0", "#f28c28", "#fafafa"]
    for r, y in enumerate((3, 12, 21)):
        t.rect(2, y, 12, 8, "#8a6a42")
        for i in range(4):
            t.rect(3 + i * 3, y + 2 + (i % 2), 2, 5 - (i % 2), colors[(i + r * 2) % 6])
        t.hline(2, y + 8, 12, "#e0b985")
    return t.outline(OUT)


def shop_counter():
    t = Img(32, 16)
    box(t, 0, 4, 32, 11, "#c78d57", 1.15, 0.75)
    t.rect(0, 2, 32, 3, "#e6e0d2")
    t.hline(0, 2, 32, "#fbf8f0")
    # cash register
    box(t, 21, 0, 8, 5, "#3a3e46")
    t.rect(22, 1, 6, 2, "#9be08e")
    return t.outline(OUT)


def crate(kind):
    t = Img(16, 16)
    box(t, 1, 6, 14, 9, "#b98550", 1.15, 0.72)
    t.hline(1, 10, 14, shade("#b98550", 0.72))
    if kind == "apple":
        for (x, y) in ((3, 3), (7, 2), (11, 3), (5, 5), (9, 5)):
            t.rect(x, y, 3, 3, "#e8433f")
            t.px(x, y, "#f58a82")
    elif kind == "orange":
        for (x, y) in ((3, 3), (7, 2), (11, 3), (5, 5), (9, 5)):
            t.rect(x, y, 3, 3, "#f28c28")
            t.px(x, y, "#ffc27a")
    else:
        for (x, y) in ((3, 3), (7, 3), (11, 3), (5, 5), (9, 5)):
            t.rect(x, y, 3, 3, "#f2c230")
    return t.outline(OUT)


# ------------------------------------------------------------------- icons
def icon(name):
    t = Img(16, 16)
    if name == "apple":
        t.ellipse(8, 9, 5.5, 5, "#e8433f")
        t.ellipse(6.5, 7.5, 2, 1.5, "#f58a82")
        t.vline(8, 2, 3, "#6b4528")
        t.ellipse(10.5, 3.5, 2, 1.2, "#4aa84f")
    elif name == "bread":
        t.ellipse(8, 9, 7, 4.5, "#d89a4a")
        t.ellipse(8, 8, 6, 3.4, "#e9b866")
        for x in (5, 8, 11):
            t.line(x, 6, x + 1, 9, "#b87a30")
    elif name == "milk":
        box(t, 4, 5, 8, 10, "#f6f6f6", 1.0, 0.85)
        t.rect(4, 2, 8, 4, "#cfd6de")
        t.rect(5, 8, 6, 4, "#4a7be0")
        t.px(7, 9, "#ffffff")
    elif name == "cheese":
        t.rect(2, 6, 12, 7, "#f5c842")
        for y in range(3):
            t.hline(2, 6 - y, 12 - 4 * y, "#f8d86a")
        t.ellipse(6, 9, 1.4, 1.4, "#d9a21f")
        t.ellipse(11, 10, 1, 1, "#d9a21f")
    elif name == "egg":
        t.ellipse(8, 9, 4.2, 5.2, "#fbf3e0")
        t.ellipse(7, 7, 1.5, 2, "#ffffff")
        t.hline(5, 12, 5, "#dccaa0")
    elif name == "tomato":
        t.ellipse(8, 9, 5.5, 5, "#e0382f")
        t.ellipse(6.5, 7.5, 1.8, 1.3, "#f58a82")
        for (x, y) in ((5, 4), (8, 3), (11, 4)):
            t.px(x, y, "#3f9a4a")
        t.rect(6, 3, 5, 2, "#3f9a4a")
    elif name == "banana":
        for i in range(10):
            x = 3 + i
            y = int(10 - (i * (9 - i)) / 6)
            t.rect(x, y, 3, 3, "#f7d84a")
            t.px(x, y + 2, "#c9a227")
        t.px(13, 4, "#6b4528")
    elif name == "cake":
        box(t, 2, 8, 12, 6, "#f3d6a2", 1.1, 0.8)
        t.rect(2, 6, 12, 3, "#f58fb4")
        for x in (3, 6, 9, 12):
            t.px(x, 9, "#f58fb4")
        t.vline(8, 2, 4, "#f6f6f6")
        t.px(8, 1, "#f28c28")
    elif name == "water":
        box(t, 5, 4, 6, 11, "#cfeaf7", 1.1, 0.8)
        t.rect(6, 1, 4, 4, "#4a7be0")
        t.rect(5, 8, 6, 2, "#4a7be0")
    elif name == "orange":
        t.ellipse(8, 9, 5.5, 5.2, "#f28c28")
        t.ellipse(6.5, 7.5, 2, 1.5, "#ffc27a")
        t.ellipse(10.5, 3.5, 2, 1.2, "#4aa84f")
    elif name == "carrot":
        for i in range(10):
            t.hline(6 + i // 5, 4 + i, max(1, 4 - i // 3), "#f28c28")
        t.rect(5, 1, 1, 3, "#4aa84f")
        t.rect(7, 0, 1, 4, "#4aa84f")
        t.rect(9, 1, 1, 3, "#4aa84f")
    elif name in ("carp", "trout", "goldfish"):
        body = {"carp": "#b8864a", "trout": "#7fa6b8", "goldfish": "#f28c28"}[name]
        t.ellipse(7, 8, 5.5, 3.5, body)
        t.ellipse(7, 7, 4, 1.8, shade(body, 1.25))
        for k in range(4):
            t.vline(12 + k // 2, 5 + k, 7 - 2 * k, body) if False else None
        t.rect(12, 5, 3, 7, body)
        t.px(4, 7, "#2b2230")
        if name == "trout":
            for x in (6, 8, 10):
                t.px(x, 8, "#2b2230")
    elif name == "boot":
        box(t, 5, 2, 5, 9, "#6b4a2e")
        box(t, 3, 9, 11, 5, "#5a3d25")
        t.hline(5, 2, 5, "#a07848")
    elif name == "broom":
        t.line(3, 2, 10, 11, "#a87a46")
        t.rect(8, 10, 6, 5, "#e0b04a")
        t.hline(8, 10, 6, "#b88a2a")
        for x in (9, 11, 13):
            t.vline(x, 12, 3, "#b88a2a")
    elif name == "can":
        box(t, 3, 6, 8, 8, "#4aa89a", 1.15, 0.75)
        t.line(11, 8, 15, 4, "#4aa89a")
        t.line(11, 9, 15, 5, "#3a8a7d")
        t.line(3, 7, 1, 4, "#3a8a7d")
        t.hline(5, 4, 4, "#3a8a7d")
        t.px(15, 3, "#9fd3ee")
    elif name == "rod":
        t.line(2, 14, 13, 2, "#8a5a2e")
        t.line(13, 2, 14, 10, "#cfd3d8")
        t.rect(13, 10, 2, 2, "#e8433f")
        t.ellipse(5, 11, 2, 2, "#3a3e46")
    elif name == "bike":
        for cx in (4, 12):
            t.ellipse(cx, 11, 3.5, 3.5, "#2a2a30")
            t.ellipse(cx, 11, 2, 2, "#00000000")
            t.px(cx, 11, "#b9bcc4")
        t.line(4, 11, 8, 6, "#e8433f")
        t.line(8, 6, 12, 11, "#e8433f")
        t.line(4, 11, 8, 11, "#e8433f")
        t.hline(6, 5, 4, "#3a3e46")
        t.hline(11, 5, 3, "#3a3e46")
    elif name == "coin":
        t.ellipse(8, 8, 6, 6, "#c4901c")
        t.ellipse(8, 8, 5, 5, "#f2c230")
        t.ellipse(8, 8, 3, 3, "#ffe68a")
        t.vline(8, 6, 5, "#c4901c")
    elif name == "heart":
        t.ellipse(5, 6, 3.2, 3.2, "#e8433f")
        t.ellipse(11, 6, 3.2, 3.2, "#e8433f")
        for y in range(7):
            t.hline(2 + y // 2 + (0), 7 + y, 12 - y - (y // 2) * 2 + 0, "#e8433f")
        t.px(4, 4, "#f9a09b")
    elif name == "flowers":
        for (x, y, c) in ((4, 5, "#e8433f"), (8, 3, "#f7d84a"), (12, 5, "#f58fb4")):
            t.ellipse(x, y, 2.2, 2.2, c)
            t.px(x, y, "#fff7d6")
            t.vline(x, y + 2, 8, "#3f9a4a")
        t.rect(3, 11, 10, 4, "#f6e7b8")
    return t.outline(OUT) if name not in ("coin",) else t.outline(OUT)


def sign():
    t = Img(16, 16)
    t.shadow(8, 14, 4, 1.5)
    t.rect(7, 8, 2, 7, "#7a5a3c")
    box(t, 2, 1, 12, 8, "#2f7dd1", 1.2, 0.75)
    t.frame(2, 1, 12, 8, "#f6f6f6")
    t.hline(4, 4, 8, "#f6f6f6")
    t.hline(4, 6, 6, "#f6f6f6")
    return t.outline(OUT)
