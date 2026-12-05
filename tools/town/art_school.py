"""Art for the second part of Lingo Town: the school, the cafe, the news kiosk, the sports field and
the trail. Same toolkit as art_objects.py."""
import random

import art_objects as o
from art_objects import box, OUT
from pix import Img, shade


# ------------------------------------------------------------------ ground
def field():
    """Mown grass in stripes."""
    t = Img(16, 16)
    rnd = random.Random(31)
    t.rect(0, 0, 16, 8, "#5fb34f")
    t.rect(0, 8, 16, 8, "#6cc05a")
    for _ in range(10):
        t.px(rnd.randrange(16), rnd.randrange(16), "#4f9f45")
    return t


def court():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#d27b3e")
    for y in (3, 11):
        t.hline(0, y, 16, "#c0692f")
    t.vline(0, 0, 16, "#f4f1e6")
    t.vline(15, 0, 16, "#c0692f")
    return t


def hall():
    t = Img(16, 16)
    for ty in range(2):
        for tx in range(2):
            t.rect(tx * 8, ty * 8, 8, 8, "#e6dcc6" if (tx + ty) % 2 == 0 else "#cdbf9f")
    t.hline(0, 0, 16, "#b8a982")
    t.vline(0, 0, 16, "#b8a982")
    return t


def plank():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#a8743f")
    for y in (0, 5, 10):
        t.hline(0, y, 16, "#6e4826")
        t.hline(0, y + 1, 16, "#c18a52")
    for x, y in ((3, 2), (11, 7), (6, 12)):
        t.px(x, y, "#6e4826")
    return t


def tiles():
    return {"field": field(), "court": court(), "hall": hall(), "plank": plank()}


# ------------------------------------------------------------------ buildings
def school():
    t = o.building(9, 5, "#c8694b", "#4d5a73", door_col="#2f5d8a")
    W = 144
    # a bell tower sign: board with a book
    sx, sy = W // 2 - 20, 9
    box(t, sx, sy, 40, 14, "#fff7df", 1.0, 0.8)
    t.frame(sx, sy, 40, 14, "#7a5a3c")
    t.rect(sx + 9, sy + 4, 9, 7, "#d94a4a")
    t.rect(sx + 22, sy + 4, 9, 7, "#f4f1e6")
    t.vline(sx + 19, sy + 4, 7, "#7a5a3c")
    t.hline(sx + 10, sy + 6, 7, "#fbd3d3")
    t.hline(sx + 24, sy + 6, 5, "#bbbbbb")
    t.hline(sx + 24, sy + 8, 5, "#bbbbbb")
    return t


def cafe():
    t = o.building(5, 4, "#f1e0c0", "#7a4a3a", awning=("#6b4a2e", "#f6e7b8"))
    W = 80
    sx, sy = W // 2 - 14, 8
    box(t, sx, sy, 28, 12, "#fff7df", 1.0, 0.8)
    t.frame(sx, sy, 28, 12, "#7a5a3c")
    # a cup
    t.rect(sx + 9, sy + 3, 8, 6, "#ffffff")
    t.rect(sx + 17, sy + 4, 2, 3, "#ffffff")
    t.hline(sx + 9, sy + 3, 8, "#7a4a2a")
    t.vline(sx + 11, sy - 1, 2, "#cfcfd6")
    t.vline(sx + 14, sy - 1, 2, "#cfcfd6")
    return t


