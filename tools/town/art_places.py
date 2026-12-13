"""Buildings and objects of the Avenue, the base, the zoo, the park, the church and the restaurants."""
import random

from pix import Img, shade
import art_objects as o

OUT = "#2b2230"
box = o.box


# ------------------------------------------------------------------ glyphs for sign plaques (12 x 8)
def _glyph(t, x, y, kind):
    """Draws a 12 x 8 pictogram with its top-left at (x, y)."""
    if kind == "paw":
        for (dx, dy) in ((2, 2), (4, 0), (7, 0), (9, 2)):
            t.rect(x + dx, y + dy, 2, 2, "#5a3a22")
        t.ellipse(x + 6, y + 5.5, 3, 2.2, "#5a3a22")
    elif kind == "star":
        for (dx, dy) in ((5, 0), (5, 1), (4, 2), (5, 2), (6, 2), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3),
                         (8, 3), (9, 3), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (4, 5), (5, 5), (6, 5), (3, 6), (4, 6),
                         (6, 6), (7, 6), (2, 7), (8, 7)):
            t.px(x + dx, y + dy, "#2f4a3a")
    elif kind == "tree":
        t.ellipse(x + 6, y + 3, 4, 3, "#2f7d46")
        t.rect(x + 5, y + 5, 2, 3, "#6b4528")
    elif kind == "fork":
        t.vline(x + 3, y, 8, "#555c66")
        for dx in (1, 3, 5):
            t.vline(x + dx, y, 3, "#555c66")
        t.vline(x + 9, y, 8, "#555c66")
        t.rect(x + 8, y, 3, 4, "#555c66")
    elif kind == "fish":
        t.ellipse(x + 5, y + 4, 4, 2.5, "#2a8ab0")
        t.rect(x + 8, y + 2, 3, 4, "#2a8ab0")
        t.px(x + 3, y + 3, "#ffffff")
    elif kind == "cross":
        t.rect(x + 5, y, 2, 8, "#c9a227")
        t.rect(x + 3, y + 2, 6, 2, "#c9a227")
    elif kind == "bed":
        t.rect(x + 1, y + 3, 10, 3, "#5a6a8a")
        t.rect(x + 1, y + 1, 3, 2, "#f4f4f4")
        t.vline(x + 1, y + 6, 2, "#3a3e46"); t.vline(x + 10, y + 6, 2, "#3a3e46")
    elif kind == "plate":
        t.ellipse(x + 6, y + 4, 4.5, 3.5, "#d8d8e0")
        t.ellipse(x + 6, y + 4, 2.5, 2, "#f4f4f8")
    elif kind == "wrench":
        t.rect(x + 2, y + 3, 8, 2, "#6a7280")
        t.rect(x + 1, y + 1, 3, 6, "#6a7280")
        t.rect(x + 8, y + 1, 3, 6, "#6a7280")
    elif kind == "plane":
        t.rect(x + 1, y + 3, 10, 2, "#6a7a9a")
        t.rect(x + 4, y + 1, 3, 6, "#6a7a9a")
        t.rect(x + 9, y + 2, 2, 4, "#6a7a9a")
    elif kind == "heart":
        t.ellipse(x + 3.5, y + 2.5, 2.5, 2.2, "#e8433f"); t.ellipse(x + 8.5, y + 2.5, 2.5, 2.2, "#e8433f")
        for k in range(5):
            t.hline(x + k, y + 3 + k, 12 - 2 * k, "#e8433f")


def gate_building(wt, ht, wall, roof, glyph, awning=None, door="#7a4a2a"):
    """A building from art_objects with a pictogram on its sign plaque."""
    b = o.building(wt, ht, wall, roof, door_col=door, awning=awning)
    W = wt * 16
    sx, sy = W // 2 - 14, 10
    box(b, sx, sy, 28, 12, "#fff7df", 1.0, 0.8)
    b.frame(sx, sy, 28, 12, "#7a5a3c")
    _glyph(b, sx + 8, sy + 2, glyph)
    return b


