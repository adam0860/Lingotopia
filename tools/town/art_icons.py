"""Icons (16 x 16) for everything the mall sells.  Each icon is a small template with colours, so a
hundred items share a few dozen shapes.  icons() -> {"i_<item id>": Img}."""
from pix import Img, shade

OUT = "#2b2230"
SKIN = "#f1c9a0"


def _o(t):
    return t.outline(OUT)


# ------------------------------------------------------------------ clothes
def tee(c, c2=None):
    t = Img(16, 16)
    t.rect(4, 3, 8, 11, c)
    t.rect(1, 3, 4, 4, c); t.rect(11, 3, 4, 4, c)
    t.rect(6, 3, 4, 2, shade(c, 0.7))
    t.hline(4, 13, 8, shade(c, 0.8))
    if c2:
        t.rect(5, 8, 6, 2, c2)
    return _o(t)


def shirt_buttons(c, c2="#f4f4f4"):
    t = tee(c)
    t = Img(16, 16)
    t.rect(4, 3, 8, 11, c)
    t.rect(1, 3, 4, 6, c); t.rect(11, 3, 4, 6, c)
    t.vline(8, 4, 10, c2)
    for y in (6, 9, 12):
        t.px(8, y, shade(c, 0.6))
    t.rect(6, 3, 4, 2, c2)
    return _o(t)


def trousers(c, shortlen=False):
    t = Img(16, 16)
    h = 6 if shortlen else 12
    t.rect(4, 2, 8, 3, c)
    t.rect(4, 5, 3, h, c); t.rect(9, 5, 3, h, c)
    t.rect(7, 5, 2, 3, c)
    t.hline(4, 2, 8, shade(c, 1.3))
    t.vline(8, 5, 3, shade(c, 0.7))
    return _o(t)


