"""Art for the mall: floors, shop signs, escalators, the elevator, the fountain, counters, racks,
shelves, arcade machines, the food tables and the outside of the building."""
import random

import art_objects as o
from art_objects import box, OUT
from pix import Img, shade, mix
import art_icons


# ------------------------------------------------------------------ ground
def mall_floor():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#efe9e0")
    t.rect(8, 0, 8, 8, "#e4ddd2")
    t.rect(0, 8, 8, 8, "#e4ddd2")
    t.hline(0, 0, 16, "#cfc6b8"); t.vline(0, 0, 16, "#cfc6b8")
    t.px(2, 2, "#fbf8f3"); t.px(10, 10, "#fbf8f3")
    return t


def food_floor():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#e9d9bd")
    t.rect(4, 4, 8, 8, "#d9b78a")
    t.frame(4, 4, 8, 8, "#c49a66")
    t.hline(0, 0, 16, "#c9b392"); t.vline(0, 0, 16, "#c9b392")
    return t


def arcade_floor():
    t = Img(16, 16)
    rnd = random.Random(5)
    t.rect(0, 0, 16, 16, "#2c2548")
    for _ in range(14):
        c = rnd.choice(("#e8433f", "#f2c230", "#4a8fd1", "#6cc26f", "#e86ab8"))
        t.px(rnd.randrange(16), rnd.randrange(16), c)
    t.hline(0, 0, 16, "#3a3260"); t.vline(0, 0, 16, "#3a3260")
    return t


def glass():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#a9d6ee")
    t.rect(1, 1, 14, 14, "#bfe3f5")
    t.line(2, 12, 11, 3, "#e8f6fd"); t.line(5, 14, 13, 6, "#e8f6fd")
    t.frame(0, 0, 16, 16, "#6f9db8")
    return t


def mall_wall():
    t = Img(16, 16)
    t.rect(0, 0, 16, 16, "#f4ecdc")
    for x in range(0, 16, 8):
        t.vline(x, 0, 12, "#e5dac4")
    t.hline(0, 9, 16, "#d9b24a")
    t.hline(0, 10, 16, "#fff0b8")
    t.rect(0, 12, 16, 4, "#8a7a68")
    t.hline(0, 12, 16, "#b4a490")
    t.hline(0, 15, 16, "#615446")
    return t


def tiles():
    return {"mallfloor": mall_floor(), "foodfloor": food_floor(), "arcadefloor": arcade_floor(),
            "glass": glass(), "mallwall": mall_wall()}


# ------------------------------------------------------------------ signs
def shop_sign(colour, icon_name):
    """A banner 3 tiles wide with the shop's picture on it."""
    t = Img(48, 16)
    box(t, 1, 2, 46, 12, colour, 1.2, 0.7)
    t.frame(1, 2, 46, 12, shade(colour, 0.55))
    t.rect(4, 4, 40, 8, shade(colour, 1.15))
    t.rect(5, 5, 38, 6, shade(colour, 0.9))
    ic = art_icons.icons().get(icon_name.replace("i_", "i_", 1))
    if ic is not None:
        # the 16 x 16 icon is squeezed to a 12 px picture: drop every fourth row and column
        small = Img(12, 12)
        for y in range(12):
            for x in range(12):
                sx = x + x // 3
                sy = y + y // 3
                c = ic.get(min(sx, 15), min(sy, 15))
                if c and c[3] > 0:
                    small.px(x, y, c)
        t.paste(small, 18, 2)
        t.paste(small.mirror(), 4, 2) if False else None
    for x in (7, 8, 9, 10, 36, 37, 38, 39):
        t.px(x, 8, "#fff7df")
    return t


