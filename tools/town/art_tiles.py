"""Ground tiles (16 x 16). Each is a function returning an Img."""
import random

from pix import Img, shade, mix, rgba

GRASS = "#6cbf55"
GRASS_D = "#58a845"
GRASS_L = "#86d36c"


def _speckle(img, rnd, colors, n, size=1):
    for _ in range(n):
        x, y = rnd.randrange(0, 16 - size + 1), rnd.randrange(0, 16 - size + 1)
        img.rect(x, y, size, size, rnd.choice(colors))


def grass(seed, flowers=None):
    rnd = random.Random(seed)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, GRASS)
    _speckle(t, rnd, [GRASS_D], 9)
    _speckle(t, rnd, [GRASS_L], 6)
    for _ in range(3):  # little tufts: a 3-pixel V
        x, y = rnd.randrange(1, 14), rnd.randrange(2, 14)
        t.px(x, y, GRASS_D)
        t.px(x + 1, y - 1, GRASS_D)
        t.px(x + 2, y, GRASS_D)
    if flowers:
        for _ in range(3):
            x, y = rnd.randrange(1, 14), rnd.randrange(1, 14)
            t.px(x, y, flowers)
            t.px(x + 1, y, shade(flowers, 1.25))
            t.px(x, y + 1, shade(flowers, 0.85))
    return t


def dirt():
    rnd = random.Random(7)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#d9b982")
    _speckle(t, rnd, ["#c9a46c"], 14)
    _speckle(t, rnd, ["#e8cd9d"], 9)
    for _ in range(3):
        x, y = rnd.randrange(1, 14), rnd.randrange(1, 14)
        t.rect(x, y, 2, 1, "#a99b8e")
        t.px(x, y - 1, "#c4b8ab")
    return t


def sidewalk():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#d3d6db")
    for y in (0, 8):
        t.hline(0, y, 16, "#b9bdc4")
    t.vline(0, 0, 8, "#b9bdc4")
    t.vline(8, 8, 8, "#b9bdc4")
    t.hline(1, 1, 7, "#e2e5e9")
    t.hline(9, 9, 7, "#e2e5e9")
    return t


def curb(north):
    t = sidewalk()
    if north:   # curb along the top edge (road above)
        t.hline(0, 0, 16, "#8f949c")
        t.hline(0, 1, 16, "#a9aeb6")
    else:       # curb along the bottom edge (road below)
        t.hline(0, 15, 16, "#8f949c")
        t.hline(0, 14, 16, "#a9aeb6")
    return t


def road(line=False):
    rnd = random.Random(11 if not line else 12)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#6b7079")
    _speckle(t, rnd, ["#62676f"], 12)
    _speckle(t, rnd, ["#767b84"], 10)
    if line:
        t.rect(2, 7, 12, 2, "#f0e3a4")
    return t


def crosswalk():
    t = road()
    for y in (1, 5, 9, 13):
        t.rect(1, y, 14, 3, "#eef0f2")
        t.hline(1, y + 2, 14, "#cfd3d8")
    return t


def water(frame):
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#4aa3e0")
    rnd = random.Random(5)
    _speckle(t, rnd, ["#3e91cf"], 14)
    off = 0 if frame == 0 else 4
    for (x, y) in ((2, 3), (9, 6), (4, 11), (12, 13)):
        xx = (x + off) % 14
        t.hline(xx, y, 3, "#9bd6fa")
        t.hline(xx + 1, y + 1, 2, "#6fbcf0")
    return t


def sand():
    rnd = random.Random(3)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#edda9f")
    _speckle(t, rnd, ["#dcc684"], 12)
    _speckle(t, rnd, ["#f6e8b8"], 8)
    return t


def soil():
    t = Img(16, 16)
    rnd = random.Random(9)
    t.rect(0, 0, 16, 16, "#6e4a2e")
    for y in (1, 6, 11):
        t.hline(0, y, 16, "#8a6140")
        t.hline(0, y + 1, 16, "#5a3b24")
        t.hline(0, y + 2, 16, "#7a5436")
    _speckle(t, rnd, ["#4f3320", "#9b7248"], 14)
    return t


def wood_floor(tone=0):
    base = ["#c9935b", "#bd8a55"][tone]
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, base)
    for y in (0, 4, 8, 12):
        t.hline(0, y, 16, shade(base, 0.82))
        t.hline(0, y + 1, 16, shade(base, 1.08))
    seams = {0: 5, 4: 11, 8: 3, 12: 9}
    for y, x in seams.items():
        t.vline(x, y + 1, 3, shade(base, 0.82))
    return t


def tile_floor(a="#eaf0f4", b="#d4dde5"):
    t = Img(16, 16)
    for ty in range(2):
        for tx in range(2):
            t.rect(tx * 8, ty * 8, 8, 8, a if (tx + ty) % 2 == 0 else b)
    t.hline(0, 0, 16, shade(b, 0.92))
    t.vline(0, 0, 16, shade(b, 0.92))
    return t


def carpet():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#b4545f")
    for y in range(0, 16, 4):
        for x in range((y // 4) % 2 * 2, 16, 4):
            t.px(x, y, "#c96a74")
            t.px(x + 1, y + 1, "#9c444f")
    return t


def shop_floor():
    return tile_floor("#efe3c9", "#ddcba8")


def wall_face(color="#f2e4c8", base="#a8794d"):
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, color)
    for x in range(0, 16, 4):
        t.vline(x, 0, 12, shade(color, 0.96))
    t.hline(0, 11, 16, shade(color, 0.85))
    t.rect(0, 12, 16, 4, base)
    t.hline(0, 12, 16, shade(base, 1.2))
    t.hline(0, 15, 16, shade(base, 0.75))
    return t


def wall_cap():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#5b4636")
    t.hline(0, 14, 16, "#8a6a52")
    t.hline(0, 15, 16, "#3e2f24")
    return t


def void():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#1c1a24")
    return t


def doormat():
    t = wood_floor(1)
    t.rect(2, 3, 12, 10, "#7a4a3a")
    t.frame(2, 3, 12, 10, "#5c372b")
    t.hline(4, 7, 8, "#a0685a")
    t.hline(4, 9, 8, "#a0685a")
    return t


def tiles():
    out = {}
    for i in range(4):
        out["grass%d" % i] = grass(i + 1)
    out["grass_fl_w"] = grass(21, "#fafafa")
    out["grass_fl_y"] = grass(22, "#f7d84a")
    out["grass_fl_p"] = grass(23, "#f58fb4")
    out["dirt"] = dirt()
    out["sidewalk"] = sidewalk()
    out["curb_n"] = curb(True)
    out["curb_s"] = curb(False)
    out["road"] = road()
    out["road_line"] = road(True)
    out["crosswalk"] = crosswalk()
    out["water_0"] = water(0)
    out["water_1"] = water(1)
    out["sand"] = sand()
    out["soil"] = soil()
    out["wood"] = wood_floor(0)
    out["wood2"] = wood_floor(1)
    out["tile"] = tile_floor()
    out["tile_kitchen"] = tile_floor("#f4efe0", "#e1d8c0")
    out["carpet"] = carpet()
    out["shopfloor"] = shop_floor()
    out["wall"] = wall_face()
    out["wall_bath"] = wall_face("#cfe6ef", "#8fb3c2")
    out["wall_cap"] = wall_cap()
    out["void"] = void()
    out["mat"] = doormat()
    return out