def skirt(c):
    t = Img(16, 16)
    t.rect(5, 3, 6, 2, c)
    for k in range(8):
        t.hline(5 - k // 2, 5 + k, 6 + (k // 2) * 2, c if k % 2 else shade(c, 1.15))
    return _o(t)


def dress_icon(c):
    t = Img(16, 16)
    t.rect(6, 1, 1, 3, c); t.rect(9, 1, 1, 3, c)
    t.rect(5, 4, 6, 4, c)
    for k in range(7):
        t.hline(5 - k // 2, 8 + k, 6 + (k // 2) * 2, c if k % 2 else shade(c, 1.15))
    t.hline(5, 7, 6, shade(c, 0.7))
    return _o(t)


def jacket(c, c2="#f4f4f4"):
    t = Img(16, 16)
    t.rect(4, 2, 8, 12, c)
    t.rect(1, 3, 3, 9, c); t.rect(12, 3, 3, 9, c)
    t.vline(8, 3, 11, c2)
    t.rect(6, 2, 4, 2, shade(c, 0.7))
    t.hline(4, 13, 8, shade(c, 0.75))
    return _o(t)


def hat_icon(c, c2="#f4f4f4"):
    t = Img(16, 16)
    t.ellipse(8, 8, 4.5, 4, c)
    t.rect(3, 9, 10, 3, c)
    t.ellipse(8, 12.5, 7, 1.8, shade(c, 0.85))
    t.hline(4, 9, 8, c2)
    return _o(t)


def scarf(c, c2):
    t = Img(16, 16)
    t.rect(2, 4, 12, 4, c)
    t.rect(10, 8, 3, 6, c)
    for x in range(2, 14, 3):
        t.vline(x, 4, 4, c2)
    for y in (9, 12):
        t.hline(10, y, 3, c2)
    return _o(t)


def gloves(c):
    t = Img(16, 16)
    for ox in (1, 8):
        t.rect(ox + 1, 7, 5, 6, c)
        for i in range(4):
            t.rect(ox + 1 + i, 3 - (i % 2), 1, 5, c)
        t.rect(ox, 8, 2, 3, c)
        t.hline(ox + 1, 12, 5, shade(c, 0.7))
    return _o(t)


def socks(c, c2="#f4f4f4"):
    t = Img(16, 16)
    t.rect(5, 2, 5, 8, c)
    t.rect(5, 9, 9, 4, c)
    t.hline(5, 2, 5, c2); t.hline(5, 3, 5, c2)
    t.rect(11, 11, 3, 2, shade(c, 0.8))
    return _o(t)


def tie(c, c2):
    t = Img(16, 16)
    t.rect(6, 1, 4, 3, shade(c, 0.8))
    for k in range(9):
        t.hline(6 - (k > 5), 4 + k, 4 + (k > 5) * 2 - (k > 7) * 2, c)
    t.rect(7, 6, 2, 2, c2)
    return _o(t)


def sneaker(c, c2="#f4f4f4"):
    t = Img(16, 16)
    t.rect(2, 4, 5, 8, c)
    t.rect(2, 9, 13, 3, c)
    t.rect(7, 6, 4, 4, c)
    t.hline(2, 12, 13, c2); t.hline(2, 13, 13, shade(c2, 0.8))
    for x in (4, 6):
        t.hline(x, 7, 2, c2)
    return _o(t)


def boot(c):
    t = Img(16, 16)
    t.rect(4, 1, 6, 11, c)
    t.rect(4, 8, 11, 4, c)
    t.hline(4, 1, 6, shade(c, 1.3))
    t.hline(4, 12, 11, shade(c, 0.6)); t.hline(4, 13, 11, "#2b2230")
    return _o(t)


def sandal(c):
    t = Img(16, 16)
    t.ellipse(8, 11, 7, 2.5, "#c9a06a")
    for x in (5, 8, 11):
        t.rect(x, 6, 2, 5, c)
    t.hline(5, 6, 8, shade(c, 1.2))
    return _o(t)


def heel(c):
    t = Img(16, 16)
    t.rect(2, 3, 3, 6, c)
    t.rect(2, 9, 9, 2, c)
    t.rect(9, 7, 5, 4, c)
    t.vline(2, 11, 3, "#2b2230")
    t.hline(2, 11, 12, shade(c, 0.7))
    return _o(t)


def slipper(c):
    t = Img(16, 16)
    t.ellipse(8, 10, 6.5, 3.5, c)
    t.ellipse(10, 8, 4, 2.2, shade(c, 1.3))
    return _o(t)


def umbrella(c):
    t = Img(16, 16)
    t.ellipse(8, 6, 7, 5, c)
    t.rect(1, 6, 14, 3, "#f8f8fb")
    for x in (1, 5, 9, 13):
        t.ellipse(x + 1.5, 9, 1.8, 1.5, c)
    t.vline(8, 9, 5, "#6b4528")
    t.rect(8, 13, 3, 1, "#6b4528")
    t.px(7, 13, "#6b4528")
    return _o(t)


# ------------------------------------------------------------------ gadgets
def phone(c="#2b2f36"):
    t = Img(16, 16)
    t.rect(5, 1, 6, 14, c)
    t.rect(6, 2, 4, 10, "#8fd0ff")
    t.px(7, 3, "#e6f6ff")
    t.rect(7, 13, 2, 1, "#9aa0aa")
    return _o(t)


def laptop(c="#8a929c"):
    t = Img(16, 16)
    t.rect(3, 3, 10, 7, "#2b2f36")
    t.rect(4, 4, 8, 5, "#8fd0ff")
    t.rect(1, 10, 14, 3, c)
    t.hline(1, 10, 14, shade(c, 1.3))
    t.hline(6, 11, 4, shade(c, 0.7))
    return _o(t)


def tablet(c="#2b2f36"):
    t = Img(16, 16)
    t.rect(3, 2, 10, 12, c)
    t.rect(4, 3, 8, 9, "#ffd88f")
    t.px(8, 13, "#9aa0aa")
    t.rect(5, 5, 6, 1, "#f28c28"); t.rect(5, 7, 4, 1, "#e8433f")
    return _o(t)


def headphones(c="#e8433f"):
    t = Img(16, 16)
    for x in (3, 4, 11, 12):
        t.vline(x, 4 + (x in (4, 11)) * -1, 5, "#2b2f36")
    t.hline(5, 2, 6, "#2b2f36"); t.hline(4, 3, 8, "#2b2f36")
    t.rect(2, 8, 4, 6, c); t.rect(10, 8, 4, 6, c)
    t.hline(2, 8, 4, shade(c, 1.3)); t.hline(10, 8, 4, shade(c, 1.3))
    return _o(t)


def speaker(c="#2b2f36"):
    t = Img(16, 16)
    t.rect(3, 1, 10, 14, c)
    t.ellipse(8, 10, 3.2, 3.2, "#6b7480")
    t.ellipse(8, 10, 1.5, 1.5, "#2b2f36")
    t.ellipse(8, 4, 1.6, 1.6, "#6b7480")
    return _o(t)


def smartwatch(c="#2b2f36"):
    t = Img(16, 16)
    t.rect(6, 1, 4, 14, "#e8433f")
    t.rect(4, 4, 8, 8, c)
    t.rect(5, 5, 6, 6, "#8fd0ff")
    t.hline(6, 8, 4, "#ffffff")
    return _o(t)


def camera_icon(c="#4a5260"):
    t = Img(16, 16)
    t.rect(1, 4, 14, 9, c)
    t.rect(4, 2, 4, 2, c)
    t.ellipse(8, 8.5, 3.2, 3.2, "#2b2f36")
    t.ellipse(8, 8.5, 1.8, 1.8, "#8fd0ff")
    t.rect(11, 5, 2, 1, "#f2c230")
    return _o(t)


def console(c="#f4f4f4"):
    t = Img(16, 16)
    t.rect(1, 5, 14, 7, c)
    t.rect(3, 6, 3, 5, "#3f6fd1"); t.rect(10, 6, 3, 5, "#e8433f")
    t.rect(7, 7, 2, 3, "#2b2f36")
    t.hline(1, 11, 14, shade(c, 0.75))
    return _o(t)


def keyboard():
    t = Img(16, 16)
    t.rect(1, 5, 14, 8, "#d9dce2")
    for y in (6, 8, 10):
        for x in range(2, 14, 2):
            t.px(x, y, "#6b7480"); t.px(x + 1, y, "#6b7480")
    t.hline(4, 12, 8, "#6b7480")
    return _o(t)


def mouse():
    t = Img(16, 16)
    t.ellipse(8, 9, 4, 5.5, "#d9dce2")
    t.vline(8, 4, 4, "#6b7480")
    t.hline(4, 7, 8, "#6b7480")
    return _o(t)


def charger():
    t = Img(16, 16)
    t.rect(4, 2, 8, 7, "#f4f4f4")
    t.rect(6, 0, 1, 2, "#9aa0aa"); t.rect(9, 0, 1, 2, "#9aa0aa")
    t.vline(8, 9, 3, "#2b2f36")
    t.rect(7, 12, 2, 3, "#2b2f36")
    return _o(t)


# ------------------------------------------------------------------ paper and books
def book(c, c2="#f4f1e6", thick=3):
    t = Img(16, 16)
    t.rect(3, 2, 10, 12, c)
    t.vline(3, 2, 12, shade(c, 0.7))
    t.rect(12, 3, 2, 10, c2)
    t.hline(5, 4, 6, c2); t.hline(5, 6, 4, c2)
    for i in range(thick - 1):
        t.hline(3, 13 - i, 10, shade(c, 0.8))
    return _o(t)


def comic():
    t = Img(16, 16)
    t.rect(3, 2, 10, 12, "#f2c230")
    t.rect(4, 3, 8, 5, "#4a8fd1")
    t.ellipse(8, 5.5, 2.5, 1.8, "#ffffff")
    t.rect(4, 9, 8, 4, "#e8433f")
    return _o(t)


def magazine_icon():
    t = Img(16, 16)
    t.rect(3, 1, 10, 14, "#f4f1e6")
    t.rect(4, 2, 8, 6, "#e8433f")
    t.hline(4, 10, 8, "#6b7480"); t.hline(4, 12, 6, "#6b7480")
    return _o(t)


def map_icon():
    t = Img(16, 16)
    t.rect(1, 3, 14, 10, "#f1e3b8")
    for x in (5, 10):
        t.vline(x, 3, 10, "#c9a56a")
    t.line(2, 11, 6, 6, "#e8433f"); t.line(6, 6, 9, 9, "#e8433f"); t.line(9, 9, 13, 5, "#e8433f")
    t.px(13, 5, "#2b2f36")
    return _o(t)


def calendar():
    t = Img(16, 16)
    t.rect(2, 2, 12, 13, "#f8f8fb")
    t.rect(2, 2, 12, 4, "#e8433f")
    for y in (8, 11):
        for x in (4, 7, 10):
            t.rect(x, y, 2, 2, "#6b7480")
    return _o(t)


def postcard():
    t = Img(16, 16)
    t.rect(1, 3, 14, 10, "#f8f8fb")
    t.rect(2, 4, 6, 8, "#8fd0ff")
    t.rect(2, 9, 6, 3, "#6cc26f")
    t.rect(11, 4, 3, 3, "#e8433f")
    t.hline(9, 9, 5, "#6b7480"); t.hline(9, 11, 5, "#6b7480")
    return _o(t)


def notebook_icon():
    t = Img(16, 16)
    t.rect(3, 1, 10, 14, "#3f9a8a")
    t.rect(4, 2, 1, 12, "#f4f4f4")
    for y in (3, 6, 9, 12):
        t.px(3, y, "#f4f4f4")
    t.rect(7, 4, 4, 3, "#f4f4f4")
    return _o(t)


def pen_icon(c="#3f6fd1"):
    t = Img(16, 16)
    t.line(3, 13, 12, 4, c); t.line(4, 13, 13, 4, c)
    t.line(2, 14, 4, 12, "#2b2f36")
    t.rect(12, 2, 2, 2, "#e8433f")
    return _o(t)


def pencil_icon():
    t = Img(16, 16)
    t.line(3, 13, 12, 4, "#f2c230"); t.line(4, 13, 13, 4, "#f2c230")
    t.line(2, 14, 4, 12, "#f1c9a0"); t.px(2, 14, "#2b2f36")
    t.rect(12, 2, 3, 3, "#f58fb4")
    return _o(t)


# ------------------------------------------------------------------ toys and sport
def bear(c="#c98f5d"):
    t = Img(16, 16)
    t.ellipse(4, 3, 2, 2, c); t.ellipse(12, 3, 2, 2, c)
    t.ellipse(8, 6, 5, 4.5, c)
    t.ellipse(8, 12, 4.5, 3.5, c)
    t.ellipse(8, 7, 2, 1.5, shade(c, 1.35))
    t.px(6, 5, "#2b2f36"); t.px(10, 5, "#2b2f36"); t.px(8, 7, "#2b2f36")
    return _o(t)


def doll():
    t = Img(16, 16)
    t.ellipse(8, 4, 3.5, 3.5, SKIN)
    t.rect(4, 2, 8, 3, "#f2c230")
    t.rect(6, 7, 4, 3, "#e8433f")
    for k in range(5):
        t.hline(5 - k // 2, 9 + k, 6 + (k // 2) * 2, "#e8433f")
    t.rect(6, 14, 1, 1, SKIN); t.rect(9, 14, 1, 1, SKIN)
    return _o(t)


def toy_car(c="#e8433f"):
    t = Img(16, 16)
    t.rect(2, 8, 12, 4, c)
    t.rect(5, 5, 6, 4, c)
    t.rect(6, 6, 4, 2, "#8fd0ff")
    for x in (4, 11):
        t.ellipse(x, 12.5, 2, 2, "#2b2f36")
    return _o(t)


def puzzle():
    t = Img(16, 16)
    t.rect(2, 2, 12, 12, "#4a8fd1")
    t.rect(8, 2, 6, 6, "#f2c230")
    t.rect(2, 8, 6, 6, "#e8433f")
    t.ellipse(8, 8, 1.6, 1.6, "#6cc26f")
    t.ellipse(14, 5, 1.2, 1.2, "#f2c230")
    return _o(t)


def kite():
    t = Img(16, 16)
    for k in range(7):
        t.hline(8 - k, 1 + k, 1 + k * 2, "#e8433f" if k % 2 else "#f2c230")
    for k in range(5):
        t.hline(8 - (4 - k), 8 + k, 1 + (4 - k) * 2, "#3f6fd1" if k % 2 else "#f2c230")
    t.vline(8, 1, 13, "#f4f4f4")
    t.line(8, 13, 11, 15, "#6b7480")
    return _o(t)


def robot():
    t = Img(16, 16)
    t.rect(4, 2, 8, 6, "#9aa0aa")
    t.rect(5, 4, 2, 2, "#8fd0ff"); t.rect(9, 4, 2, 2, "#8fd0ff")
    t.rect(5, 8, 6, 5, "#6b7480")
    t.rect(7, 0, 2, 2, "#e8433f")
    t.rect(2, 8, 2, 4, "#9aa0aa"); t.rect(12, 8, 2, 4, "#9aa0aa")
    t.rect(5, 13, 2, 2, "#9aa0aa"); t.rect(9, 13, 2, 2, "#9aa0aa")
    return _o(t)


def blocks():
    t = Img(16, 16)
    t.rect(1, 8, 6, 6, "#e8433f")
    t.rect(7, 8, 6, 6, "#4a8fd1")
    t.rect(4, 2, 6, 6, "#f2c230")
    for (x, y) in ((3, 10), (9, 10), (6, 4)):
        t.px(x, y, "#ffffff")
    return _o(t)


def ball(c="#f8f8fb", c2="#2b2f36", kind="soccer"):
    t = Img(16, 16)
    t.ellipse(8, 8, 6.5, 6.5, c)
    if kind == "soccer":
        t.rect(7, 6, 2, 3, c2)
        for (x, y) in ((3, 5), (12, 5), (4, 11), (11, 11)):
            t.px(x, y, c2); t.px(x + 1, y, c2)
    elif kind == "basket":
        t.vline(8, 2, 12, c2); t.hline(2, 8, 12, c2)
        t.line(3, 4, 6, 8, c2); t.line(12, 4, 9, 8, c2)
    else:
        t.line(3, 3, 13, 13, c2)
        t.ellipse(8, 8, 3, 6.2, c)
    t.px(5, 4, "#ffffff")
    return _o(t)


def board_game():
    t = Img(16, 16)
    t.rect(2, 3, 12, 10, "#f2c230")
    for y in range(4):
        for x in range(4):
            if (x + y) % 2 == 0:
                t.rect(3 + x * 2 + (x >= 2) * 1, 4 + y * 2, 2, 2, "#e8433f")
    t.ellipse(8, 8, 1.3, 1.3, "#3f6fd1")
    return _o(t)


def racket():
    t = Img(16, 16)
    t.ellipse(6.5, 6, 4.8, 5.4, "#e8433f")
    t.ellipse(6.5, 6, 3.2, 3.8, "#f4f4f4")
    t.vline(6, 3, 6, "#c9c9d0"); t.hline(4, 6, 5, "#c9c9d0")
    t.line(10, 11, 14, 15, "#6b4528"); t.line(9, 11, 13, 15, "#6b4528")
    return _o(t)


def helmet(c="#3f6fd1"):
    t = Img(16, 16)
    t.ellipse(8, 8, 6.5, 5.5, c)
    t.rect(1, 9, 14, 3, shade(c, 0.8))
    t.rect(4, 5, 3, 2, shade(c, 1.4))
    t.rect(7, 12, 3, 2, "#f4f4f4")
    return _o(t)


def skateboard():
    t = Img(16, 16)
    t.rect(1, 6, 14, 3, "#e8433f")
    t.px(1, 5, "#e8433f"); t.px(14, 5, "#e8433f")
    t.hline(3, 7, 10, "#f2c230")
    for x in (4, 11):
        t.ellipse(x + 0.5, 11, 1.7, 1.7, "#f4f4f4")
    return _o(t)


def swimsuit(c="#4a8fd1"):
    t = Img(16, 16)
    t.rect(4, 2, 2, 4, c); t.rect(10, 2, 2, 4, c)
    t.rect(4, 6, 8, 6, c)
    t.rect(2, 10, 12, 3, c)
    t.hline(4, 8, 8, "#f4f4f4")
    return _o(t)


def dumbbell():
    t = Img(16, 16)
    t.rect(5, 7, 6, 2, "#9aa0aa")
    t.rect(1, 4, 4, 8, "#3a3e46"); t.rect(11, 4, 4, 8, "#3a3e46")
    t.rect(0, 6, 1, 4, "#3a3e46"); t.rect(15, 6, 1, 4, "#3a3e46")
    return _o(t)


def tent():
    t = Img(16, 16)
    for k in range(10):
        t.hline(8 - k // 1 * 0 - (k + 1) // 2 * 1 + 0, 3 + k, 1 + (k + 1) // 1 - (k // 2), "#f28c28")
    t = Img(16, 16)
    for k in range(11):
        w = 1 + k * 1.3
        t.hline(int(8 - w / 2), 3 + k, int(w), "#f28c28" if k % 3 else "#e07018")
    t.rect(7, 9, 2, 5, "#5a3d25")
    t.vline(8, 1, 3, "#6b4528")
    return _o(t)


def bottle(c="#4a8fd1", cap="#f4f4f4", label=None):
    t = Img(16, 16)
    t.rect(5, 4, 6, 11, c)
    t.rect(6, 1, 4, 3, cap)
    t.hline(5, 4, 6, shade(c, 1.3))
    if label:
        t.rect(5, 8, 6, 4, label)
    t.vline(6, 5, 8, shade(c, 1.4))
    return _o(t)


def rope():
    t = Img(16, 16)
    t.ellipse(8, 7, 5.5, 5, (0, 0, 0, 0))
    for k in range(16):
        import math
        a = k / 16 * 2 * math.pi
        t.px(int(8 + 5.5 * math.cos(a)), int(7 + 5 * math.sin(a)), "#f28c28")
    t.rect(2, 11, 3, 4, "#3f6fd1"); t.rect(11, 11, 3, 4, "#3f6fd1")
    return _o(t)


# ------------------------------------------------------------------ pets
def bone():
    t = Img(16, 16)
    t.line(4, 11, 11, 4, "#f4f1e6"); t.line(5, 11, 12, 4, "#f4f1e6")
    for (x, y) in ((3, 10), (4, 12), (11, 3), (12, 5)):
        t.ellipse(x + 0.5, y + 0.5, 1.8, 1.8, "#f4f1e6")
    return _o(t)


def petfood(c="#e8433f", animal="dog"):
    t = Img(16, 16)
    t.rect(3, 3, 10, 12, c)
    t.rect(3, 3, 10, 2, shade(c, 1.3))
    t.ellipse(8, 9, 3, 2.6, "#f1c9a0" if animal == "dog" else "#d9a373")
    t.px(6, 6, "#f1c9a0"); t.px(10, 6, "#f1c9a0")
    return _o(t)


def leash():
    t = Img(16, 16)
    t.ellipse(8, 8, 5.5, 5, (0, 0, 0, 0))
    import math
    for k in range(24):
        a = k / 24 * 2 * math.pi
        t.px(int(8 + 5.5 * math.cos(a)), int(8 + 5 * math.sin(a)), "#e8433f")
    t.rect(7, 1, 3, 3, "#9aa0aa")
    t.rect(10, 12, 4, 2, "#e8433f")
    return _o(t)


def collar(c="#e8433f"):
    t = Img(16, 16)
    t.rect(2, 6, 12, 4, c)
    t.hline(2, 6, 12, shade(c, 1.3))
    t.ellipse(8, 12, 2.2, 2.2, "#f2c230")
    t.px(8, 12, "#c99a1f")
    return _o(t)


def pet_bed(c="#4a8fd1"):
    t = Img(16, 16)
    t.ellipse(8, 10, 7, 4.5, c)
    t.ellipse(8, 9, 4.8, 2.8, "#f4f1e6")
    return _o(t)


def cage():
    t = Img(16, 16)
    t.hline(2, 3, 12, "#f2c230"); t.rect(7, 1, 2, 2, "#f2c230")
    for x in range(3, 14, 2):
        t.vline(x, 3, 10, "#c9a21f")
    t.rect(2, 12, 12, 2, "#f2c230")
    t.ellipse(8, 9, 2, 1.6, "#4a8fd1")
    return _o(t)


def fishfood():
    t = Img(16, 16)
    t.rect(4, 5, 8, 10, "#3aa89a")
    t.rect(3, 3, 10, 3, "#f4f4f4")
    t.ellipse(8, 10, 2.6, 1.6, "#f28c28")
    t.px(11, 10, "#f28c28")
    return _o(t)


def cattoy():
    t = Img(16, 16)
    t.ellipse(5, 10, 3.5, 3.5, "#e8433f")
    t.line(7, 8, 13, 2, "#c9a56a")
    for (x, y) in ((13, 2), (14, 3), (12, 1)):
        t.px(x, y, "#f2c230")
    t.px(4, 9, "#f58a82")
    return _o(t)


# ------------------------------------------------------------------ care
def toothbrush():
    t = Img(16, 16)
    t.line(3, 13, 11, 5, "#4a8fd1"); t.line(4, 13, 12, 5, "#4a8fd1")
    t.rect(11, 2, 4, 4, "#f4f4f4")
    for x in (11, 13):
        t.vline(x, 1, 2, "#6cc26f")
    return _o(t)


def tube(c="#e8433f"):
    t = Img(16, 16)
    t.rect(3, 5, 10, 6, "#f4f4f4")
    t.rect(3, 5, 10, 2, c)
    t.rect(13, 6, 2, 4, "#9aa0aa")
    t.hline(3, 10, 10, shade("#f4f4f4", 0.8))
    return _o(t)


def soap(c="#f58fb4"):
    t = Img(16, 16)
    t.rect(3, 6, 10, 7, c)
    t.hline(3, 6, 10, shade(c, 1.35))
    t.ellipse(12, 4, 2, 2, "#cfeaff"); t.ellipse(14, 2, 1, 1, "#cfeaff")
    return _o(t)


def towel(c="#4a8fd1"):
    t = Img(16, 16)
    t.rect(3, 2, 10, 12, c)
    t.rect(3, 6, 10, 2, "#f4f4f4")
    for x in range(3, 13, 2):
        t.px(x, 14, shade(c, 0.8))
    return _o(t)


def bandage():
    t = Img(16, 16)
    t.line(3, 12, 12, 3, "#f1c9a0"); t.line(4, 12, 13, 3, "#f1c9a0"); t.line(3, 13, 12, 4, "#f1c9a0")
    t.rect(6, 6, 4, 4, "#e6c8a0")
    return _o(t)


def comb():
    t = Img(16, 16)
    t.rect(2, 4, 12, 4, "#e8433f")
    for x in range(2, 14, 2):
        t.vline(x, 8, 4, "#e8433f")
    return _o(t)


def perfume():
    t = Img(16, 16)
    t.rect(4, 6, 8, 8, "#f58fb4")
    t.rect(6, 3, 4, 3, "#f2c230")
    t.rect(7, 1, 2, 2, "#2b2f36")
    t.vline(5, 7, 6, "#ffd0e0")
    return _o(t)


def medicine():
    t = Img(16, 16)
    t.rect(5, 6, 6, 9, "#f4f4f4")
    t.rect(5, 3, 6, 3, "#e8433f")
    t.rect(6, 8, 4, 1, "#e8433f"); t.rect(7, 7, 2, 3, "#e8433f")
    return _o(t)


# ------------------------------------------------------------------ jewellery
def ring_icon():
    t = Img(16, 16)
    t.ellipse(8, 10, 4.5, 4.5, "#f2c230")
    t.ellipse(8, 10, 2.5, 2.5, (0, 0, 0, 0))
    for y in range(8, 13):
        for x in range(6, 11):
            if ((x + 0.5 - 8) ** 2 + (y + 0.5 - 10) ** 2) <= 5.5:
                t.px(x, y, (0, 0, 0, 0))
    t.rect(6, 2, 4, 4, "#8fd0ff")
    t.px(7, 3, "#ffffff")
    return _o(t)


def necklace():
    t = Img(16, 16)
    for k in range(8):
        t.px(2 + k, 2 + k // 2 * 1 + (k // 4), "#f2c230"); t.px(13 - k, 2 + k // 2 + (k // 4), "#f2c230")
    t.ellipse(8, 11, 2.2, 2.6, "#e8433f")
    t.px(7, 10, "#ff9a9a")
    return _o(t)


def earrings():
    t = Img(16, 16)
    for ox in (3, 10):
        t.rect(ox + 1, 1, 1, 3, "#f2c230")
        t.ellipse(ox + 1.5, 7, 2.2, 3, "#4a8fd1")
        t.px(ox + 1, 6, "#cfeaff")
        t.ellipse(ox + 1.5, 12, 1.4, 1.4, "#f2c230")
    return _o(t)


def bracelet():
    t = Img(16, 16)
    t.ellipse(8, 8, 6.2, 5.2, "#f2c230")
    for y in range(4, 13):
        for x in range(4, 13):
            if ((x + 0.5 - 8) ** 2 / 3.8 ** 2 + (y + 0.5 - 8) ** 2 / 2.8 ** 2) <= 1:
                t.px(x, y, (0, 0, 0, 0))
    for (x, y) in ((8, 3), (3, 8), (12, 8)):
        t.px(x, y, "#e8433f")
    return _o(t)


def watch_icon():
    t = Img(16, 16)
    t.rect(6, 1, 4, 14, "#6b4528")
    t.ellipse(8, 8, 4.5, 4.5, "#f2c230")
    t.ellipse(8, 8, 3.3, 3.3, "#f8f8fb")
    t.vline(8, 6, 3, "#2b2f36"); t.hline(8, 8, 2, "#2b2f36")
    return _o(t)


# ------------------------------------------------------------------ home
def plate(c="#f8f8fb"):
    t = Img(16, 16)
    t.ellipse(8, 8, 7, 5.5, c)
    t.ellipse(8, 8, 4.5, 3.4, shade(c, 0.9))
    t.px(4, 6, "#ffffff")
    return _o(t)


def bowl(c="#4a8fd1", food=None):
    t = Img(16, 16)
    t.ellipse(8, 7, 7, 3, shade(c, 1.2))
    for k in range(6):
        t.hline(2 + k // 2, 7 + k, 12 - (k // 2) * 2, c if k else shade(c, 1.2))
    t.rect(5, 13, 6, 1, shade(c, 0.7))
    if food:
        t.ellipse(8, 6.5, 6, 2.2, food)
    return _o(t)


def fork():
    t = Img(16, 16)
    for x in (5, 7, 9, 11):
        t.vline(x, 1, 5, "#c9c9d0")
    t.rect(5, 5, 7, 2, "#c9c9d0")
    t.vline(8, 7, 8, "#c9c9d0"); t.vline(9, 7, 8, "#9aa0aa")
    return _o(t)


def knife():
    t = Img(16, 16)
    t.rect(6, 1, 3, 9, "#d9dce2")
    t.vline(8, 1, 9, "#9aa0aa")
    t.rect(6, 10, 3, 5, "#6b4528")
    return _o(t)


def spoon():
    t = Img(16, 16)
    t.ellipse(8, 4, 3, 3.6, "#d9dce2")
    t.rect(7, 7, 2, 8, "#d9dce2")
    t.vline(8, 7, 8, "#9aa0aa")
    return _o(t)


def pan():
    t = Img(16, 16)
    t.ellipse(7, 8, 6, 5, "#3a3e46")
    t.ellipse(7, 8, 4.5, 3.6, "#555b66")
    t.rect(11, 7, 5, 2, "#6b4528")
    return _o(t)


def pot():
    t = Img(16, 16)
    t.rect(3, 5, 10, 8, "#9aa0aa")
    t.rect(2, 4, 12, 2, "#c9c9d0")
    t.rect(0, 7, 3, 2, "#3a3e46"); t.rect(13, 7, 3, 2, "#3a3e46")
    t.rect(7, 2, 2, 2, "#3a3e46")
    t.hline(3, 12, 10, "#6b7480")
    return _o(t)


def pillow(c="#8e6bbf"):
    t = Img(16, 16)
    t.rect(2, 4, 12, 9, c)
    t.px(2, 4, (0, 0, 0, 0)); t.px(13, 4, (0, 0, 0, 0)); t.px(2, 12, (0, 0, 0, 0)); t.px(13, 12, (0, 0, 0, 0))
    t.hline(3, 5, 10, shade(c, 1.3))
    t.hline(3, 11, 10, shade(c, 0.75))
    return _o(t)


def blanket(c="#e8433f"):
    t = Img(16, 16)
    t.rect(2, 3, 12, 11, c)
    for y in (6, 9, 12):
        t.hline(2, y, 12, shade(c, 1.35))
    for x in (5, 9):
        t.vline(x, 3, 11, shade(c, 0.8))
    return _o(t)


def candle():
    t = Img(16, 16)
    t.rect(5, 6, 6, 8, "#f6efe0")
    t.rect(5, 6, 6, 2, "#e8d9b8")
    t.vline(8, 3, 3, "#2b2f36")
    t.ellipse(8, 2.5, 1.4, 2, "#f2c230")
    return _o(t)


def vase(c="#4a8fd1"):
    t = Img(16, 16)
    t.rect(6, 4, 4, 2, c)
    t.ellipse(8, 10, 4.5, 4.5, c)
    t.px(5, 9, shade(c, 1.5))
    t.vline(8, 0, 4, "#3f9a4a")
    t.ellipse(8, 1.5, 1.6, 1.6, "#e8433f")
    return _o(t)


def cup_icon(c="#f8f8fb", drink="#6b4528"):
    t = Img(16, 16)
    t.rect(3, 4, 8, 9, c)
    t.rect(4, 4, 6, 2, drink)
    t.rect(11, 6, 3, 4, c)
    t.rect(12, 7, 1, 2, (0, 0, 0, 0))
    t.hline(3, 12, 8, shade(c, 0.8))
    return _o(t)


# ------------------------------------------------------------------ gifts and accessories
def giftbox(c="#e8433f"):
    t = Img(16, 16)
    t.rect(2, 6, 12, 8, c)
    t.rect(1, 4, 14, 3, shade(c, 1.2))
    t.vline(7, 4, 10, "#f2c230"); t.vline(8, 4, 10, "#f2c230")
    t.ellipse(5, 3, 2, 1.5, "#f2c230"); t.ellipse(11, 3, 2, 1.5, "#f2c230")
    return _o(t)


def card(c="#f58fb4"):
    t = Img(16, 16)
    t.rect(3, 2, 10, 12, c)
    t.rect(4, 3, 8, 10, "#f8f8fb")
    t.ellipse(8, 7, 2.4, 2.2, "#e8433f")
    t.hline(5, 11, 6, c)
    return _o(t)


def balloon(c="#e8433f"):
    t = Img(16, 16)
    t.ellipse(8, 6, 4.6, 5.2, c)
    t.px(6, 4, "#ffffff"); t.px(6, 5, "#ffffff")
    t.rect(7, 11, 2, 1, shade(c, 0.8))
    t.line(8, 12, 7, 15, "#c9c9d0")
    return _o(t)


def chocolate():
    t = Img(16, 16)
    t.rect(2, 4, 12, 9, "#6b4528")
    for x in (5, 8, 11):
        t.vline(x, 4, 9, "#4a2f1a")
    for y in (7, 10):
        t.hline(2, y, 12, "#4a2f1a")
    t.rect(2, 4, 4, 1, "#8a5c36")
    t.rect(1, 12, 14, 2, "#f2c230")
    return _o(t)


def bouquet():
    t = Img(16, 16)
    for (x, y, c) in ((5, 3, "#e8433f"), (9, 2, "#f2c230"), (12, 5, "#f58fb4"), (7, 6, "#f8f8fb"), (3, 6, "#8e6bbf")):
        t.ellipse(x + 0.5, y + 0.5, 2.2, 2.2, c)
        t.px(x, y, "#f2c230")
    for k in range(7):
        t.hline(5 + k // 2, 8 + k, 7 - k, "#f4f1e6")
    t.rect(7, 12, 2, 3, "#3f9a4a")
    return _o(t)


def souvenir():
    t = Img(16, 16)
    t.rect(4, 8, 8, 6, "#9aa0aa")
    t.rect(6, 3, 4, 5, "#c9c9d0")
    t.rect(7, 1, 2, 2, "#e8433f")
    t.rect(5, 12, 6, 1, "#6b7480")
    return _o(t)


def handbag(c="#b0702a"):
    t = Img(16, 16)
    t.rect(2, 6, 12, 8, c)
    t.hline(2, 6, 12, shade(c, 1.3))
    for x in (5, 10):
        t.vline(x, 2, 4, shade(c, 0.7))
    t.hline(5, 2, 6, shade(c, 0.7))
    t.rect(7, 8, 2, 2, "#f2c230")
    return _o(t)


def wallet(c="#6b4528"):
    t = Img(16, 16)
    t.rect(2, 4, 12, 9, c)
    t.rect(10, 7, 4, 3, shade(c, 1.4))
    t.px(11, 8, "#f2c230")
    t.hline(2, 4, 12, shade(c, 1.3))
    return _o(t)


def sunglasses():
    t = Img(16, 16)
    t.rect(2, 6, 5, 4, "#2b2f36"); t.rect(9, 6, 5, 4, "#2b2f36")
    t.hline(7, 7, 2, "#2b2f36")
    t.px(3, 7, "#6b7480"); t.px(10, 7, "#6b7480")
    t.px(1, 6, "#2b2f36"); t.px(14, 6, "#2b2f36")
    return _o(t)


def glasses():
    t = Img(16, 16)
    for ox in (2, 9):
        t.ellipse(ox + 2.5, 8, 3, 3, "#2b2f36")
        t.ellipse(ox + 2.5, 8, 2, 2, "#cfeaff")
    t.hline(7, 7, 2, "#2b2f36")
    return _o(t)


def backpack_icon(c="#3f6fd1"):
    t = Img(16, 16)
    t.rect(3, 3, 10, 12, c)
    t.rect(4, 1, 8, 3, shade(c, 0.8))
    t.rect(5, 9, 6, 4, shade(c, 1.25))
    t.hline(5, 9, 6, shade(c, 0.7))
    t.rect(7, 5, 2, 2, "#f2c230")
    return _o(t)


def belt(c="#6b4528"):
    t = Img(16, 16)
    t.rect(1, 6, 14, 4, c)
    t.rect(6, 5, 4, 6, "#f2c230")
    t.rect(7, 6, 2, 4, c)
    t.hline(1, 6, 14, shade(c, 1.3))
    return _o(t)


# ------------------------------------------------------------------ food
def pizza_slice():
    t = Img(16, 16)
    for k in range(12):
        t.hline(2 + k // 2, 2 + k, 12 - k, "#f2c230")
    t.rect(2, 2, 12, 3, "#d89a4a")
    t.hline(2, 2, 12, "#e9b866")
    for (x, y) in ((6, 5), (9, 7), (7, 9)):
        t.ellipse(x + 0.5, y + 0.5, 1.4, 1.4, "#e8433f")
    return _o(t)


def burger_icon():
    t = Img(16, 16)
    t.ellipse(8, 5, 6, 3.2, "#d89a4a")
    t.hline(4, 4, 2, "#f6efe0"); t.hline(9, 3, 2, "#f6efe0")
    t.rect(2, 7, 12, 2, "#6cc26f")
    t.rect(2, 9, 12, 2, "#6b4528")
    t.rect(2, 8, 12, 1, "#f5c842")
    t.ellipse(8, 12.5, 6, 2.2, "#d89a4a")
    return _o(t)


def fries():
    t = Img(16, 16)
    for x in range(3, 13, 2):
        t.rect(x, 2 + (x % 3), 2, 7, "#f5c842")
    t.rect(3, 8, 10, 7, "#e8433f")
    t.hline(3, 8, 10, "#f2c230")
    return _o(t)


def hotdog():
    t = Img(16, 16)
    t.rect(1, 7, 14, 6, "#e9b866")
    t.rect(1, 6, 14, 3, "#e8433f") if False else None
    t.rect(1, 6, 14, 3, "#c0392b")
    t.hline(2, 7, 12, "#f2c230")
    t.rect(1, 9, 14, 4, "#e9b866")
    return _o(t)


def nugget():
    t = Img(16, 16)
    for (x, y) in ((3, 4), (8, 6), (5, 9), (10, 10)):
        t.ellipse(x + 2, y + 2, 3, 2.5, "#d89a4a")
        t.px(x + 1, y + 1, "#f0c070")
    return _o(t)


def shake(c="#f6c6d8"):
    t = Img(16, 16)
    for k in range(10):
        t.hline(3 + k // 5, 4 + k, 10 - k // 5 * 2, "#f8f8fb")
    t.rect(3, 4, 10, 4, c)
    t.ellipse(8, 3.5, 4.5, 2, "#f8f8fb")
    t.ellipse(8, 2, 1.6, 1.6, "#e8433f")
    t.line(10, 0, 12, 4, "#e8433f")
    return _o(t)


def can(c="#e8433f"):
    t = Img(16, 16)
    t.rect(4, 2, 8, 12, c)
    t.hline(4, 2, 8, "#c9c9d0"); t.hline(4, 13, 8, "#c9c9d0")
    t.rect(5, 6, 6, 3, "#f8f8fb")
    t.vline(5, 3, 9, shade(c, 1.4))
    return _o(t)


def taco_icon():
    t = Img(16, 16)
    t.ellipse(8, 9, 7, 5.5, "#e9b866")
    t.rect(0, 9, 16, 7, (0, 0, 0, 0))
    t.rect(2, 5, 12, 2, "#6cc26f")
    t.rect(4, 7, 8, 2, "#e8433f")
    t.hline(3, 9, 10, "#d89a4a")
    return _o(t)


def burrito():
    t = Img(16, 16)
    t.rect(2, 5, 12, 7, "#e9b866")
    t.ellipse(2, 8.5, 1.5, 3.5, "#e9b866")
    t.ellipse(14, 8.5, 1.5, 3.5, "#e9b866")
    t.rect(11, 5, 3, 7, "#6cc26f")
    t.hline(2, 5, 12, "#f6d890")
    t.vline(10, 5, 7, "#d89a4a")
    return _o(t)


def nachos():
    t = Img(16, 16)
    for (x, y, r) in ((3, 8, 0), (7, 5, 1), (10, 8, 0), (5, 11, 1), (9, 11, 0)):
        for k in range(5):
            t.hline(x + (k if r else 4 - k) // 2 - 1, y + k - 3, 5 - (k if k < 3 else 4 - k) * 0, "#f2c230")
    t.rect(6, 7, 4, 3, "#f5c842")
    t.ellipse(8, 8, 2, 1.5, "#e8433f")
    t.px(6, 9, "#6cc26f")
    return _o(t)


def quesadilla():
    t = Img(16, 16)
    t.ellipse(8, 9, 7, 5, "#e9b866")
    t.rect(0, 9, 16, 7, (0, 0, 0, 0))
    t.hline(2, 9, 12, "#f5c842")
    t.line(4, 6, 8, 9, "#c98a3a"); t.line(8, 4, 12, 7, "#c98a3a")
    return _o(t)


def churro():
    t = Img(16, 16)
    t.line(3, 12, 12, 3, "#d89a4a"); t.line(4, 12, 13, 3, "#d89a4a"); t.line(3, 13, 12, 4, "#e9b866")
    t.line(2, 10, 10, 2, "#d89a4a")
    for (x, y) in ((6, 8), (9, 5), (4, 10)):
        t.px(x, y, "#f4f1e6")
    t.rect(11, 11, 4, 4, "#6b4528")
    return _o(t)


def sushi_icon():
    t = Img(16, 16)
    t.ellipse(8, 9, 6.5, 3.8, "#f8f8fb")
    t.ellipse(8, 7, 6, 3, "#f28c28")
    t.hline(4, 7, 8, "#f8a85a")
    t.rect(7, 4, 2, 7, "#1f3a2a")
    return _o(t)


def sushi_roll():
    return sushi_icon()


def miso():
    return bowl("#c0392b", "#d9a55a")


def tempura():
    t = Img(16, 16)
    for (x, y) in ((2, 7), (6, 4), (9, 9)):
        t.ellipse(x + 3, y + 2.5, 3.6, 2.6, "#e9b866")
        t.hline(x + 1, y + 1, 4, "#f6d890")
    t.rect(11, 3, 3, 3, "#e8433f")
    return _o(t)


def onigiri():
    t = Img(16, 16)
    for k in range(10):
        t.hline(8 - k // 1 // 1 // 2 - 1, 3 + k, 3 + k - (k // 2), "#f8f8fb")
    t = Img(16, 16)
    for k in range(10):
        w = 3 + k
        t.hline(8 - w // 2, 3 + k, w, "#f8f8fb")
    t.rect(5, 9, 6, 5, "#1f3a2a")
    return _o(t)


def cup_tea(c="#9bd08a"):
    t = cup_icon("#f8f8fb", c)
    return t


def noodle_bowl():
    t = bowl("#c0392b", "#f5c842")
    t.line(5, 6, 9, 3, "#c9a56a"); t.line(6, 6, 10, 3, "#c9a56a")
    return _o(t.outline(OUT)) if False else t


def rice_bowl():
    return bowl("#4a8fd1", "#f8f8fb")


def friedrice():
    return bowl("#c9a56a", "#f2c230")


def dumpling():
    t = Img(16, 16)
    for (x, y) in ((2, 8), (8, 8), (5, 3)):
        t.ellipse(x + 3.5, y + 2.5, 4, 3, "#f6efe0")
        t.hline(x + 1, y + 1, 5, "#ffffff")
        for i in range(3):
            t.px(x + 2 + i, y, "#d9cfb8")
    return _o(t)


def springroll():
    t = Img(16, 16)
    t.line(2, 12, 12, 3, "#d89a4a"); t.line(3, 12, 13, 3, "#d89a4a"); t.line(2, 13, 12, 4, "#e9b866")
    t.rect(11, 9, 3, 5, "#e8433f")
    return _o(t)


def shawarma_icon():
    t = Img(16, 16)
    for k in range(11):
        t.hline(5 - k // 5, 4 + k, 5 + k // 2, "#f6efe0")
    t.rect(4, 2, 5, 3, "#6cc26f")
    t.rect(5, 5, 4, 2, "#e8433f")
    t.rect(4, 12, 7, 3, "#f6efe0")
    return _o(t)


def falafel():
    t = Img(16, 16)
    t.ellipse(8, 10, 7, 4.5, "#e9c88a")
    t.rect(0, 10, 16, 6, (0, 0, 0, 0))
    for (x, y) in ((4, 5), (8, 4), (11, 6)):
        t.ellipse(x + 0.5, y + 1.5, 2.4, 2.4, "#8a5c36")
        t.px(x - 1, y, "#b0804e")
    t.rect(5, 7, 3, 2, "#6cc26f"); t.px(9, 8, "#e8433f")
    return _o(t)


def hummus():
    t = bowl("#f8f8fb", "#e9c88a")
    t.px(8, 5, "#6b4528")
    return t


def kebab_icon():
    t = Img(16, 16)
    t.line(1, 14, 14, 1, "#c9c9d0")
    for (x, y, c) in ((4, 11, "#8a5c36"), (6, 9, "#e8433f"), (8, 7, "#8a5c36"), (10, 5, "#6cc26f"), (12, 3, "#8a5c36")):
        t.rect(x - 1, y - 1, 3, 3, c)
    return _o(t)


def baklava():
    t = Img(16, 16)
    for k in range(7):
        t.hline(8 - k - 1 + 2, 4 + k, 12 - 2 * k + 2, "#e0a838" if k % 2 else "#c9892a")
    t.rect(5, 11, 6, 3, "#e0a838")
    t.rect(7, 5, 2, 2, "#6cc26f")
    return _o(t)


def borscht():
    t = bowl("#f8f8fb", "#c0392b")
    t.ellipse(8, 6.5, 2, 1, "#f8f8fb")
    return t


def pelmeni_icon():
    return dumpling()


def blini():
    t = Img(16, 16)
    for k, y in enumerate((10, 7, 4)):
        t.ellipse(8, y + 1.5, 6.5, 2.6, "#e9b866" if k % 2 else "#d89a4a")
    t.ellipse(8, 3, 2, 1.4, "#e8433f")
    return _o(t)


def pirozhok():
    t = Img(16, 16)
    t.ellipse(8, 9, 7, 4.5, "#d89a4a")
    t.ellipse(8, 8, 5.5, 3, "#e9b866")
    for x in (4, 8, 11):
        t.px(x, 6, "#b87a30")
    return _o(t)


def kvass_icon():
    t = Img(16, 16)
    t.rect(4, 3, 8, 11, "#f8f8fb")
    t.rect(4, 5, 8, 9, "#8a4a1a")
    t.rect(11, 5, 3, 5, "#f8f8fb")
    t.rect(12, 6, 1, 3, (0, 0, 0, 0))
    t.hline(4, 3, 8, "#f8f8fb")
    return _o(t)


def donut():
    t = Img(16, 16)
    t.ellipse(8, 8, 6.5, 6, "#d89a4a")
    t.ellipse(8, 7.5, 6, 5.2, "#f58fb4")
    for y in range(6, 11):
        for x in range(6, 11):
            if ((x + 0.5 - 8) ** 2 + (y + 0.5 - 8) ** 2) <= 2.6:
                t.px(x, y, (0, 0, 0, 0))
    for (x, y) in ((4, 6), (11, 5), (5, 11), (11, 10)):
        t.px(x, y, "#f4f4f4")
    return _o(t)


def cookie():
    t = Img(16, 16)
    t.ellipse(8, 8, 6.5, 6.5, "#d9a55a")
    for (x, y) in ((5, 5), (10, 6), (7, 10), (11, 11), (4, 9)):
        t.rect(x, y, 2, 2, "#4a2f1a")
    return _o(t)


def cupcake():
    t = Img(16, 16)
    t.rect(4, 9, 8, 6, "#e8433f")
    for x in range(4, 12, 2):
        t.vline(x, 9, 6, "#c0392b")
    t.ellipse(8, 7, 5.5, 3.5, "#f6c6d8")
    t.ellipse(8, 4.5, 3.6, 2.6, "#f6c6d8")
    t.ellipse(8, 2, 1.3, 1.3, "#e8433f")
    return _o(t)


def croissant():
    t = Img(16, 16)
    t.ellipse(8, 9, 7, 4, "#d89a4a")
    for x in (4, 7, 10):
        t.vline(x, 6, 6, "#b87a30")
    t.ellipse(8, 8, 4.5, 2, "#e9b866")
    return _o(t)


def juice_glass(c="#f28c28"):
    t = Img(16, 16)
    t.rect(4, 3, 8, 11, "#e6f2fa")
    t.rect(5, 5, 6, 8, c)
    t.line(10, 0, 8, 6, "#e8433f")
    t.ellipse(12, 4, 2, 2, "#f28c28") if c != "#f28c28" else None
    return _o(t)


def lemonade():
    t = juice_glass("#f5e050")
    return t


def smoothie():
    t = juice_glass("#d86aa0")
    return t


def icecream():
    t = Img(16, 16)
    for k in range(6):
        t.hline(5 + k // 2, 8 + k, 6 - k, "#d89a4a")
    t.ellipse(8, 6, 4, 3.5, "#f6c6d8")
    t.ellipse(8, 3.5, 2.6, 2, "#f8f8fb")
    t.px(7, 3, "#e8433f")
    return _o(t)


def coffee_icon():
    return cup_icon("#f8f8fb", "#6b4528")


def pasta_icon():
    t = bowl("#f8f8fb", "#f5c842")
    t.ellipse(8, 5, 3, 1.4, "#e8433f")
    return t


def lasagna():
    t = Img(16, 16)
    t.rect(2, 4, 12, 9, "#f2c230")
    for y, c in ((5, "#e8433f"), (7, "#f8f0c8"), (9, "#e8433f"), (11, "#f8f0c8")):
        t.hline(2, y, 12, c); t.hline(2, y + 1, 12, c)
    t.hline(2, 4, 12, "#6cc26f")
    return _o(t)


def garlic_bread():
    t = Img(16, 16)
    t.ellipse(8, 9, 7, 4, "#d89a4a")
    for x in (4, 7, 10):
        t.line(x, 7, x + 1, 11, "#f5e050")
    return _o(t)


def salad_icon():
    t = bowl("#f8f8fb", "#6cc26f")
    t.px(6, 5, "#e8433f"); t.px(10, 6, "#e8433f"); t.px(8, 4, "#f5e050")
    return t


def tiramisu():
    t = Img(16, 16)
    t.rect(2, 5, 12, 8, "#e9d8a8")
    t.hline(2, 8, 12, "#6b4528"); t.hline(2, 11, 12, "#6b4528")
    t.hline(2, 5, 12, "#4a2f1a")
    return _o(t)


def sandwich_icon():
    return garlic_bread()


def pizza_whole():
    t = Img(16, 16)
    t.ellipse(8, 8, 6.8, 6.8, "#d89a4a")
    t.ellipse(8, 8, 5.6, 5.6, "#f2c230")
    for (x, y) in ((5, 5), (10, 6), (7, 10), (11, 10), (6, 8)):
        t.ellipse(x + 0.5, y + 0.5, 1.3, 1.3, "#e8433f")
    return _o(t)


def greentea():
    return cup_icon("#f8f8fb", "#7fc06a")


# ------------------------------------------------------------------ the table
def icons():
    s = {}

    def add(name, img):
        s["i_" + name] = img

    add("t_shirt", tee("#4a8fd1", "#f4f4f4"))
    add("shirt", shirt_buttons("#f8f8fb", "#bcd4ea"))
    add("pants", trousers("#3b4a6b"))
    add("jeans", trousers("#4a72b8"))
    add("shorts", trousers("#c9a56a", True))
    add("dress", dress_icon("#e8433f"))
    add("skirt", skirt("#8e6bbf"))
    add("jacket", jacket("#6b4528"))
    add("coat", jacket("#3a3e46", "#9aa0aa"))
    add("sweater", tee("#e07a3a", "#f4f4f4"))
    add("gloves", gloves("#d8527e"))
    add("socks", socks("#4a8fd1"))
    add("scarf", scarf("#e8433f", "#f8f8fb"))
    add("hat", hat_icon("#3f9a8a"))
    add("tie", tie("#3f6fd1", "#f2c230"))
    add("sneakers", sneaker("#e8433f"))
    add("boots", boot("#8a5c36"))
    add("sandals", sandal("#f28c28"))
    add("high_heels", heel("#d8527e"))
    add("slippers", slipper("#8e6bbf"))
    add("shoes", sneaker("#3f6fd1"))
    add("phone", phone())
    add("laptop", laptop())
    add("tablet", tablet())
    add("headphones", headphones())
    add("speaker", speaker())
    add("smartwatch", smartwatch())
    add("camera", camera_icon())
    add("game_console", console())
    add("keyboard", keyboard())
    add("computer_mouse", mouse())
    add("charger", charger())
    add("book", book("#3f6fd1"))
    add("dictionary", book("#8e3a3a", thick=5))
    add("comic", comic())
    add("magazine", magazine_icon())
    add("map", map_icon())
    add("calendar", calendar())
    add("postcard", postcard())
    add("notebook", notebook_icon())
    add("pen", pen_icon())
    add("pencil", pencil_icon())
    add("teddy_bear", bear())
    add("doll", doll())
    add("toy_car", toy_car())
    add("puzzle", puzzle())
    add("kite", kite())
    add("toy_robot", robot())
    add("blocks", blocks())
    add("ball", ball("#e8433f", "#f8f8fb", "tennis"))
    add("board_game", board_game())
    add("soccer_ball", ball("#f8f8fb", "#2b2f36", "soccer"))
    add("basketball_ball", ball("#e07a3a", "#2b2f36", "basket"))
    add("tennis_racket", racket())
    add("helmet", helmet())
    add("skateboard", skateboard())
    add("swimsuit", swimsuit())
    add("dumbbell", dumbbell())
    add("tent", tent())
    add("water_bottle", bottle("#3aa89a", "#2b2f36", "#f8f8fb"))
    add("jump_rope", rope())
    add("dog_food", petfood("#c0392b", "dog"))
    add("cat_food", petfood("#3f6fd1", "cat"))
    add("bone", bone())
    add("leash", leash())
    add("collar", collar())
    add("pet_bed", pet_bed())
    add("bird_cage", cage())
    add("fish_food", fishfood())
    add("cat_toy", cattoy())
    add("toothbrush", toothbrush())
    add("toothpaste", tube())
    add("soap", soap())
    add("shampoo", bottle("#8e6bbf", "#f4f4f4", "#f8f8fb"))
    add("towel", towel())
    add("bandage", bandage())
    add("sunscreen", bottle("#f2c230", "#e8433f", "#f8f8fb"))
    add("comb", comb())
    add("perfume", perfume())
    add("medicine", medicine())
    add("ring", ring_icon())
    add("necklace", necklace())
    add("earrings", earrings())
    add("bracelet", bracelet())
    add("watch", watch_icon())
    add("plate", plate())
    add("bowl", bowl("#4a8fd1"))
    add("fork", fork())
    add("knife", knife())
    add("spoon", spoon())
    add("frying_pan", pan())
    add("pot", pot())
    add("pillow", pillow())
    add("blanket", blanket())
    add("candle", candle())
    add("vase", vase())
    add("cup", cup_icon("#f8f8fb", "#f8f8fb"))
    add("gift", giftbox())
    add("greeting_card", card())
    add("balloon", balloon())
    add("chocolate", chocolate())
    add("bouquet", bouquet())
    add("souvenir", souvenir())
    add("handbag", handbag())
    add("wallet", wallet())
    add("umbrella", umbrella("#3f6fd1"))
    add("sunglasses", sunglasses())
    add("glasses", glasses())
    add("backpack", backpack_icon())
    add("belt", belt())
    add("pizza", pizza_whole())
    add("pasta", pasta_icon())
    add("lasagna", lasagna())
    add("garlic_bread", garlic_bread())
    add("salad", salad_icon())
    add("tiramisu", tiramisu())
    add("burger", burger_icon())
    add("fries", fries())
    add("hot_dog", hotdog())
    add("nuggets", nugget())
    add("milkshake", shake())
    add("soda", can())
    add("taco", taco_icon())
    add("burrito", burrito())
    add("nachos", nachos())
    add("quesadilla", quesadilla())
    add("churros", churro())
    add("sushi", sushi_icon())
    add("miso_soup", miso())
    add("tempura", tempura())
    add("onigiri", onigiri())
    add("green_tea", greentea())
    add("ramen", noodle_bowl())
    add("noodles", noodle_bowl())
    add("fried_rice", friedrice())
    add("dumplings", dumpling())
    add("spring_rolls", springroll())
    add("shawarma", shawarma_icon())
    add("falafel", falafel())
    add("hummus", hummus())
    add("kebab", kebab_icon())
    add("baklava", baklava())
    add("borscht", borscht())
    add("pelmeni", pelmeni_icon())
    add("blini", blini())
    add("pirozhki", pirozhok())
    add("kvass", kvass_icon())
    add("donut", donut())
    add("cookie", cookie())
    add("cupcake", cupcake())
    add("croissant", croissant())
    add("smoothie", smoothie())
    add("lemonade", lemonade())
    add("ice_cream", icecream())
    add("coffee", coffee_icon())
    add("juice", juice_glass())
    return s