# ------------------------------------------------------------------ fittings
def escalator(up):
    t = Img(16, 48)
    t.rect(0, 0, 16, 48, (0, 0, 0, 0))
    # side rails
    t.rect(0, 2, 3, 46, "#5a606c"); t.rect(13, 2, 3, 46, "#5a606c")
    t.vline(0, 2, 46, "#8a909c"); t.vline(15, 2, 46, "#2f333b")
    # the belt of steps
    t.rect(3, 2, 10, 46, "#9aa0aa")
    for y in range(3, 48, 4):
        t.hline(3, y, 10, "#6b7480")
        t.hline(3, y + 1, 10, "#c9ced6")
    # an arrow
    ay = 14
    for k in range(4):
        w = 1 + k * 2 if up else 7 - k * 2
        t.hline(8 - w // 2, ay + k, max(w, 1), "#f2c230")
    t.rect(7, ay + 4, 2, 3, "#f2c230") if up else t.rect(7, ay - 3, 2, 3, "#f2c230")
    # a comb plate at the bottom entry
    t.rect(3, 42, 10, 6, "#d9dce2")
    t.hline(3, 42, 10, "#6b7480")
    for x in range(4, 13, 2):
        t.vline(x, 43, 5, "#aab0ba")
    return t.outline(OUT)


def elevator():
    t = Img(48, 32)
    box(t, 0, 0, 48, 32, "#aab2bd", 1.15, 0.7)
    t.rect(3, 3, 42, 3, "#2b2f36")
    for i in range(3):
        t.px(10 + i * 14, 4, "#6cc26f" if i == 0 else "#e8433f")
    # two sliding doors
    t.rect(8, 8, 32, 24, "#d9dee5")
    t.vline(24, 8, 24, "#6b7480"); t.vline(23, 8, 24, "#6b7480")
    t.rect(10, 10, 12, 20, "#c3cad3"); t.rect(26, 10, 12, 20, "#c3cad3")
    t.vline(12, 10, 20, "#eef2f6"); t.vline(28, 10, 20, "#eef2f6")
    # call buttons
    t.rect(42, 14, 3, 3, "#2b2f36"); t.px(43, 15, "#f2c230")
    t.rect(42, 19, 3, 3, "#2b2f36"); t.px(43, 20, "#f2c230")
    return t.outline(OUT)


def fountain():
    t = Img(64, 48)
    t.shadow(32, 44, 28, 4)
    t.ellipse(32, 36, 30, 10, "#c9c9d0")
    t.ellipse(32, 35, 27, 8, "#8cc8e8")
    t.ellipse(32, 35, 21, 5.5, "#a9dcf2")
    t.rect(29, 14, 6, 20, "#c9c9d0")
    t.ellipse(32, 14, 11, 4, "#c9c9d0")
    t.ellipse(32, 13, 8.5, 2.6, "#8cc8e8")
    t.rect(31, 2, 2, 12, "#d6f0fb")
    for (x, y) in ((27, 5), (36, 6), (24, 10), (39, 10), (29, 3), (34, 3)):
        t.px(x, y, "#e8f8ff")
    for k in range(6):
        t.px(26 - k, 10 + k * 2 // 1 % 6 + 4, "#bfe7f7") if False else None
    for x in range(8, 56, 5):
        t.px(x, 36 + (x // 5) % 3, "#e8f8ff")
    return t.outline(OUT)


def mall_counter():
    t = Img(32, 16)
    box(t, 0, 4, 32, 11, "#7a6a9a", 1.2, 0.7)
    t.rect(0, 2, 32, 3, "#f1ece0")
    t.hline(0, 2, 32, "#ffffff")
    t.rect(4, 7, 24, 5, "#6a5a8a")
    t.hline(4, 9, 24, "#9a8abf")
    box(t, 21, 0, 8, 5, "#3a3e46")
    t.rect(22, 1, 6, 2, "#9be08e")
    return t.outline(OUT)


def stall_counter(colour):
    t = Img(32, 16)
    box(t, 0, 4, 32, 11, shade(colour, 0.9), 1.2, 0.7)
    t.rect(0, 2, 32, 3, "#f1ece0")
    t.hline(0, 2, 32, "#ffffff")
    for x in range(1, 31, 4):
        t.rect(x, 6, 2, 6, shade(colour, 1.3))
    t.rect(5, 0, 5, 3, "#fff7df"); t.rect(20, 0, 6, 3, "#fff7df")
    t.rect(6, 1, 3, 1, shade(colour, 1.2))
    return t.outline(OUT)


def clothes_rack():
    t = Img(32, 16)
    t.shadow(16, 14, 13, 1.6)
    t.hline(2, 2, 28, "#8a929c")
    t.vline(3, 2, 12, "#8a929c"); t.vline(28, 2, 12, "#8a929c")
    cols = ["#e8433f", "#4a8fd1", "#f2c230", "#6cc26f", "#8e6bbf", "#f58fb4", "#f28c28"]
    for i, x in enumerate(range(5, 28, 3)):
        c = cols[i % len(cols)]
        t.rect(x, 3, 2, 9, c)
        t.px(x, 3, shade(c, 1.4))
        t.px(x + 1, 11, shade(c, 0.7))
    t.hline(2, 13, 28, "#5a606c")
    return t.outline(OUT)


def shoe_rack():
    t = Img(32, 16)
    box(t, 1, 1, 30, 14, "#b98550", 1.15, 0.72)
    for y in (5, 10):
        t.hline(2, y, 28, "#7a5530")
    cols = ["#e8433f", "#3f6fd1", "#f4f4f4", "#2b2f36", "#f2c230", "#6cc26f"]
    for i, x in enumerate(range(3, 28, 5)):
        for y in (2, 7, 11):
            t.rect(x, y, 4, 2, cols[(i + y) % len(cols)])
            t.px(x + 3, y + 1, "#f4f4f4")
    return t.outline(OUT)


def mannequin():
    t = Img(16, 32)
    t.shadow(8, 29, 6, 1.5)
    t.ellipse(8, 6, 3, 3.4, "#e6dcc8")
    t.rect(7, 9, 2, 2, "#d0c4aa")
    t.rect(4, 11, 8, 11, "#4a8fd1")
    t.hline(4, 11, 8, "#7fb5e6")
    t.rect(2, 12, 2, 8, "#e6dcc8"); t.rect(12, 12, 2, 8, "#e6dcc8")
    t.rect(5, 22, 6, 6, "#3b4a6b")
    t.rect(7, 28, 2, 2, "#8a929c"); t.hline(4, 30, 8, "#6b7480")
    return t.outline(OUT)


def stocked_shelf(variant):
    pal = [
        ["#e8433f", "#4a8fd1", "#f2c230", "#6cc26f"],
        ["#8e6bbf", "#f58fb4", "#3aa89a", "#f28c28"],
        ["#f4f4f4", "#3f6fd1", "#e8433f", "#2b2f36"],
        ["#6b4528", "#c9a56a", "#f2c230", "#4a8fd1"],
    ][variant % 4]
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#cdd3da", 1.15, 0.72)
    for r, y in enumerate((3, 12, 21)):
        t.rect(2, y, 12, 8, "#9aa0aa")
        for i in range(4):
            c = pal[(i + r) % 4]
            hh = 5 - (i % 2)
            t.rect(3 + i * 3, y + 7 - hh, 2, hh, c)
            t.px(3 + i * 3, y + 7 - hh, shade(c, 1.4))
        t.hline(2, y + 8, 12, "#e4e8ee")
    return t.outline(OUT)


def book_shelf_tall():
    t = Img(16, 32)
    box(t, 1, 1, 14, 30, "#8a5a32", 1.15, 0.7)
    cols = ["#e8433f", "#3f6fd1", "#6cc26f", "#f2c230", "#8e6bbf", "#f4f4f4"]
    for r, y in enumerate((3, 12, 21)):
        t.rect(2, y, 12, 8, "#5a3a22")
        x = 3
        i = r
        while x < 13:
            w = 2 if (i % 3) else 1
            c = cols[i % len(cols)]
            t.rect(x, y + 1 + (i % 2), w, 7 - (i % 2), c)
            x += w + 0
            i += 1
        t.hline(2, y + 8, 12, "#b88a5a")
    return t.outline(OUT)


def display_case():
    t = Img(32, 16)
    t.shadow(16, 14, 14, 1.6)
    box(t, 0, 5, 32, 10, "#4a3a6a", 1.2, 0.7)
    t.rect(1, 1, 30, 5, "#cfeaf8")
    t.frame(1, 1, 30, 5, "#8fb3c2")
    t.hline(3, 2, 8, "#ffffff")
    for x, c in ((6, "#f2c230"), (13, "#e8433f"), (20, "#4a8fd1"), (26, "#f2c230")):
        t.rect(x, 3, 3, 2, c)
    return t.outline(OUT)


def arcade_machine(colour):
    t = Img(16, 32)
    t.shadow(8, 29, 6, 1.5)
    box(t, 2, 1, 12, 29, colour, 1.2, 0.65)
    t.rect(3, 3, 10, 3, shade(colour, 1.4))
    t.rect(4, 8, 8, 8, "#1c1a24")
    t.rect(5, 9, 6, 6, "#4a8fd1")
    t.px(7, 11, "#f2c230"); t.px(9, 13, "#e8433f"); t.px(6, 14, "#6cc26f")
    t.rect(3, 18, 10, 5, shade(colour, 0.8))
    t.px(5, 20, "#e8433f"); t.px(5, 19, "#2b2f36")
    t.px(9, 20, "#f2c230"); t.px(11, 20, "#6cc26f")
    t.rect(4, 25, 8, 4, "#2b2f36")
    return t.outline(OUT)


def info_desk():
    t = Img(48, 16)
    t.shadow(24, 14, 22, 1.6)
    box(t, 0, 4, 48, 11, "#6a8fb8", 1.2, 0.7)
    t.rect(0, 2, 48, 3, "#f1ece0")
    t.hline(0, 2, 48, "#ffffff")
    # a big "i" sign
    t.ellipse(24, 10, 4.5, 4.5, "#f4f1e6")
    t.rect(23, 9, 2, 4, "#3f6fd1"); t.px(23, 7, "#3f6fd1"); t.px(24, 7, "#3f6fd1")
    t.rect(5, 0, 6, 3, "#3a3e46"); t.rect(6, 1, 4, 1, "#8fd0ff")
    t.rect(36, 0, 6, 3, "#fff7df")
    return t.outline(OUT)


def food_table():
    """A table seen from above-ish, with a chair on each side and some trays: 3 x 2 tiles."""
    t = Img(48, 32)
    t.shadow(24, 28, 20, 2.5)
    for (x, y) in ((3, 6), (35, 6), (3, 18), (35, 18)):
        box(t, x, y, 10, 8, "#c0392b", 1.2, 0.7)
        t.rect(x + 1, y + 5, 8, 2, "#8f2a20")
    box(t, 9, 7, 30, 18, "#e9dcc4", 1.1, 0.8)
    t.rect(9, 22, 30, 3, "#b89e72")
    t.rect(11, 25, 3, 4, "#6e5a4a"); t.rect(34, 25, 3, 4, "#6e5a4a")
    t.rect(13, 10, 8, 5, "#f8f8fb"); t.rect(14, 11, 6, 3, "#e8433f")
    t.rect(27, 12, 8, 5, "#f8f8fb"); t.rect(28, 13, 6, 3, "#f2c230")
    t.rect(22, 9, 3, 4, "#6cc26f")
    return t.outline(OUT)


def planter():
    t = Img(16, 32)
    t.shadow(8, 29, 6, 1.5)
    t.rect(3, 22, 10, 8, "#b9a98f")
    t.hline(3, 22, 10, "#d9ccb4")
    t.rect(2, 21, 12, 2, "#d9ccb4")
    for (cx, cy, r, c) in ((8, 10, 6, "#3f9a4a"), (5, 14, 4, "#4aae56"), (11, 14, 4, "#35883f"), (8, 5, 3.4, "#55c060")):
        t.ellipse(cx, cy, r, r, c)
    t.px(6, 8, "#8fe08a"); t.px(10, 12, "#8fe08a")
    t.rect(7, 18, 2, 4, "#6b4528")
    return t.outline(OUT)


def sofa_mall():
    return o.sofa("#5a7fb8")


def bld_mall():
    """The outside of the mall: 11 x 5 tiles, glass front, a big sign and a double door."""
    wt, ht = 11, 5
    W, H = wt * 16, ht * 16
    t = Img(W, H)
    t.shadow(W // 2, H - 2, W // 2 - 4, 3)
    # flat roof with a cornice
    box(t, 2, 2, W - 4, 20, "#d9d2c4", 1.12, 0.78)
    t.rect(2, 20, W - 4, 3, "#9a8f7c")
    for x in range(6, W - 6, 8):
        t.vline(x, 5, 12, "#cbc2b0")
    # the sign
    sx = W // 2 - 40
    box(t, sx, 6, 80, 12, "#2f4a8a", 1.25, 0.7)
    t.frame(sx, 6, 80, 12, "#f2c230")
    for k in range(8):
        t.rect(sx + 6 + k * 9, 9, 6, 6, ("#e8433f", "#f2c230", "#6cc26f", "#4a8fd1")[k % 4])
        t.px(sx + 7 + k * 9, 10, "#ffffff")
    # glass front
    box(t, 2, 23, W - 4, H - 24, "#c8d6e0", 1.1, 0.75)
    for x in range(6, W - 6, 28):
        t.rect(x, 27, 24, H - 33, "#8fc4e2")
        t.hline(x, 27, 24, "#d9f0fb")
        t.line(x + 3, H - 8, x + 12, 29, "#c4e6f6")
        t.vline(x + 12, 27, H - 33, "#e8f4fb")
    # the big double door in the bottom-centre tile and its neighbours
    dx = W // 2 - 8
    t.rect(dx, H - 30, 16, 30, "#5a606c")
    t.rect(dx + 1, H - 28, 6, 27, "#9fd3ee"); t.rect(dx + 9, H - 28, 6, 27, "#9fd3ee")
    t.hline(dx + 1, H - 28, 6, "#e8f8ff"); t.hline(dx + 9, H - 28, 6, "#e8f8ff")
    t.vline(dx + 7, H - 28, 28, "#2b2f36")
    t.px(dx + 6, H - 14, "#f2c230"); t.px(dx + 9, H - 14, "#f2c230")
    t.rect(dx, H - 2, 16, 2, "#8f8f96")
    return t.outline(OUT)


# ------------------------------------------------------------------ the table of everything
ARCADE_COLOURS = ["#c0392b", "#2f6fb8", "#2f9e6b", "#8e4aa8"]


def sprites(shops):
    """shops = {shop id: (colour, sign icon)} from mall_items.SHOPS"""
    s = dict(tiles())
    s["esc_up"] = escalator(True)
    s["esc_down"] = escalator(False)
    s["elevator"] = elevator()
    s["fountain"] = fountain()
    s["m_counter"] = mall_counter()
    s["m_rack"] = clothes_rack()
    s["m_shoerack"] = shoe_rack()
    s["m_mannequin"] = mannequin()
    for i in range(4):
        s["m_shelf%d" % i] = stocked_shelf(i)
    s["m_books"] = book_shelf_tall()
    s["m_case"] = display_case()
    for i, c in enumerate(ARCADE_COLOURS):
        s["m_arcade%d" % i] = arcade_machine(c)
    s["m_info"] = info_desk()
    s["m_table"] = food_table()
    s["m_planter"] = planter()
    s["bld_mall"] = bld_mall()
    for sid, (colour, icon) in shops.items():
        s["sign_" + sid] = shop_sign(colour, icon)
        s["stall_" + sid] = stall_counter(colour)
    s.update(art_icons.icons())
    return s