def church():
    wt, ht = 7, 7
    W, H = wt * 16, ht * 16
    t = Img(W, H)
    t.shadow(W // 2, H - 2, W // 2 - 4, 3)
    wall, roof = "#e6dfd0", "#6a5a6a"
    # nave
    box(t, 4, 56, W - 8, H - 57, wall, 1.1, 0.82)
    for y in range(60, H - 2, 5):
        t.hline(5, y, W - 10, shade(wall, 0.92))
    # roof over the nave
    for r in range(22):
        inset = (21 - r) * 2
        t.hline(inset, 34 + r, W - 2 * inset, roof if (r // 3) % 2 == 0 else shade(roof, 0.9))
        t.px(inset, 34 + r, shade(roof, 1.25))
    # tower
    tx = W // 2 - 14
    box(t, tx, 14, 28, 44, wall, 1.1, 0.8)
    for y in range(18, 56, 5):
        t.hline(tx + 1, y, 26, shade(wall, 0.92))
    for r in range(14):
        t.hline(tx - 2 + r // 2, 4 + r, 32 - r, roof)
    t.hline(tx - 2, 18, 32, shade(roof, 0.7))
    t.rect(W // 2 - 1, -0, 2, 0, roof)
    # cross on the tower
    t.rect(W // 2 - 1, 0, 2, 9, "#e8c860")
    t.rect(W // 2 - 3, 2, 6, 2, "#e8c860")
    # belfry opening
    t.rect(W // 2 - 5, 22, 10, 14, "#3a3248")
    t.ellipse(W // 2, 22, 5, 4, "#3a3248")
    t.ellipse(W // 2, 30, 3, 3, "#e8c860")
    t.rect(W // 2 - 1, 33, 2, 2, "#3a3248")
    # round window
    t.ellipse(W // 2, 46, 4, 4, "#9fd3ee")
    t.ellipse(W // 2, 46, 4, 4, "#9fd3ee")
    t.hline(W // 2 - 4, 46, 8, "#f4f4f8"); t.vline(W // 2, 42, 8, "#f4f4f8")
    # stained windows on the nave
    for x in (14, 30, W - 30, W - 46):
        t.rect(x, 66, 8, 16, "#3f6fd1")
        t.ellipse(x + 4, 66, 4, 3, "#3f6fd1")
        t.rect(x + 2, 70, 4, 4, "#e8433f")
        t.rect(x + 2, 76, 4, 3, "#f2c230")
        t.vline(x + 3, 62, 20, "#f4f4f8")
    # door: a pointed arch in the bottom-centre tile
    dx = W // 2 - 8
    t.rect(dx - 2, H - 26, 20, 26, "#c9c2b2")
    t.rect(dx, H - 22, 16, 22, "#7a4a2a")
    t.ellipse(dx + 8, H - 22, 8, 5, "#7a4a2a")
    t.vline(dx + 8, H - 24, 24, "#4a2a18")
    t.px(dx + 5, H - 8, "#e8c860"); t.px(dx + 11, H - 8, "#e8c860")
    # steps
    t.hline(dx - 3, H - 2, 22, "#b5ae9f")
    return t.outline(OUT)


def hangar():
    wt, ht = 8, 4
    W, H = wt * 16, ht * 16
    t = Img(W, H)
    t.shadow(W // 2, H - 2, W // 2 - 4, 3)
    # curved metal roof
    for y in range(8, H - 1):
        inset = max(0, int((H - 1 - y) * 0.0))
        t.hline(3, y, W - 6, "#aab2bc" if (y // 3) % 2 == 0 else "#9aa2ac")
    for r in range(18):
        t.hline(3 + r, 8 + r - 18 if False else 0 + r, 0, "#000000")
    for r in range(14):
        inset = (13 - r) * 2
        t.hline(3 + inset, 8 + r - 8, W - 6 - 2 * inset, "#aab2bc" if r % 2 else "#b9c1ca")
    # big door
    t.rect(W // 2 - 28, H - 36, 56, 35, "#4a5260")
    for x in range(W // 2 - 28, W // 2 + 28, 7):
        t.vline(x, H - 36, 35, "#5a6270")
    t.hline(W // 2 - 28, H - 36, 56, "#2f3640")
    t.rect(W // 2 - 20, 4, 40, 8, "#4a5a3a")
    t.rect(W // 2 - 3, 6, 6, 4, "#f2c230")
    return t.outline(OUT)


# ------------------------------------------------------------------ base: vehicles and fittings
OLIVE, OLIVE_D, OLIVE_L = "#5a6a3a", "#3f4a2a", "#7a8a4a"


def _wheel(t, cx, cy, r=3):
    t.ellipse(cx, cy, r, r, "#2a2a30")
    t.ellipse(cx, cy, max(1, r - 2), max(1, r - 2), "#8a929c")


def tank():
    t = Img(48, 32)
    t.shadow(24, 28, 22, 3)
    # tracks
    box(t, 2, 20, 44, 9, "#3a3e46", 1.2, 0.7)
    for x in range(5, 44, 5):
        t.ellipse(x, 24.5, 2, 2, "#6a7280")
    # hull
    box(t, 4, 12, 40, 10, OLIVE, 1.2, 0.72)
    # turret
    box(t, 14, 4, 20, 10, OLIVE_L, 1.15, 0.72)
    t.ellipse(24, 9, 3, 3, OLIVE_D)
    # gun barrel
    t.rect(32, 7, 15, 3, "#3f4a2a")
    t.hline(32, 7, 15, "#7a8a4a")
    t.rect(45, 6, 3, 5, "#2f3a20")
    t.rect(18, 1, 2, 4, "#2f3a20")
    return t.outline(OUT)


def armored():
    t = Img(48, 32)
    t.shadow(24, 28, 21, 3)
    box(t, 2, 8, 44, 16, OLIVE, 1.18, 0.72)
    t.rect(30, 10, 12, 6, "#9ac8de")
    t.vline(36, 10, 6, OLIVE_D)
    t.rect(6, 12, 20, 3, OLIVE_D)
    t.rect(20, 3, 12, 6, OLIVE_L)
    t.rect(30, 4, 10, 2, "#3f4a2a")
    for x in (10, 22, 36):
        _wheel(t, x, 25, 4)
    t.rect(2, 20, 44, 2, OLIVE_D)
    return t.outline(OUT)


def jeep():
    t = Img(32, 16)
    t.shadow(16, 14, 14, 2)
    box(t, 2, 7, 28, 6, OLIVE_L, 1.2, 0.72)
    t.rect(8, 3, 14, 4, "#9ac8de")
    t.hline(8, 2, 14, OLIVE_D)
    t.vline(8, 2, 5, OLIVE_D); t.vline(21, 2, 5, OLIVE_D)
    for x in (6, 22):
        _wheel(t, x + 2, 13, 3)
    t.rect(28, 9, 2, 2, "#ffe58a")
    t.rect(2, 3, 4, 4, "#3f4a2a")
    return t.outline(OUT)


def mtruck():
    t = Img(48, 32)
    t.shadow(24, 29, 22, 3)
    box(t, 2, 6, 30, 18, "#6a7a4a", 1.18, 0.72)
    for x in range(4, 30, 4):
        t.vline(x, 8, 14, "#5a6a3a")
    box(t, 32, 12, 14, 12, OLIVE_L, 1.15, 0.72)
    t.rect(35, 14, 8, 5, "#9ac8de")
    for x in (8, 18, 38):
        _wheel(t, x, 26, 4)
    return t.outline(OUT)


def helicopter():
    t = Img(64, 48)
    t.shadow(32, 44, 24, 3)
    t.hline(2, 6, 60, "#2f3640")
    t.rect(30, 6, 4, 6, "#2f3640")
    t.ellipse(30, 22, 17, 9, OLIVE)
    t.ellipse(30, 24, 14, 5, OLIVE_L)
    t.ellipse(40, 20, 7, 5, "#9ac8de")
    t.rect(44, 18, 4, 2, "#cdeaf8")
    # tail
    t.rect(46, 19, 15, 4, OLIVE)
    t.rect(58, 10, 3, 12, OLIVE_D)
    t.rect(55, 13, 8, 2, "#2f3640")
    # skids
    t.hline(14, 36, 34, "#2f3640")
    t.vline(22, 30, 7, "#2f3640"); t.vline(38, 30, 7, "#2f3640")
    t.rect(26, 22, 8, 3, OLIVE_D)
    return t.outline(OUT)


def fighter():
    t = Img(48, 32)
    t.shadow(24, 28, 20, 3)
    t.rect(6, 12, 38, 8, "#8a929c")
    t.hline(6, 12, 38, "#b9c1ca")
    for k in range(8):
        t.hline(44 + k // 2 - 1 if False else 42 + k // 3, 14 + k // 2, 4 - k // 3 if False else 3, "#8a929c")
    t.rect(40, 14, 6, 4, "#8a929c")
    t.ellipse(32, 11, 6, 3, "#3f6fd1")
    t.px(30, 10, "#cdeaf8")
    # wings
    for k in range(10):
        t.hline(14 + k // 2 - 1 if False else 12 + k, 20 + k // 2, 18 - k, "#6a7280")
    t.rect(10, 5, 4, 8, "#6a7280")
    t.rect(6, 20, 8, 2, "#6a7280")
    t.rect(8, 14, 3, 3, "#f2c230")
    t.px(22, 14, "#e8433f"); t.px(23, 14, "#e8433f")
    return t.outline(OUT)


def cargo_plane():
    t = Img(96, 48)
    t.shadow(48, 44, 40, 3)
    t.ellipse(48, 22, 42, 9, "#8a929c")
    t.ellipse(48, 19, 38, 5, "#b9c1ca")
    t.rect(8, 14, 6, 10, "#8a929c")
    t.rect(4, 6, 10, 10, "#6a7280")
    t.rect(60, 18, 24, 8, "#8a929c")
    t.ellipse(80, 21, 8, 4, "#9ac8de")
    # wings and engines
    t.rect(34, 24, 30, 6, "#6a7280")
    t.rect(30, 14, 26, 4, "#6a7280")
    for x in (36, 48):
        t.rect(x, 27, 7, 6, "#4a5260")
    t.rect(40, 30, 14, 2, "#2f3640") if False else None
    for x in range(20, 56, 8):
        t.vline(x, 16, 4, "#8f98a4")
    for x in (40, 52):
        t.px(x, 30, "#2f3640")
    t.rect(46, 36, 4, 8, "#2f3640"); t.rect(34, 36, 4, 8, "#2f3640") if False else None
    _wheel(t, 44, 42, 3); _wheel(t, 56, 42, 3); _wheel(t, 70, 42, 2)
    return t.outline(OUT)


def radar():
    t = Img(32, 32)
    t.shadow(16, 28, 12, 3)
    t.rect(13, 15, 6, 13, "#6a7280")
    box(t, 8, 26, 16, 4, "#8a929c")
    t.ellipse(16, 9, 12, 8, "#d8dde4")
    t.ellipse(16, 11, 10, 5, "#aab2bc")
    t.rect(15, 2, 2, 8, "#6a7280")
    t.px(16, 1, "#e8433f")
    return t.outline(OUT)


def watchtower():
    t = Img(32, 64)
    t.shadow(16, 60, 12, 3)
    for x in (6, 24):
        t.rect(x, 24, 3, 38, "#7a5a3c")
    for y in range(28, 60, 8):
        t.line(7, y, 25, y + 8, "#6a4a2c")
        t.line(25, y, 7, y + 8, "#6a4a2c")
    box(t, 2, 14, 28, 10, "#8a6a4a", 1.15, 0.75)
    t.rect(4, 16, 24, 4, "#9fd3ee")
    t.vline(16, 16, 4, "#6a4a2c")
    for k in range(8):
        t.hline(1 + k, 6 + (8 - k) // 2 * 0 + (7 - k), 30 - 2 * k, "#5a6a3a") if False else None
    for r in range(9):
        t.hline(r, 5 + r, 32 - 2 * r, "#5a6a3a")
    t.vline(15, 0, 6, "#7a5a3c")
    t.rect(16, 0, 7, 4, "#c0392b")
    return t.outline(OUT)


def flagpole():
    t = Img(16, 80)
    t.shadow(8, 76, 5, 2)
    t.rect(7, 4, 2, 72, "#d8dde4")
    t.vline(7, 4, 72, "#f4f6f8")
    t.ellipse(8, 3, 2, 2, "#e8c860")
    box(t, 9, 6, 22, 14, "#e8433f", 1.0, 0.8) if False else None
    t.rect(9, 6, 7, 12, "#e8433f")
    for y in range(6, 18, 4):
        t.hline(9, y, 7, "#f4f4f8")
    t.rect(9, 6, 3, 5, "#3f6fd1")
    box(t, 4, 72, 8, 4, "#8a929c")
    return t.outline(OUT)


def tent(col="#7a8a4a"):
    t = Img(48, 32)
    t.shadow(24, 28, 20, 3)
    for r in range(24):
        half = 4 + r * 18 // 24
        t.hline(24 - half, 4 + r, half * 2, col if (r // 3) % 2 == 0 else shade(col, 0.92))
    t.hline(4, 28, 40, shade(col, 0.6))
    t.rect(21, 14, 6, 14, "#2f3a20")
    t.line(24, 14, 24, 28, "#4a5a2a")
    t.vline(24, 2, 3, "#6a4a2c")
    return t.outline(OUT)


def camp_tent(col="#e8843a"):
    t = Img(32, 32)
    t.shadow(16, 28, 13, 3)
    for r in range(22):
        half = 2 + r * 12 // 22
        t.hline(16 - half, 6 + r, half * 2, col if (r // 4) % 2 == 0 else shade(col, 0.9))
    t.rect(13, 16, 6, 12, "#3a2a22")
    t.line(16, 16, 16, 28, "#5a4a3a")
    t.vline(16, 3, 4, "#6a4a2c")
    return t.outline(OUT)


def sandbags():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    for (x, y) in ((1, 8), (11, 8), (21, 8), (6, 3), (16, 3)):
        t.ellipse(x + 5, y + 3.5, 5.5, 3.6, "#c9b27a")
        t.hline(x + 2, y + 3, 6, "#a8935c")
        t.px(x + 3, y + 1, "#e2cf98")
    return t.outline(OUT)


def target():
    t = Img(16, 32)
    t.shadow(8, 28, 6, 2)
    t.rect(7, 16, 2, 14, "#7a5a3c")
    t.ellipse(8, 10, 7, 8, "#f4f4f8")
    t.ellipse(8, 10, 5, 6, "#e8433f")
    t.ellipse(8, 10, 3, 4, "#f4f4f8")
    t.ellipse(8, 10, 1.5, 2, "#e8433f")
    t.px(5, 7, "#2b2230"); t.px(11, 13, "#2b2230")
    return t.outline(OUT)


def obstacle_wall():
    t = Img(48, 32)
    t.shadow(24, 29, 21, 3)
    box(t, 3, 6, 42, 22, "#8a6a4a", 1.15, 0.75)
    for y in (12, 18, 24):
        t.hline(3, y, 42, "#6a4a2c")
    for (x, y) in ((8, 8), (18, 14), (28, 10), (38, 20), (12, 22), (30, 24)):
        t.rect(x, y, 3, 2, "#e8433f" if x % 2 else "#f2c230")
    t.rect(1, 4, 3, 25, "#5a3a22"); t.rect(44, 4, 3, 25, "#5a3a22")
    t.line(22, 6, 22, 0, "#d8c8a0") if False else None
    return t.outline(OUT)


def pullup_bars():
    t = Img(32, 32)
    t.shadow(16, 29, 13, 3)
    for x in (3, 27):
        t.rect(x, 6, 2, 22, "#8a929c")
        t.vline(x, 6, 22, "#b9c1ca")
    t.rect(3, 6, 26, 2, "#6a7280")
    t.rect(3, 6, 26, 1, "#b9c1ca")
    t.rect(10, 8, 2, 4, "#3a3e46"); t.rect(20, 8, 2, 4, "#3a3e46")
    t.hline(2, 27, 28, "#7a5a3c")
    return t.outline(OUT)


def bunk(col="#5a7a3a"):
    t = Img(32, 32)
    t.shadow(16, 29, 14, 3)
    for x in (2, 28):
        t.rect(x, 3, 2, 26, "#6a7280")
    for y, c in ((5, "#e8e8ee"), (18, "#e8e8ee")):
        box(t, 2, y, 28, 9, col, 1.12, 0.75)
        t.rect(3, y + 1, 8, 5, c)
    t.rect(14, 9, 14, 1, shade(col, 0.7)); t.rect(14, 22, 14, 1, shade(col, 0.7))
    return t.outline(OUT)


def footlocker():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    box(t, 2, 6, 12, 8, "#5a6a3a", 1.15, 0.7)
    t.hline(2, 9, 12, "#3f4a2a")
    t.rect(7, 8, 2, 3, "#e8c860")
    return t.outline(OUT)


def ammo_crate():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    box(t, 2, 5, 12, 9, "#7a6a3a", 1.15, 0.7)
    t.hline(2, 9, 12, "#5a4a2a")
    t.rect(5, 7, 6, 2, "#f2c230")
    return t.outline(OUT)


def fuel_drum():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    box(t, 4, 3, 8, 11, "#c0392b", 1.2, 0.7)
    t.hline(4, 6, 8, "#8a2a20"); t.hline(4, 10, 8, "#8a2a20")
    t.rect(7, 4, 2, 1, "#2b2230")
    return t.outline(OUT)


def barrier():
    t = Img(48, 16)
    t.shadow(24, 14, 22, 2)
    t.rect(2, 6, 4, 9, "#6a7280"); t.rect(42, 6, 4, 9, "#6a7280")
    for x in range(6, 42, 6):
        t.rect(x, 7, 3, 3, "#e8433f"); t.rect(x + 3, 7, 3, 3, "#f4f4f8")
    t.hline(6, 6, 36, "#8a929c")
    return t.outline(OUT)


def guard_booth():
    t = Img(32, 32)
    t.shadow(16, 29, 14, 3)
    box(t, 3, 10, 26, 19, "#8a8e68", 1.12, 0.75)
    t.rect(6, 14, 20, 8, "#9ac8de")
    t.vline(16, 14, 8, "#8a8e68")
    t.rect(2, 6, 28, 5, "#4a5a3a")
    t.hline(2, 6, 28, "#7a8a4a")
    t.rect(12, 22, 8, 7, "#5a4a2a")
    return t.outline(OUT)


def parade_mark():
    t = Img(16, 16)
    t.rect(1, 1, 14, 14, "#e8e8ee")
    t.frame(1, 1, 14, 14, "#3f4a2a")
    t.rect(6, 4, 4, 8, "#3f4a2a"); t.rect(4, 6, 8, 3, "#3f4a2a")
    return t


def radio_table():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 1, 7, 30, 7, "#7a6a4a", 1.15, 0.7)
    box(t, 4, 2, 11, 6, "#3f4a2a", 1.2, 0.8)
    t.rect(6, 4, 3, 2, "#9ad8a0"); t.px(12, 5, "#f2c230")
    t.vline(14, 0, 3, "#8a929c")
    box(t, 19, 4, 9, 4, "#555c66")
    return t.outline(OUT)


def supply_stack():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 1, 7, 14, 8, "#7a6a3a", 1.15, 0.7)
    box(t, 16, 7, 14, 8, "#5a6a3a", 1.15, 0.7)
    box(t, 7, 1, 14, 7, "#6a5a30", 1.15, 0.7)
    return t.outline(OUT)


# ------------------------------------------------------------------ small item pictures for the armory
def _rack(t):
    t.rect(1, 12, 14, 2, "#6a4a2c")
    t.hline(1, 12, 14, "#8a6a4a")
    t.vline(2, 13, 2, "#3a2a1c"); t.vline(13, 13, 2, "#3a2a1c")


GUN, GUN_D, WOOD = "#3a3e46", "#555c66", "#8a5a2e"


def w_rifle():
    t = Img(16, 16); _rack(t)
    t.rect(1, 7, 5, 3, WOOD); t.rect(5, 6, 6, 3, GUN); t.rect(10, 7, 5, 1, GUN_D); t.rect(6, 9, 2, 3, GUN)
    t.px(8, 5, GUN_D)
    return t.outline(OUT)


def w_pistol():
    t = Img(16, 16); _rack(t)
    t.rect(4, 5, 9, 3, GUN); t.rect(4, 8, 3, 4, "#5a4a3a"); t.rect(7, 8, 2, 1, GUN_D)
    t.hline(4, 5, 9, GUN_D)
    return t.outline(OUT)


def w_machine_gun():
    t = Img(16, 16); _rack(t)
    t.rect(1, 6, 4, 3, WOOD); t.rect(5, 5, 6, 4, GUN); t.rect(11, 6, 4, 2, GUN_D)
    t.line(12, 8, 10, 11, GUN_D); t.line(13, 8, 15, 11, GUN_D)
    t.rect(6, 9, 3, 2, "#c9a227")
    return t.outline(OUT)


def w_sniper():
    t = Img(16, 16); _rack(t)
    t.rect(1, 7, 5, 3, "#4a5a3a"); t.rect(5, 7, 6, 2, GUN); t.rect(10, 8, 5, 1, GUN_D)
    t.rect(6, 4, 5, 2, GUN_D); t.px(6, 4, "#9ac8de"); t.px(10, 4, "#9ac8de")
    return t.outline(OUT)


def w_shotgun():
    t = Img(16, 16); _rack(t)
    t.rect(1, 7, 4, 3, WOOD); t.rect(4, 7, 11, 2, GUN); t.rect(6, 9, 5, 1, WOOD)
    return t.outline(OUT)


def w_grenade():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 8, 4, 4.5, "#4a5a3a")
    for (x, y) in ((6, 6), (9, 8), (7, 10)):
        t.px(x, y, "#3f4a2a")
    t.rect(7, 2, 3, 2, "#8a929c"); t.px(11, 3, "#d8dde4")
    return t.outline(OUT)


def w_grenade_launcher():
    t = Img(16, 16); _rack(t)
    t.rect(2, 5, 12, 4, "#4a5a3a"); t.rect(1, 6, 2, 2, GUN); t.rect(13, 4, 2, 6, GUN_D)
    t.rect(6, 9, 2, 3, GUN)
    t.ellipse(14, 7, 1.5, 3, GUN_D)
    return t.outline(OUT)


def w_mortar():
    t = Img(16, 16); _rack(t)
    t.line(4, 11, 10, 2, GUN_D); t.line(5, 11, 11, 2, GUN)
    t.rect(2, 10, 8, 2, "#6a7280"); t.line(10, 6, 13, 11, "#6a7280")
    return t.outline(OUT)


def w_cannon():
    t = Img(16, 16); _rack(t)
    t.rect(2, 5, 12, 4, GUN); t.rect(12, 4, 3, 6, GUN_D)
    t.ellipse(6, 10, 3, 3, WOOD); t.ellipse(6, 10, 1, 1, "#3a2a1c")
    return t.outline(OUT)


def w_missile():
    t = Img(16, 16); _rack(t)
    t.rect(2, 6, 10, 4, "#d8dde4"); t.rect(12, 7, 2, 2, "#e8433f"); t.px(14, 8, "#e8433f")
    t.rect(1, 4, 3, 2, "#6a7280"); t.rect(1, 10, 3, 2, "#6a7280")
    t.rect(6, 6, 2, 4, "#e8433f")
    return t.outline(OUT)


def w_bullet():
    t = Img(16, 16); _rack(t)
    for x in (3, 7, 11):
        t.rect(x, 6, 3, 5, "#c9a227"); t.rect(x, 3, 3, 3, "#b5651d"); t.px(x + 1, 2, "#b5651d")
    return t.outline(OUT)


def w_ammo():
    t = Img(16, 16); _rack(t)
    box(t, 2, 6, 12, 6, "#6a5a30", 1.15, 0.7)
    for x in (4, 7, 10):
        t.rect(x, 3, 2, 4, "#c9a227")
    return t.outline(OUT)


def w_magazine():
    t = Img(16, 16); _rack(t)
    t.rect(6, 3, 5, 9, GUN); t.rect(7, 3, 4, 1, GUN_D); t.vline(6, 5, 6, GUN_D)
    for y in (5, 7, 9):
        t.hline(7, y, 3, "#c9a227")
    return t.outline(OUT)


def w_knife():
    t = Img(16, 16); _rack(t)
    t.rect(2, 7, 5, 3, "#3a3e46"); t.rect(7, 6, 7, 3, "#d8dde4"); t.px(14, 7, "#d8dde4"); t.hline(7, 6, 7, "#f4f6f8")
    t.rect(6, 5, 1, 5, "#6a7280")
    return t.outline(OUT)


def w_bayonet():
    t = Img(16, 16); _rack(t)
    t.rect(1, 7, 4, 3, "#3a3e46"); t.rect(5, 7, 9, 2, "#d8dde4"); t.px(14, 8, "#d8dde4"); t.hline(5, 7, 9, "#f4f6f8")
    t.rect(4, 6, 1, 5, "#6a7280")
    return t.outline(OUT)


def w_helmet():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 8, 6, 5, OLIVE); t.rect(2, 8, 12, 2, OLIVE_D)
    t.hline(4, 5, 5, OLIVE_L); t.px(7, 6, OLIVE_D); t.px(10, 7, OLIVE_D)
    return t.outline(OUT)


def w_body_armor():
    t = Img(16, 16); _rack(t)
    t.rect(4, 3, 8, 9, "#4a5a3a"); t.rect(3, 3, 3, 3, "#4a5a3a"); t.rect(10, 3, 3, 3, "#4a5a3a")
    t.rect(6, 3, 4, 2, "#2a2a30"); t.rect(5, 7, 6, 3, "#3f4a2a"); t.vline(8, 5, 6, "#3f4a2a")
    return t.outline(OUT)


def w_uniform():
    t = Img(16, 16); _rack(t)
    t.rect(4, 3, 8, 9, "#6a7a4a"); t.rect(1, 3, 4, 4, "#6a7a4a"); t.rect(11, 3, 4, 4, "#6a7a4a")
    for (x, y) in ((5, 5), (9, 7), (6, 9), (10, 4)):
        t.rect(x, y, 2, 2, "#4a5a3a")
    t.rect(6, 3, 4, 1, "#3f4a2a")
    return t.outline(OUT)


def w_boots():
    t = Img(16, 16); _rack(t)
    t.rect(3, 3, 5, 8, "#3a2a22"); t.rect(3, 9, 10, 3, "#3a2a22"); t.hline(3, 12, 10, "#1a1a1e")
    t.hline(4, 5, 3, "#8a929c"); t.hline(4, 7, 3, "#8a929c")
    return t.outline(OUT)


def w_canteen():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 8, 5, 5, OLIVE); t.rect(6, 1, 4, 3, "#2a2a30"); t.ellipse(8, 8, 3, 3, OLIVE_L)
    return t.outline(OUT)


def w_compass():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 8, 5.5, 5.5, "#8a6a2a"); t.ellipse(8, 8, 4, 4, "#f4f1e6")
    t.line(8, 8, 10, 5, "#e8433f"); t.line(8, 8, 6, 11, "#3a3e46")
    return t.outline(OUT)


def w_radio():
    t = Img(16, 16); _rack(t)
    box(t, 3, 5, 10, 7, "#3f4a2a", 1.2, 0.8)
    t.rect(5, 7, 4, 2, "#9ad8a0"); t.px(11, 7, "#f2c230"); t.px(11, 9, "#e8433f")
    t.vline(12, 1, 4, "#8a929c")
    return t.outline(OUT)


def w_night_vision():
    t = Img(16, 16); _rack(t)
    t.rect(2, 5, 12, 5, "#2f3640")
    for x in (3, 10):
        t.rect(x, 4, 4, 6, "#3f4a2a"); t.rect(x + 1, 6, 2, 2, "#7ad87a")
    t.hline(2, 3, 12, "#555c66")
    return t.outline(OUT)


def w_gas_mask():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 7, 5, 6, "#3f4a2a"); t.rect(3, 5, 4, 3, "#9ac8de"); t.rect(9, 5, 4, 3, "#9ac8de")
    t.rect(6, 10, 4, 3, "#2a2a30"); t.hline(6, 11, 4, "#555c66")
    return t.outline(OUT)


def w_parachute():
    t = Img(16, 16); _rack(t)
    t.ellipse(8, 5, 7, 4, "#e8843a")
    for x in (3, 7, 11):
        t.rect(x, 2, 2, 5, "#f4f4f8")
    for x in (3, 8, 12):
        t.line(x, 8, 8, 12, "#d8dde4")
    t.rect(7, 11, 2, 2, "#3a3e46")
    return t.outline(OUT)


def w_binoculars():
    t = Img(16, 16); _rack(t)
    for x in (2, 9):
        t.rect(x, 4, 5, 8, "#3a3e46"); t.rect(x, 3, 5, 2, "#6a7280"); t.rect(x + 1, 11, 3, 1, "#9ac8de")
    t.rect(7, 6, 3, 3, "#555c66")
    return t.outline(OUT)


WEAPONS = {
    "rifle": w_rifle, "pistol": w_pistol, "machine_gun": w_machine_gun, "sniper_rifle": w_sniper, "shotgun": w_shotgun,
    "grenade": w_grenade, "grenade_launcher": w_grenade_launcher, "mortar": w_mortar, "cannon": w_cannon,
    "missile": w_missile, "bullet": w_bullet, "ammo": w_ammo, "magazine_clip": w_magazine, "combat_knife": w_knife,
    "bayonet": w_bayonet, "helmet_army": w_helmet, "body_armor": w_body_armor, "uniform": w_uniform,
    "combat_boots": w_boots, "canteen": w_canteen, "compass": w_compass, "radio_set": w_radio,
    "night_vision": w_night_vision, "gas_mask": w_gas_mask, "parachute": w_parachute, "binoculars": w_binoculars,
}


# ------------------------------------------------------------------ nature and the zoo
def acacia():
    t = Img(32, 32)
    t.shadow(16, 29, 11, 3)
    t.rect(15, 14, 3, 15, "#6b4528"); t.line(16, 16, 8, 10, "#6b4528"); t.line(17, 16, 25, 10, "#6b4528")
    t.ellipse(16, 8, 15, 4.5, "#6aa83a"); t.ellipse(15, 7, 11, 3, "#8cc850")
    t.ellipse(8, 10, 6, 2.5, "#5a9830"); t.ellipse(25, 10, 6, 2.5, "#5a9830")
    return t.outline(OUT)


def palm():
    t = Img(32, 32)
    t.shadow(16, 29, 9, 3)
    for k in range(14):
        t.px(15 + (k // 5), 28 - k * 1.5, "#8a6a42"); t.px(16 + (k // 5), 28 - k * 1.5, "#6b4528")
    t.rect(15, 14, 3, 15, "#8a6a42"); t.vline(17, 14, 15, "#6b4528")
    for (x0, y0, x1, y1) in ((16, 10, 3, 6), (16, 10, 6, 14), (16, 10, 29, 6), (16, 10, 26, 14), (16, 10, 9, 2),
                              (16, 10, 23, 2), (16, 10, 16, 1)):
        t.line(x0, y0, x1, y1, "#3f9a4a"); t.line(x0, y0 + 1, x1, y1 + 1, "#2f7d3b")
    t.ellipse(16, 11, 2, 2, "#6b4528")
    return t.outline(OUT)


def fern():
    t = Img(16, 16)
    t.shadow(8, 13, 6, 2)
    for (x1, y1) in ((2, 5), (4, 2), (8, 1), (12, 2), (14, 5)):
        t.line(8, 13, x1, y1, "#3f9a4a"); t.line(9, 13, x1 + 1, y1, "#2f7d3b")
    return t.outline(OUT)


def ice_rock():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 2)
    t.ellipse(8, 9, 6, 5, "#cfe6f4")
    t.ellipse(7, 8, 4, 3, "#eaf6fc")
    t.line(11, 7, 13, 11, "#9ac4e0")
    return t.outline(OUT)


def igloo():
    t = Img(32, 32)
    t.shadow(16, 29, 13, 3)
    t.ellipse(16, 22, 14, 12, "#eaf6fc")
    t.rect(2, 22, 28, 8, "#eaf6fc")
    for y in (14, 19, 24):
        t.hline(4 + (24 - y) // 3, y, 24 - (24 - y) // 3 * 2, "#cfe6f4")
    t.rect(12, 22, 8, 8, "#3a4a6a"); t.ellipse(16, 22, 4, 3, "#3a4a6a")
    return t.outline(OUT)


def feeder():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.rect(7, 8, 2, 6, "#7a5a3c")
    box(t, 3, 2, 10, 7, "#d9a84a", 1.18, 0.72)
    t.rect(5, 4, 6, 3, "#8a5a2e")
    t.rect(6, 9, 4, 2, "#5a3a22")
    return t.outline(OUT)


def zoo_train():
    t = Img(48, 16)
    t.shadow(24, 14, 22, 2)
    box(t, 2, 5, 16, 8, "#2f9e6b", 1.2, 0.72); t.rect(4, 2, 7, 5, "#2f9e6b"); t.rect(5, 3, 5, 2, "#9fd3ee")
    t.rect(13, 1, 3, 5, "#3a3e46")
    for x0 in (20, 34):
        box(t, x0, 6, 12, 7, "#f2a830", 1.18, 0.72)
        t.rect(x0 + 2, 4, 8, 3, "#f4f4f8")
    for x in (6, 14, 24, 30, 38, 44):
        t.ellipse(x, 13, 2, 2, "#2a2a30")
    t.hline(18, 11, 2, "#3a3e46"); t.hline(32, 11, 2, "#3a3e46")
    return t.outline(OUT)


def ticket_booth():
    t = Img(32, 32)
    t.shadow(16, 29, 14, 3)
    box(t, 3, 10, 26, 19, "#f2c230", 1.15, 0.75)
    t.rect(6, 14, 20, 8, "#9fd3ee"); t.vline(16, 14, 8, "#f2c230")
    for x in range(2, 30, 4):
        t.rect(x, 5, 2, 6, "#e8433f"); t.rect(x + 2, 5, 2, 6, "#f4f4f8")
    t.hline(2, 4, 28, "#c9a227")
    t.rect(6, 22, 20, 2, "#8a5a2e")
    return t.outline(OUT)


def kiosk_stall(c1="#e8433f"):
    t = Img(32, 32)
    t.shadow(16, 29, 13, 3)
    box(t, 4, 14, 24, 15, "#d8b078", 1.15, 0.75)
    for x in range(3, 29, 4):
        t.rect(x, 6, 2, 8, c1); t.rect(x + 2, 6, 2, 8, "#f4f4f8")
    t.hline(3, 14, 26, shade(c1, 0.7))
    t.rect(7, 18, 18, 3, "#f4f4f8")
    return t.outline(OUT)


def campfire():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 2)
    for (x0, y0, x1, y1) in ((3, 13, 12, 10), (12, 13, 3, 10)):
        t.line(x0, y0, x1, y1, "#6b4528"); t.line(x0, y0 - 1, x1, y1 - 1, "#8a5c36")
    t.ellipse(8, 8, 3.5, 4.5, "#e8843a"); t.ellipse(8, 9, 2, 3, "#f2c230"); t.px(8, 3, "#e8843a")
    for (x, y) in ((4, 12), (11, 12), (7, 13)):
        t.px(x, y, "#8a929c")
    return t.outline(OUT)


def canoe():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    for r in range(8):
        t.hline(2 + r // 2 + (0 if r < 4 else 0), 6 + r - 0, 28 - r // 2 * 2 - (2 if r > 4 else 0), "#c0392b")
    t.rect(2, 7, 28, 3, "#d8483f"); t.hline(3, 7, 26, "#f08a7a")
    t.hline(4, 10, 24, "#8a2a20")
    t.rect(11, 5, 10, 3, "#8a5a2e")
    t.line(8, 3, 22, 12, "#d9b88a"); t.rect(21, 11, 4, 2, "#d9b88a")
    return t.outline(OUT)


def dock():
    t = Img(16, 16)
    for y in (2, 6, 10):
        t.rect(0, y, 16, 3, "#a67c4e"); t.hline(0, y, 16, "#c9a070"); t.hline(0, y + 2, 16, "#7a5a3c")
    t.vline(1, 2, 12, "#5a3a22"); t.vline(14, 2, 12, "#5a3a22")
    return t.outline(OUT)


def dive_board():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    t.rect(2, 10, 4, 4, "#8a929c")
    t.rect(4, 8, 11, 3, "#3f6fd1"); t.hline(4, 8, 11, "#7aa8d8")
    t.rect(5, 3, 2, 5, "#e8433f"); t.rect(5, 3, 5, 2, "#e8433f")
    return t.outline(OUT)


def picnic_table():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 2, 4, 28, 5, "#c78d57", 1.15, 0.75)
    t.rect(1, 10, 30, 2, "#a8743f")
    for x in (5, 25):
        t.line(x, 9, x - 2, 14, "#7a5230"); t.line(x + 1, 9, x + 3, 14, "#7a5230")
    t.rect(10, 1, 6, 3, "#e8433f"); t.rect(20, 2, 4, 2, "#f4f4f8")
    return t.outline(OUT)


def fallen_log():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 2, 6, 28, 8, "#8a5c36", 1.18, 0.7)
    for x in (8, 15, 22):
        t.hline(x, 9, 4, "#6b4528")
    t.ellipse(3, 10, 2.5, 4, "#d9b88a"); t.px(3, 10, "#a8743f")
    t.rect(27, 4, 3, 2, "#3f9a4a")
    return t.outline(OUT)


def cave():
    t = Img(32, 32)
    t.shadow(16, 29, 14, 3)
    t.ellipse(16, 20, 15, 12, "#8a8e98")
    t.ellipse(14, 17, 9, 6, "#a4a8b2")
    t.rect(2, 20, 28, 10, "#8a8e98")
    t.rect(10, 18, 12, 12, "#2a2630"); t.ellipse(16, 18, 6, 4, "#2a2630")
    for (x, y) in ((6, 10), (25, 12), (4, 22)):
        t.rect(x, y, 3, 2, "#6a6e78")
    return t.outline(OUT)


def log_cabin():
    wt, ht = 5, 4
    W, H = 80, 64
    t = Img(W, H)
    t.shadow(W // 2, H - 2, W // 2 - 4, 3)
    for r in range(26):
        inset = (25 - r) * 3 // 4
        t.hline(inset, 6 + r, W - 2 * inset, "#7a3a2a" if (r // 3) % 2 == 0 else "#6a2f22")
    for y in range(32, H - 1, 6):
        box(t, 4, y, W - 8, 6, "#a8743f", 1.15, 0.75)
        t.px(4, y + 3, "#6b4528"); t.px(W - 5, y + 3, "#6b4528")
    o.door(t, W // 2 - 8, H - 16, "#5a3a22")
    for x in (10, W - 26):
        o.window(t, x, 38)
    t.rect(W - 22, 0, 8, 12, "#8a8e98")
    return t.outline(OUT)


def ranger_sign():
    t = Img(16, 16)
    t.shadow(8, 14, 4, 1.5)
    t.rect(7, 8, 2, 7, "#7a5a3c")
    box(t, 2, 1, 12, 8, "#7a5a3c", 1.2, 0.7)
    t.frame(2, 1, 12, 8, "#e8c860")
    _glyph(t, 2, 1, "paw") if False else None
    t.ellipse(8, 5, 3, 2.5, "#3f9a4a")
    return t.outline(OUT)


def info_board():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    t.rect(3, 8, 2, 7, "#7a5a3c"); t.rect(11, 8, 2, 7, "#7a5a3c")
    box(t, 1, 1, 14, 9, "#f4ecd0", 1.0, 0.8); t.frame(1, 1, 14, 9, "#7a5a3c")
    t.hline(3, 3, 10, "#555c66"); t.hline(3, 5, 8, "#555c66"); t.hline(3, 7, 9, "#555c66")
    return t.outline(OUT)


def binocular_stand():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.rect(7, 8, 2, 7, "#555c66")
    t.line(4, 15, 7, 11, "#555c66"); t.line(12, 15, 9, 11, "#555c66")
    for x in (4, 9):
        t.rect(x, 2, 4, 7, "#3a3e46"); t.rect(x, 1, 4, 2, "#6a7280")
    return t.outline(OUT)


def aquarium_plant():
    t = Img(16, 16)
    t.shadow(8, 13, 5, 2)
    for x, c in ((4, "#e8607f"), (8, "#f2a830"), (11, "#8a5ad8")):
        t.vline(x, 5, 9, c); t.vline(x + 1, 3, 9, shade(c, 1.2))
    t.rect(2, 12, 12, 2, "#c9b27a")
    return t.outline(OUT)


# ------------------------------------------------------------------ church
def pew():
    t = Img(32, 16)
    t.shadow(16, 14, 14, 2)
    box(t, 1, 2, 30, 5, "#8a5a2e", 1.18, 0.72)
    box(t, 1, 7, 30, 6, "#a8743f", 1.15, 0.72)
    for x in (2, 28):
        t.rect(x, 13, 2, 2, "#5a3a22")
    return t.outline(OUT)


def altar():
    t = Img(48, 32)
    t.shadow(24, 29, 21, 3)
    box(t, 4, 14, 40, 15, "#e6dfd0", 1.12, 0.78)
    t.rect(2, 12, 44, 4, "#f4f4f8"); t.hline(2, 12, 44, "#ffffff"); t.hline(2, 15, 44, "#c4bdae")
    t.rect(22, 3, 4, 10, "#e8c860"); t.rect(19, 5, 10, 3, "#e8c860")
    for x in (9, 37):
        t.rect(x, 7, 3, 6, "#f4f1e6"); t.px(x + 1, 5, "#f2a830"); t.px(x + 1, 6, "#e8843a")
    t.rect(20, 18, 8, 8, "#a8303a"); t.rect(23, 18, 2, 8, "#e8c860"); t.rect(20, 21, 8, 2, "#e8c860")
    return t.outline(OUT)


def wall_cross():
    t = Img(32, 48)
    t.rect(14, 2, 4, 44, "#c9a227"); t.rect(6, 12, 20, 4, "#c9a227")
    t.vline(14, 2, 44, "#f0d060"); t.hline(6, 12, 20, "#f0d060")
    t.rect(15, 6, 2, 2, "#a8303a")
    return t.outline(OUT)


def candle_stand():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    t.rect(7, 8, 2, 6, "#8a6a2a"); t.rect(3, 13, 10, 2, "#8a6a2a")
    t.rect(2, 7, 12, 2, "#c9a227")
    for x in (3, 7, 11):
        t.rect(x, 4, 2, 3, "#f4f1e6"); t.px(x, 2, "#f2a830"); t.px(x, 3, "#e8843a")
    return t.outline(OUT)


def bell_rope():
    t = Img(16, 32)
    t.shadow(8, 29, 5, 2)
    t.rect(2, 0, 12, 3, "#6b4528")
    t.ellipse(8, 9, 6, 6, "#e8c860"); t.rect(2, 9, 12, 5, "#e8c860"); t.hline(1, 14, 14, "#c9a227")
    t.ellipse(8, 9, 3, 3, "#f0d060"); t.rect(7, 15, 2, 2, "#8a6a2a")
    t.vline(8, 17, 13, "#d8c8a0")
    t.rect(7, 27, 2, 3, "#a8303a")
    return t.outline(OUT)


def organ():
    t = Img(48, 32)
    t.shadow(24, 29, 21, 3)
    for i, x in enumerate(range(6, 42, 4)):
        h = 22 - abs(5 - i) * 2
        t.rect(x, 2 + (22 - h), 3, h, "#d8dde4"); t.vline(x, 2 + (22 - h), h, "#f4f6f8")
    box(t, 2, 20, 44, 9, "#7a4a2a", 1.15, 0.72)
    t.rect(6, 22, 36, 2, "#f4f4f8")
    for x in range(8, 40, 3):
        t.vline(x, 22, 2, "#2b2230")
    t.rect(20, 25, 8, 3, "#5a3a22")
    return t.outline(OUT)


def pulpit():
    t = Img(16, 32)
    t.shadow(8, 29, 6, 2)
    box(t, 3, 12, 10, 16, "#8a5a2e", 1.18, 0.72)
    t.rect(1, 6, 14, 7, "#a8743f"); t.hline(1, 6, 14, "#c9945a")
    t.rect(4, 3, 8, 4, "#f4f1e6"); t.hline(5, 4, 6, "#a89c80")
    t.rect(6, 17, 4, 6, "#c9a227")
    return t.outline(OUT)


def lectern():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.rect(7, 8, 2, 6, "#6b4528"); t.rect(4, 13, 8, 2, "#6b4528")
    t.rect(2, 3, 12, 6, "#a8743f"); t.rect(3, 2, 10, 3, "#f4f1e6"); t.vline(8, 2, 3, "#a89c80")
    return t.outline(OUT)


def donation_box():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    box(t, 4, 5, 8, 9, "#8a5a2e", 1.18, 0.72)
    t.rect(6, 6, 4, 1, "#2b2230"); t.rect(7, 9, 2, 2, "#e8c860")
    return t.outline(OUT)


def stained_window():
    t = Img(16, 32)
    t.rect(1, 6, 14, 24, "#3a3e56")
    t.ellipse(8, 8, 7, 7, "#3a3e56")
    cols = ["#e8433f", "#3f6fd1", "#f2c230", "#2f9e6b", "#8e4a8a"]
    k = 0
    for y in range(4, 28, 5):
        for x in range(3, 13, 4):
            t.rect(x, y, 3, 4, cols[k % 5]); k += 1
    t.vline(8, 2, 27, "#f4f4f8")
    return t.outline(OUT)


# ------------------------------------------------------------------ restaurants
def round_table(cloth="#f4f4f8", accent="#d8483f"):
    t = Img(32, 16)
    t.shadow(16, 14, 12, 2)
    t.rect(14, 10, 4, 4, "#7a5230")
    t.ellipse(16, 7, 13, 5.5, cloth)
    t.hline(5, 11, 22, shade(cloth, 0.85))
    for x in (8, 22):
        t.ellipse(x, 7, 3, 1.8, "#e8e8ee"); t.ellipse(x, 7, 1.8, 1, "#ffffff")
    t.rect(15, 5, 2, 3, "#9fd3ee")
    t.px(16, 4, accent)
    return t.outline(OUT)


def menu_stand():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.rect(7, 8, 2, 6, "#6b4528"); t.rect(4, 13, 8, 2, "#6b4528")
    box(t, 3, 1, 10, 8, "#2f3a4a", 1.2, 0.8)
    t.hline(5, 3, 6, "#f4f4f8"); t.hline(5, 5, 5, "#f4f4f8"); t.hline(5, 7, 6, "#f4f4f8")
    return t.outline(OUT)


def cashier_desk():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 1, 5, 30, 9, "#8a5a2e", 1.15, 0.72)
    t.rect(1, 3, 30, 3, "#d9dde2"); t.hline(1, 3, 30, "#f3f5f7")
    box(t, 18, 0, 9, 5, "#3a3e46", 1.2, 0.8); t.rect(20, 1, 5, 2, "#9ad8a0")
    t.rect(4, 1, 6, 2, "#f4f4f8")
    return t.outline(OUT)


def tip_jar_sprite():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    box(t, 4, 5, 8, 9, "#cdeaf8", 1.1, 0.8)
    t.rect(4, 3, 8, 2, "#8a929c")
    for (x, y) in ((6, 10), (8, 12), (9, 9)):
        t.rect(x, y, 2, 1, "#e8c860")
    return t.outline(OUT)


def kitchen_pass():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 2)
    box(t, 1, 6, 30, 8, "#aeb6bf", 1.15, 0.78)
    t.rect(1, 2, 30, 5, "#d9dde2"); t.hline(1, 2, 30, "#f3f5f7")
    t.rect(4, 0, 2, 3, "#f2c230") if False else None
    for x in (6, 14, 22):
        t.ellipse(x + 2, 4, 3, 1.5, "#f4f4f8")
    t.rect(25, 0, 3, 4, "#e8433f")
    return t.outline(OUT)


def wine_free_shelf():
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#8a5a2e", 1.15, 0.72)
    for y in (8, 16, 24):
        t.hline(2, y, 12, "#5a3a22")
    for (x, y, c) in ((3, 3, "#e8c860"), (7, 3, "#d8483f"), (10, 3, "#3f9a4a"), (4, 11, "#f4f4f8"), (9, 11, "#e8843a"),
                      (3, 19, "#cdeaf8"), (8, 19, "#e8c860"), (11, 19, "#d8483f")):
        t.rect(x, y, 3, 4, c)
    return t.outline(OUT)


def sprites():
    s = {}
    for sid, (wt, ht, wall, roof, glyph, awn) in {
        "bld_zoo": (9, 5, "#9fd8a0", "#2f9e6b", "paw", None),
        "bld_base": (9, 5, "#a8b08a", "#4a5a3a", "star", None),
        "bld_wild": (7, 5, "#c9a070", "#3f7a3a", "tree", None),
        "bld_row": (9, 5, "#f4d8a8", "#b5473f", "fork", ("#e8433f", "#f4f4f8")),
        "bld_aquarium": (7, 4, "#9ec3e6", "#2a6ab0", "fish", None),
        "bld_hq": (7, 4, "#b8c0a0", "#4a5a3a", "star", None),
        "bld_barracks": (7, 4, "#a8b08a", "#5a6a3a", "bed", None),
        "bld_armory": (5, 4, "#8a8e98", "#3a3e46", "star", None),
        "bld_mess": (7, 4, "#d8c8a0", "#6a5a3a", "plate", None),
        "bld_depot": (4, 3, "#9a9a82", "#4a5a3a", "wrench", None),
        "bld_clinic": (7, 4, "#f4f4f8", "#c0392b", "cross", None),
        "bld_r_trattoria": (7, 4, "#f4e2b8", "#3f9a4a", "fork", ("#3f9a4a", "#f4f4f8")),
        "bld_r_steakhouse": (7, 4, "#c98a6a", "#6a2f22", "plate", ("#8a3a2a", "#f2e6c8")),
        "bld_r_bistro": (7, 4, "#d6e2f4", "#3f6fd1", "fork", ("#3f6fd1", "#f4f4f8")),
        "bld_r_curry": (7, 4, "#f2c870", "#e08a2a", "plate", ("#e08a2a", "#f4e6a0")),
        "bld_r_seafood": (7, 4, "#bfe4ee", "#2a8ab0", "fish", ("#2a8ab0", "#f4f4f8")),
        "bld_r_diner": (7, 4, "#f4f4f8", "#e8433f", "plate", ("#e8433f", "#f4f4f8")),
    }.items():
        s[sid] = gate_building(wt, ht, wall, roof, glyph, awn)
    s["bld_church"] = church()
    s["bld_hangar"] = hangar()
    s["bld_cabin"] = log_cabin()
    for name, fn in {"tank": tank, "armored": armored, "jeep": jeep, "mtruck": mtruck, "helicopter": helicopter,
                     "fighter": fighter, "cargo": cargo_plane, "radar": radar, "watchtower": watchtower,
                     "flagpole": flagpole, "sandbags": sandbags, "target": target, "obstacle": obstacle_wall,
                     "pullup": pullup_bars, "bunk": bunk, "footlocker": footlocker, "ammo_crate": ammo_crate,
                     "fuel_drum": fuel_drum, "barrier": barrier, "booth": guard_booth, "parade": parade_mark,
                     "radio_table": radio_table, "supplies": supply_stack, "acacia": acacia, "palm": palm,
                     "fern": fern, "ice_rock": ice_rock, "igloo": igloo, "feeder": feeder, "zoo_train": zoo_train,
                     "ticket_booth": ticket_booth, "campfire": campfire, "canoe": canoe, "dock": dock,
                     "dive_board": dive_board, "picnic_table": picnic_table, "fallen_log": fallen_log, "cave": cave,
                     "ranger_sign": ranger_sign, "info_board": info_board, "binocular_stand": binocular_stand,
                     "aqua_plant": aquarium_plant, "pew": pew, "altar": altar, "wall_cross": wall_cross,
                     "candle_stand": candle_stand, "bell_rope": bell_rope, "organ": organ, "pulpit": pulpit,
                     "lectern": lectern, "donation_box": donation_box, "stained_window": stained_window,
                     "round_table": round_table, "menu_stand": menu_stand, "cashier_desk": cashier_desk,
                     "tip_jar": tip_jar_sprite, "kitchen_pass": kitchen_pass, "drink_shelf": wine_free_shelf}.items():
        s["p_" + name] = fn()
    s["p_tent_army"] = tent()
    s["p_tent_camp_orange"] = camp_tent("#e8843a")
    s["p_tent_camp_blue"] = camp_tent("#3f6fd1")
    s["p_kiosk_red"] = kiosk_stall("#e8433f")
    s["p_kiosk_blue"] = kiosk_stall("#3f6fd1")
    s["p_round_table_blue"] = round_table("#cfe0f4", "#3f6fd1")
    s["p_round_table_green"] = round_table("#d8efd0", "#3f9a4a")
    for wid, fn in WEAPONS.items():
        s["ex_" + wid] = fn()
    return s


if __name__ == "__main__":
    import preview
    sp = sprites()
    preview.sheet({k: v for k, v in sp.items() if v.w <= 48 and v.h <= 48}, cols=14, scale=3).save("/tmp/places_sheet.png")
    preview.sheet({k: v for k, v in sp.items() if v.w > 48 or v.h > 48}, cols=4, scale=2).save("/tmp/places_big.png")
    print(len(sp))
