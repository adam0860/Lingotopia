"""More ground tiles for the Avenue, the base, the zoo, the park, the church and the restaurants."""
import random

from pix import Img, shade


def _speck(t, rnd, cols, n):
    for _ in range(n):
        t.px(rnd.randrange(16), rnd.randrange(16), rnd.choice(cols))


def savanna():
    rnd = random.Random(31)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#c9b25a")
    _speck(t, rnd, ["#b89e48", "#d8c470"], 22)
    for _ in range(4):
        x, y = rnd.randrange(1, 14), rnd.randrange(3, 14)
        t.vline(x, y - 2, 3, "#a08a3a"); t.px(x + 1, y - 1, "#a08a3a")
    return t


def jungle():
    rnd = random.Random(32)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#3f8a4a")
    _speck(t, rnd, ["#337a3e", "#4a9a55"], 26)
    for _ in range(3):
        x, y = rnd.randrange(1, 13), rnd.randrange(2, 13)
        t.px(x, y, "#2a6a34"); t.px(x + 1, y + 1, "#2a6a34"); t.px(x + 2, y, "#2a6a34")
    return t


def snow():
    rnd = random.Random(33)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#eef4fa")
    _speck(t, rnd, ["#dbe6f2", "#ffffff"], 24)
    for _ in range(2):
        x, y = rnd.randrange(1, 12), rnd.randrange(2, 14)
        t.hline(x, y, 3, "#c4d4e6")
    return t


def stone():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#d8d2c6")
    for (x, y, w, h) in ((0, 0, 8, 8), (8, 0, 8, 8), (0, 8, 8, 8), (8, 8, 8, 8)):
        t.hline(x, y, w, "#e8e2d6")
        t.vline(x, y, h, "#e8e2d6")
        t.hline(x, y + h - 1, w, "#b5ae9f")
        t.vline(x + w - 1, y, h, "#b5ae9f")
    t.px(3, 4, "#c4bdae"); t.px(11, 12, "#c4bdae")
    return t


def red_carpet():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#a8303a")
    t.vline(0, 0, 16, "#e8c860"); t.vline(15, 0, 16, "#e8c860")
    t.vline(1, 0, 16, "#7a1f2a"); t.vline(14, 0, 16, "#7a1f2a")
    for y in (3, 11):
        t.rect(6, y, 4, 2, "#c4505a")
    return t


def concrete():
    rnd = random.Random(34)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#b4b8be")
    _speck(t, rnd, ["#a4a8ae", "#c4c8ce"], 20)
    t.hline(0, 15, 16, "#9a9ea6"); t.vline(15, 0, 16, "#9a9ea6")
    return t


def gravel():
    rnd = random.Random(35)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#a9a190")
    _speck(t, rnd, ["#8f8776", "#c4bca8", "#b8b09c"], 40)
    return t


def tarmac():
    rnd = random.Random(36)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#4a4e58")
    _speck(t, rnd, ["#3f434c", "#575b66"], 18)
    return t


def tarmac_line():
    t = tarmac()
    t.rect(6, 0, 4, 8, "#e8d84a")
    return t


def check(c1, c2):
    t = Img(16, 16)
    for (x, y) in ((0, 0), (8, 8)):
        t.rect(x, y, 8, 8, c1)
    for (x, y) in ((8, 0), (0, 8)):
        t.rect(x, y, 8, 8, c2)
    t.hline(0, 0, 16, shade(c1, 1.15))
    return t


def dark_wood():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#7a5232")
    for y in (0, 5, 10):
        t.hline(0, y, 16, "#5a3a22")
    t.vline(5, 1, 4, "#5a3a22"); t.vline(11, 6, 4, "#5a3a22"); t.vline(3, 11, 5, "#5a3a22")
    t.hline(1, 2, 3, "#8a6242"); t.hline(8, 7, 4, "#8a6242"); t.hline(5, 12, 4, "#8a6242")
    return t


def park_grass():
    """A deeper meadow green for the wildlife park."""
    rnd = random.Random(37)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#5aa94a")
    _speck(t, rnd, ["#4a9a3e", "#6cbf55"], 22)
    return t


def pine_floor():
    rnd = random.Random(38)
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#7a6a3a")
    _speck(t, rnd, ["#6a5a30", "#8a7a48", "#5a7a3a"], 30)
    return t


def tiles():
    out = {"savanna": savanna(), "jungle": jungle(), "snow": snow(), "stone": stone(), "redcarpet": red_carpet(),
           "concrete": concrete(), "gravel": gravel(), "tarmac": tarmac(), "tarmac_line": tarmac_line(),
           "check_red": check("#f4ecdc", "#d8483f"), "check_dark": check("#e8dcc0", "#3a3e46"),
           "check_blue": check("#f4f4f8", "#7aa8d8"), "dark_wood": dark_wood(), "meadow": park_grass(),
           "pine_floor": pine_floor()}
    return out