# ------------------------------------------------------------------ outdoors
def kiosk():
    t = Img(48, 16)
    box(t, 0, 4, 48, 11, "#c4854a", 1.15, 0.75)
    t.rect(0, 2, 48, 3, "#efe8d6")
    t.hline(0, 2, 48, "#ffffff")
    for x in range(2, 46, 4):
        t.rect(x, 5, 2, 8, "#e8433f" if (x // 4) % 2 == 0 else "#f6f6f6")
    for i, c in enumerate(("#f2c230", "#4a7be0", "#6cc26f")):
        t.rect(5 + i * 8, 0, 6, 4, "#f4f1e6")
        t.hline(5 + i * 8, 1, 6, c)
    return t.outline(OUT)


def news_rack():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 2)
    box(t, 2, 2, 12, 12, "#7a5a3c", 1.15, 0.72)
    for i, c in enumerate(("#f4f1e6", "#f2e1a0", "#dfe8f4")):
        t.rect(3, 3 + i * 3, 10, 3, c)
        t.hline(4, 4 + i * 3, 6, "#9a9aa4")
    t.rect(3, 12, 10, 2, "#5a3d25")
    return t.outline(OUT)


def goal():
    t = Img(32, 32)
    t.shadow(16, 29, 13, 2)
    for x in range(2, 30, 3):
        t.vline(x, 8, 20, "#e8eaee80")
    for y in range(10, 28, 3):
        t.hline(2, y, 28, "#e8eaee80")
    t.rect(1, 6, 30, 3, "#f6f6f6")
    t.rect(1, 6, 3, 23, "#f6f6f6")
    t.rect(28, 6, 3, 23, "#f6f6f6")
    t.hline(1, 8, 30, "#c8ccd4")
    return t.outline(OUT)


def hoop():
    t = Img(16, 32)
    t.shadow(8, 29, 5, 1.6)
    t.rect(7, 10, 2, 19, "#5a5f6b")
    box(t, 2, 1, 12, 9, "#f4f4f4", 1.0, 0.8)
    t.frame(2, 1, 12, 9, "#e8433f")
    t.frame(5, 4, 6, 4, "#d9531e")
    t.rect(5, 9, 6, 1, "#f6f6f6")
    for x in (5, 7, 9):
        t.vline(x, 10, 4, "#e8eaee")
    return t.outline(OUT)


def berry_bush():
    t = o.bush()
    for x, y in ((4, 6), (7, 8), (10, 6), (6, 10), (11, 9), (8, 5)):
        t.rect(x, y, 2, 2, "#d92f4a")
        t.px(x, y, "#ff8aa0")
    return t.outline(OUT)


def camera_stand():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.line(8, 8, 4, 14, "#5a5f6b")
    t.line(8, 8, 12, 14, "#5a5f6b")
    t.line(8, 8, 8, 14, "#5a5f6b")
    box(t, 3, 2, 10, 7, "#3a3e46", 1.3, 0.7)
    t.ellipse(8, 5.5, 2.4, 2.4, "#8fb6ee")
    t.px(7, 5, "#ffffff")
    t.rect(4, 1, 3, 2, "#e8433f")
    return t.outline(OUT)


# ------------------------------------------------------------------ the school inside
def school_desk():
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    box(t, 2, 5, 12, 4, "#d8b27a", 1.15, 0.75)
    t.rect(3, 9, 2, 5, "#6e5a4a")
    t.rect(11, 9, 2, 5, "#6e5a4a")
    t.rect(5, 3, 4, 2, "#f4f1e6")
    t.px(10, 4, "#e8433f")
    t.rect(6, 10, 4, 4, "#7a8696")
    return t.outline(OUT)


def blackboard():
    t = Img(32, 16)
    t.rect(1, 1, 30, 13, "#8a6a42")
    t.rect(2, 2, 28, 11, "#2f4a3c")
    t.hline(4, 5, 12, "#e8eaee")
    t.hline(4, 8, 18, "#e8eaee")
    t.hline(20, 5, 6, "#f2c230")
    t.rect(3, 13, 26, 1, "#6e5230")
    t.rect(6, 12, 4, 1, "#ffffff")
    return t.outline(OUT)


def globe():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.rect(6, 12, 4, 2, "#6e5a4a")
    t.vline(8, 10, 3, "#6e5a4a")
    t.ellipse(8, 7, 5.2, 5.2, "#4a8fd1")
    t.ellipse(6, 6, 2.2, 2.4, "#6cc26f")
    t.ellipse(10.5, 9, 1.8, 1.6, "#6cc26f")
    t.px(5, 4, "#cfe9f5")
    return t.outline(OUT)


def easel():
    t = Img(16, 32)
    t.shadow(8, 29, 6, 1.6)
    t.line(8, 6, 3, 29, "#7a5a3c")
    t.line(8, 6, 13, 29, "#7a5a3c")
    t.line(8, 6, 8, 29, "#7a5a3c")
    box(t, 2, 4, 12, 14, "#f6f6f6", 1.0, 0.85)
    t.rect(4, 8, 4, 4, "#e8433f")
    t.rect(8, 6, 4, 3, "#4a7be0")
    t.rect(7, 12, 5, 4, "#f2c230")
    t.rect(4, 17, 8, 1, "#7a5a3c")
    return t.outline(OUT)


def mic_stand():
    t = Img(16, 16)
    t.shadow(8, 14, 4, 1.2)
    t.vline(8, 6, 8, "#4a4f58")
    t.hline(5, 14, 7, "#3a3e46")
    t.ellipse(8, 4, 2.4, 2.8, "#8a929c")
    t.hline(6, 4, 5, "#cfd3d8")
    return t.outline(OUT)


def lunch_table():
    t = Img(32, 16)
    box(t, 0, 4, 32, 9, "#d9d2c0", 1.1, 0.8)
    t.rect(2, 12, 3, 3, "#7a8696")
    t.rect(27, 12, 3, 3, "#7a8696")
    for x, c in ((4, "#e8433f"), (14, "#4a7be0"), (23, "#6cc26f")):
        t.rect(x, 5, 6, 4, "#f4f4f4")
        t.rect(x + 1, 6, 4, 2, c)
    return t.outline(OUT)


def locker():
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#4a7be0", 1.2, 0.7)
    t.rect(3, 4, 10, 10, "#3a64c0")
    t.rect(3, 17, 10, 10, "#3a64c0")
    for y in (6, 8, 10):
        t.hline(5, y, 6, "#2d4f9a")
    t.px(11, 10, "#f2c230")
    t.px(11, 22, "#f2c230")
    return t.outline(OUT)


def gym_mat():
    t = Img(32, 16)
    box(t, 1, 3, 30, 11, "#4a8fd1", 1.2, 0.75)
    t.hline(1, 8, 30, "#3a7ab8")
    t.vline(16, 3, 11, "#3a7ab8")
    return t.outline(OUT)


# ------------------------------------------------------------------ the cafe inside
def cafe_counter():
    t = Img(32, 16)
    box(t, 0, 4, 32, 11, "#8a5a3a", 1.15, 0.75)
    t.rect(0, 2, 32, 3, "#efe8d6")
    t.hline(0, 2, 32, "#ffffff")
    # coffee machine and cups
    box(t, 3, 0, 8, 5, "#3a3e46")
    t.rect(4, 1, 6, 1, "#e8433f")
    t.rect(22, 1, 3, 3, "#ffffff")
    t.rect(26, 1, 3, 3, "#ffffff")
    return t.outline(OUT)


def menu_board():
    t = Img(32, 16)
    t.rect(1, 1, 30, 13, "#6e5230")
    t.rect(2, 2, 28, 11, "#2b2f36")
    for y, w in ((4, 14), (7, 18), (10, 10)):
        t.hline(4, y, w, "#f4f1e6")
    t.hline(21, 4, 6, "#f2c230")
    t.hline(25, 7, 3, "#f2c230")
    return t.outline(OUT)


def bistro_table():
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.5)
    t.ellipse(8, 8, 6, 3.4, "#e8d4b0")
    t.ellipse(8, 7.5, 5, 2.6, "#f4e6c8")
    t.rect(7, 10, 2, 4, "#6e5a4a")
    t.hline(5, 14, 6, "#4a3d32")
    t.rect(6, 4, 4, 3, "#ffffff")
    t.hline(6, 4, 4, "#7a4a2a")
    t.px(10, 5, "#ffffff")
    return t.outline(OUT)


def sprites():
    s = {}
    s.update(tiles())
    s["bld_school"] = school()
    s["bld_cafe"] = cafe()
    s["kiosk"] = kiosk()
    s["news_rack"] = news_rack()
    s["goal"] = goal()
    s["hoop"] = hoop()
    s["berry_bush"] = berry_bush()
    s["camera_stand"] = camera_stand()
    s["school_desk"] = school_desk()
    s["blackboard"] = blackboard()
    s["globe"] = globe()
    s["easel"] = easel()
    s["mic_stand"] = mic_stand()
    s["lunch_table"] = lunch_table()
    s["locker"] = locker()
    s["gym_mat"] = gym_mat()
    s["cafe_counter"] = cafe_counter()
    s["menu_board"] = menu_board()
    s["bistro_table"] = bistro_table()
    return s
