"""Procedural 16 x 16 animals for Lingo Town: one template per body shape, one spec per species.

Every animal faces right and has two frames (0 standing, 1 mid-step); the game mirrors it for
walking left.  `SPECS` maps an animal id to (template, parameters).  `animals()` returns
{"<id>_0": Img, "<id>_1": Img} for each.
"""
from pix import Img, shade

OUT = "#2b2230"
EYE = "#2b2230"
PINK = "#f29a8e"


def _legs(t, xs, y0, y1, frame, col, dark, w=1, hop=0):
    """Legs at x positions; alternate legs shortened on frame 1."""
    for i, x in enumerate(xs):
        short = 1 if (frame == 1 and i % 2 == 0) else 0
        c = dark if i % 2 == 0 else col
        t.rect(x, y0, w, max(1, y1 - y0 - short), c)


def quad(sp, frame):
    """Four-legged mammal.  sp keys: fur, dark, belly, rx, ry, cy, head, hr, snout, ears, tail, legs,
    legw, mane, horns, antlers, trunk, tusks, stripes, spots, hump, neck, nose, bigears, mask, pouch."""
    t = Img(16, 16)
    fur = sp["fur"]
    dk = sp.get("dark") or shade(fur, 0.75)
    belly = sp.get("belly")
    rx, ry = sp.get("rx", 5), sp.get("ry", 3.2)
    cx = sp.get("cx", 7)
    legl = sp.get("legs", 3)
    cy = sp.get("cy", 14 - legl - ry + 1.2)
    t.shadow(8, 14.2, rx + 1, 1.5)
    legw = sp.get("legw", 1)
    ly0 = int(cy + ry - 1)
    lx = [int(cx - rx + 1), int(cx - rx + 1 + legw + 1), int(cx + rx - 2 - legw - 1), int(cx + rx - 2)]
    # tail first, behind the body
    tail = sp.get("tail", "short")
    ty = int(cy - ry + 1)
    if tail == "long":
        t.line(int(cx - rx), ty + 1, int(cx - rx) - 3, ty + 3 + frame, dk)
        t.line(int(cx - rx) - 3, ty + 3 + frame, int(cx - rx) - 3, ty + 6, dk)
        if sp.get("tuft"):
            t.rect(int(cx - rx) - 4, ty + 5, 2, 2, sp["tuft"])
    elif tail == "short":
        t.px(int(cx - rx) - 1, ty + frame, dk); t.px(int(cx - rx) - 2, ty - 1 + frame, dk)
    elif tail == "puff":
        t.ellipse(cx - rx - 0.5, ty + 0.5, 1.5, 1.5, sp.get("tailc", "#f8f8f4"))
    elif tail == "curl":
        for (x, y) in ((cx - rx - 1, ty + 1), (cx - rx - 2, ty), (cx - rx - 1, ty - 1)):
            t.px(int(x), int(y), dk)
    elif tail == "bush":
        t.ellipse(cx - rx - 1.5, ty + 1.5 + frame * 0.5, 2.6, 1.8, sp.get("tailc", fur))
        t.ellipse(cx - rx - 2.5, ty + 1.5 + frame * 0.5, 1.2, 1.0, sp.get("tipc", "#f8f8f4"))
    # back legs
    _legs(t, lx[:2], ly0, 14, frame, fur, dk, legw)
    # body
    t.ellipse(cx, cy, rx, ry, fur)
    if belly:
        t.ellipse(cx, cy + ry * 0.55, rx * 0.8, ry * 0.45, belly)
    if sp.get("hump"):
        t.ellipse(cx - 1, cy - ry + 0.5, 2.4, 2.2, fur)
        if sp.get("hump") == 2:
            t.ellipse(cx + 2, cy - ry + 0.5, 1.8, 1.8, fur)
    if sp.get("shell"):
        t.ellipse(cx, cy - 0.5, rx * 0.9, ry * 0.8, sp["shell"])
    if sp.get("stripes"):
        for x in range(int(cx - rx + 2), int(cx + rx - 1), 2):
            t.vline(x, int(cy - ry + 1), int(ry * 2 - 1), sp["stripes"])
    if sp.get("spots"):
        for (x, y) in ((cx - 2, cy - 1), (cx + 1, cy), (cx - 3, cy + 1), (cx + 2, cy - 2), (cx, cy + 1.5)):
            t.px(int(x), int(y), sp["spots"])
            if sp.get("bigspots"):
                t.px(int(x) + 1, int(y), sp["spots"])
    if sp.get("pouch"):
        t.ellipse(cx + 1, cy + 1, 1.8, 1.2, shade(fur, 1.25))
    # front legs
    _legs(t, lx[2:], ly0, 14, frame, fur, dk, legw)
    # neck and head
    hr = sp.get("hr", 2.8)
    neck = sp.get("neck", 0)
    hx = cx + rx - 0.3 + sp.get("hdx", 0)
    hy = cy - ry + 0.3 - neck + sp.get("hdy", 0)
    if neck:
        t.rect(int(cx + rx - 3), int(hy), 3, int(neck + 3), fur)
        if sp.get("spots"):
            t.px(int(cx + rx - 2), int(hy + 3), sp["spots"]); t.px(int(cx + rx - 2), int(hy + neck), sp["spots"])
        if sp.get("stripes"):
            for yy in range(int(hy), int(hy + neck + 2), 2):
                t.hline(int(cx + rx - 3), yy, 3, sp["stripes"])
    if sp.get("mane"):
        t.ellipse(hx - 0.5, hy + 0.5, hr + 1.6, hr + 1.4, sp["mane"])
    t.ellipse(hx, hy, hr, hr * sp.get("hrv", 0.95), fur)
    snout = sp.get("snout", 2)
    sc = sp.get("snoutc") or shade(fur, 1.25)
    if sp.get("trunk"):
        # elephant trunk hangs down in front of the head
        tx0 = int(hx + hr - 1)
        for k in range(5):
            t.px(tx0 + (1 if k > 3 and frame else 0), int(hy + 1 + k), fur)
            t.px(tx0 + 1, int(hy + 1 + k), dk) if k < 3 else None
        t.px(tx0, int(hy + 6), dk)
    elif snout:
        t.rect(int(hx + hr - 1), int(hy), snout + 1, 3, sc)
    if sp.get("mask"):
        t.ellipse(hx, hy + 0.2, hr * 0.9, hr * 0.7, sp["mask"])
        t.px(int(hx + 1), int(hy - 1), "#ffffff"); t.px(int(hx - 1), int(hy - 1), "#ffffff")
    t.px(int(hx + 1), int(hy - 0.5), EYE)
    nose = sp.get("nose", EYE)
    if snout and not sp.get("trunk"):
        t.px(int(hx + hr + snout - 1), int(hy), nose)
    # ears
    ears = sp.get("ears", "round")
    ex = int(hx - hr + 0.5)
    ey = int(hy - hr + 0.2)
    if ears == "round":
        t.rect(ex, ey - 1, 2, 2, dk)
    elif ears == "point":
        t.px(ex, ey - 1, dk); t.px(ex + 1, ey - 2, dk); t.px(ex + 2, ey - 1, fur); t.px(ex + 1, ey - 1, fur)
        t.px(ex + 3, ey - 2, dk)
    elif ears == "long":
        t.rect(ex + 1, ey - 4, 1, 4, fur); t.rect(ex + 3, ey - 4, 1, 4, dk)
    elif ears == "droop":
        t.rect(ex, ey, 2, 4, dk)
    elif ears == "big":
        t.ellipse(hx - 1.5, hy - 1, 2.6, 3, dk)
        t.ellipse(hx - 1.5, hy - 1, 1.5, 2, PINK)
    elif ears == "small":
        t.px(ex + 1, ey - 1, dk); t.px(ex + 3, ey - 1, dk)
    if sp.get("horns"):
        hc = sp.get("hornc", "#efe6cf")
        if sp["horns"] == "short":
            t.px(ex + 1, ey - 2, hc); t.px(ex + 3, ey - 2, hc)
        elif sp["horns"] == "curved":
            t.line(ex + 1, ey - 1, ex, ey - 4, hc); t.line(ex + 3, ey - 1, ex + 4, ey - 4, hc)
        elif sp["horns"] == "nose":
            t.rect(int(hx + hr), int(hy - 2), 2, 2, hc); t.px(int(hx + hr) + 1, int(hy - 3), hc)
        elif sp["horns"] == "giraffe":
            t.vline(ex + 1, ey - 3, 3, dk); t.vline(ex + 3, ey - 3, 3, dk)
            t.px(ex + 1, ey - 4, hc); t.px(ex + 3, ey - 4, hc)
    if sp.get("antlers"):
        ac = "#8a5a2e" if sp["antlers"] is True else sp["antlers"]
        if sp.get("moose"):
            t.hline(ex - 1, ey - 2, 6, ac); t.px(ex - 1, ey - 3, ac); t.px(ex + 4, ey - 3, ac)
            t.px(ex + 1, ey - 3, ac); t.px(ex + 3, ey - 3, ac); t.px(ex - 2, ey - 3, ac); t.px(ex + 5, ey - 3, ac)
        else:
            t.line(ex + 1, ey - 1, ex, ey - 4, ac); t.line(ex + 3, ey - 1, ex + 4, ey - 4, ac)
            t.px(ex + 2, ey - 3, ac); t.px(ex - 1, ey - 3, ac)
    if sp.get("tusks"):
        t.px(int(hx + hr), int(hy + 2), "#f6f0e0"); t.px(int(hx + hr), int(hy + 3), "#f6f0e0")
    return t.outline(OUT)


def bird(sp, frame):
    """Standing bird.  Keys: body, wing, head, beak, belly, crest, legs, legc, neck, size, tail, eyering, fan."""
    t = Img(16, 16)
    body = sp["body"]
    wing = sp.get("wing") or shade(body, 0.8)
    head = sp.get("head") or body
    beak = sp.get("beak", "#f2a830")
    legc = sp.get("legc", "#f28c28")
    r = sp.get("size", 1.0)
    leglen = sp.get("legs", 2)
    neck = sp.get("neck", 0)
    t.shadow(8, 14.2, 3 + 2.5 * r, 1.2)
    by = 14 - leglen - 3.2 * r - 0.2 - frame * 0.5
    # legs
    for x in (6, 9):
        t.vline(x, int(by + 3 * r), 14 - int(by + 3 * r) - (1 if frame and x == 6 else 0), legc)
    if sp.get("tail") == "long":
        t.line(4, int(by), 0, int(by) + 3, sp.get("tailc", wing))
        t.line(4, int(by) + 1, 0, int(by) + 5, shade(sp.get("tailc", wing), 0.8))
    if sp.get("fan"):
        for k in range(-3, 4):
            t.line(5, int(by), 5 + k, int(by) - 7 + abs(k), sp["fan"])
        for k in (-2, 0, 2):
            t.px(5 + k, int(by) - 7 + abs(k), sp.get("fan2", "#2f9ed8"))
    t.ellipse(7.5, by, 4.2 * r, 3.2 * r, body)
    t.ellipse(6.5, by + 0.5, 2.4 * r, 1.8 * r, wing)
    if sp.get("belly"):
        t.ellipse(9, by + 1.2, 2 * r, 1.8 * r, sp["belly"])
    hx, hy = 11.5, by - 2.5 * r - neck
    if neck:
        t.rect(10, int(hy), 2, int(neck + 2), head if sp.get("neckc") is None else sp["neckc"])
    t.ellipse(hx, hy, 2.3 * r, 2.2 * r, head)
    if sp.get("eyering"):
        t.px(int(hx + 1), int(hy), sp["eyering"])
    t.px(int(hx + 1), int(hy - 0.5), EYE)
    if sp.get("hook"):
        t.rect(int(hx + 2), int(hy), 3, 2, beak); t.px(int(hx + 4), int(hy + 2), beak)
    elif sp.get("long_beak"):
        t.rect(int(hx + 2), int(hy), 4, 1, beak)
    else:
        t.rect(int(hx + 2), int(hy), 2, 2, beak)
    if sp.get("crest"):
        t.px(int(hx - 1), int(hy - 3 * r), sp["crest"]); t.px(int(hx), int(hy - 3 * r) - 1, sp["crest"])
        t.px(int(hx + 1), int(hy - 3 * r), sp["crest"])
    return t.outline(OUT)


def upright(sp, frame):
    """Penguin / owl: stands upright, front-on."""
    t = Img(16, 16)
    body, belly = sp["body"], sp["belly"]
    t.shadow(8, 14.2, 5, 1.3)
    by = 8.5 - (1 if frame else 0) * 0.5
    t.ellipse(8, by, 4.6, 5.6, body)
    t.ellipse(8, by + 1, 3, 4, belly)
    for x in (5, 9):
        t.rect(x, 13, 2, 1, sp.get("feet", "#f28c28"))
    if sp.get("owl"):
        t.px(4, 3, body); t.px(5, 2, body); t.px(11, 3, body); t.px(10, 2, body)
        t.ellipse(6, 5, 2, 2, "#f6f0d8"); t.ellipse(10, 5, 2, 2, "#f6f0d8")
        t.px(6, 5, EYE); t.px(10, 5, EYE)
        t.px(8, 6, "#f2c230"); t.px(8, 7, "#f2c230")
        for (x, y) in ((6, 9), (8, 10), (10, 9), (7, 12), (9, 12)):
            t.px(x, y, shade(belly, 0.8))
    else:
        t.px(6, 4, "#ffffff"); t.px(10, 4, "#ffffff")
        t.px(6, 5, EYE); t.px(10, 5, EYE)
        t.rect(7, 6, 2, 1, sp.get("beak", "#f2a830"))
        t.line(3, 7, 2, 10 + frame, body); t.line(13, 7, 14, 10 + frame, body)
        if sp.get("crest"):
            t.hline(5, 3, 2, sp["crest"]); t.hline(9, 3, 2, sp["crest"])
    return t.outline(OUT)


def fish(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    t.shadow(8, 14, 5, 1.2, 40)
    k = sp.get("kind", "fish")
    cy = 8
    if k == "shark":
        t.ellipse(7.5, cy, 6.6, 2.8, c)
        t.ellipse(7.5, cy + 1, 5, 1.4, "#f0f2f4")
        t.line(7, cy - 2, 8, cy - 6, c); t.line(8, cy - 6, 10, cy - 2, c)
        for y in range(cy - 5, cy - 2):
            t.px(8, y, c)
        t.line(1, cy - 3 + frame, 2, cy, c); t.line(1, cy + 3 - frame, 2, cy, c)
        t.px(12, cy - 1, "#ffffff"); t.px(12, cy - 1, EYE)
        t.px(14, cy + 1, "#ffffff")
    elif k == "whale":
        t.ellipse(8, cy + 1, 7, 4.2, c)
        t.ellipse(8, cy + 3, 5.5, 2, "#d8e4f0")
        t.line(1, cy - 1 - frame, 2, cy + 1, c); t.line(1, cy - 3 - frame, 1, cy - 1 - frame, c)
        t.line(0, cy - 3 - frame, 2, cy - 3 - frame, c)
        t.px(12, cy, EYE)
        t.px(11, cy - 5, "#9ad0f0"); t.px(10, cy - 6, "#9ad0f0"); t.px(12, cy - 6, "#9ad0f0")
    elif k == "dolphin":
        t.ellipse(7, cy, 6, 2.8, c)
        t.ellipse(7, cy + 1, 4.8, 1.2, "#e8f0f6")
        t.rect(11, cy, 4, 2, c); t.px(15, cy + 1, "#e8f0f6")
        t.line(7, cy - 2, 8, cy - 5, c); t.line(8, cy - 5, 9, cy - 2, c)
        t.line(1, cy - 3 + frame, 2, cy - 1, c); t.line(1, cy + 2 - frame, 2, cy, c)
        t.px(11, cy - 1, EYE)
    elif k == "jelly":
        t.ellipse(8, 6, 4.5, 3.6, c)
        t.rect(3, 8, 10, 1, shade(c, 0.85))
        for x in (4, 6, 8, 10, 12):
            t.vline(x, 9, 4 - ((x + frame) % 2), shade(c, 1.15))
        t.px(6, 5, EYE); t.px(10, 5, EYE)
    elif k == "octopus":
        t.ellipse(8, 6, 4.4, 3.8, c)
        t.px(6, 5, "#ffffff"); t.px(10, 5, "#ffffff"); t.px(6, 6, EYE); t.px(10, 6, EYE)
        for i, x in enumerate((3, 5, 7, 9, 11, 13)):
            t.vline(x, 9, 4 - (i + frame) % 2, shade(c, 0.9))
            t.px(x + (1 if (i + frame) % 2 else -1), 12, shade(c, 0.9))
    elif k == "star":
        for (x, y) in ((8, 3), (8, 4), (8, 5), (8, 6), (8, 7), (8, 8), (8, 9), (6, 6), (5, 5), (4, 5), (10, 6), (11, 5), (12, 5), (6, 9), (5, 11), (10, 9), (11, 11)):
            t.px(x, y + 2, c)
        t.rect(7, 7, 3, 3, c); t.px(8, 8, shade(c, 1.3))
    else:
        t.ellipse(7, cy, 5, 3.2, c)
        if sp.get("belly"):
            t.ellipse(7, cy + 1.4, 3.6, 1.4, sp["belly"])
        t.line(1, cy - 3 + frame, 2, cy, sp.get("fin", c)); t.line(1, cy + 3 - frame, 2, cy, sp.get("fin", c))
        t.vline(1, cy - 2, 5, sp.get("fin", c))
        t.line(6, cy - 3, 8, cy - 4, sp.get("fin", c))
        if sp.get("stripes"):
            for x in (5, 7, 9):
                t.vline(x, cy - 2, 4, sp["stripes"])
        t.px(10, cy - 1, "#ffffff"); t.px(10, cy - 1, EYE)
        t.px(12, cy + 1, shade(c, 0.7))
    return t.outline(OUT)


def snake(sp, frame):
    t = Img(16, 16)
    c, d = sp["fur"], sp.get("dark") or shade(sp["fur"], 0.7)
    t.shadow(8, 13.5, 6, 1.2, 50)
    pts = [(2, 11), (3, 10), (4, 10), (5, 11), (6, 12), (7, 12), (8, 11), (9, 10), (10, 10), (11, 9), (12, 8)]
    if frame:
        pts = [(x, y + (1 if 3 <= x <= 5 else (-1 if 8 <= x <= 10 else 0))) for x, y in pts]
    for i, (x, y) in enumerate(pts):
        t.rect(x, y, 2, 2, c if i % 3 else d)
    t.ellipse(13, 7.5, 2, 1.8, c)
    t.px(14, 7, EYE)
    t.px(15, 8, "#e8433f"); t.px(15, 9, "#e8433f") if frame else None
    return t.outline(OUT)


def croc(sp, frame):
    t = Img(16, 16)
    c, d = sp["fur"], shade(sp["fur"], 0.75)
    t.shadow(8, 14, 7, 1.3)
    t.ellipse(7, 10, 6, 2.4, c)
    for x in range(3, 12, 2):
        t.px(x, 7, d); t.px(x, 8, d)
    t.line(1, 11, 0, 12 - frame, c); t.line(1, 10, 0, 9, c)
    t.rect(11, 9, 5, 3, c)
    t.hline(11, 11, 5, shade(c, 1.35))
    t.px(12, 8, "#f2d050"); t.px(12, 8, EYE)
    for x in (13, 15):
        t.px(x, 11, "#ffffff")
    t.rect(4, 12, 2, 2 - frame, d); t.rect(9, 12, 2, 2 - (1 - frame), d)
    return t.outline(OUT)


def turtle(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    shell = sp.get("shell", "#6a9a3a")
    t.shadow(8, 14, 6, 1.2)
    t.ellipse(7.5, 9, 5.6, 3.8, shell)
    t.ellipse(7.5, 8, 4, 2.2, shade(shell, 1.2))
    for (x, y) in ((6, 8), (9, 8), (7, 10), (10, 10)):
        t.px(x, y, shade(shell, 0.7))
    t.ellipse(13, 8, 2, 1.8, c)
    t.px(14, 7, EYE)
    t.rect(4, 12, 2, 2 - frame, c); t.rect(10, 12, 2, 1 + frame, c)
    t.px(1, 10, c); t.px(2, 10, c)
    return t.outline(OUT)


def frog(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    t.shadow(8, 14, 4, 1)
    y = 9 - frame * 2
    t.ellipse(8, y + 1, 5, 3.2, c)
    t.ellipse(8, y + 2, 3, 1.5, sp.get("belly", "#e8f0b0"))
    t.ellipse(11, y - 2, 2.2, 2, c); t.ellipse(5, y - 2, 2.2, 2, c)
    t.px(11, y - 2, "#ffffff"); t.px(5, y - 2, "#ffffff")
    t.px(12, y - 2, EYE); t.px(6, y - 2, EYE)
    t.hline(6, y + 1, 5, shade(c, 0.6))
    t.rect(2, 12, 4, 2, c); t.rect(11, 12, 4, 2, c)
    return t.outline(OUT)


def crab(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    t.shadow(8, 14, 6, 1.2)
    t.ellipse(8, 10, 5, 3, c)
    t.px(6, 6, EYE); t.px(10, 6, EYE); t.vline(6, 6, 2, c); t.vline(10, 6, 2, c)
    t.px(6, 6, "#ffffff"); t.px(10, 6, "#ffffff")
    t.px(6, 5, EYE); t.px(10, 5, EYE)
    off = frame
    t.rect(1, 6 - off, 3, 3, c); t.rect(12, 6 - off, 3, 3, c)
    t.px(2, 6 - off, shade(c, 0.6)); t.px(13, 6 - off, shade(c, 0.6))
    for x in (3, 5, 10, 12):
        t.px(x, 13 - (frame if x % 2 else 0), shade(c, 0.8))
    return t.outline(OUT)


def spider(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    t.ellipse(8, 9, 3.2, 2.6, c)
    t.ellipse(8, 6, 1.8, 1.6, c)
    t.px(7, 5, "#e8433f"); t.px(9, 5, "#e8433f")
    for (x, y, dx) in ((3, 6, -1), (2, 9, -1), (3, 12, -1), (4, 4, -1), (13, 6, 1), (14, 9, 1), (13, 12, 1), (12, 4, 1)):
        t.line(8, 8, x, y + (frame if x % 2 else 0), c)
    return t.outline(OUT)


def snail(sp, frame):
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1)
    t.rect(2, 11, 11, 2, sp["fur"])
    t.rect(12, 8, 2, 4, sp["fur"])
    t.px(12, 7 - frame, sp["fur"]); t.px(14, 7 - frame, sp["fur"])
    t.px(12, 6 - frame, EYE); t.px(14, 6 - frame, EYE)
    t.ellipse(6, 8, 3.8, 3.6, sp["shell"])
    t.ellipse(6, 8, 2, 2, shade(sp["shell"], 1.3))
    t.px(6, 8, shade(sp["shell"], 0.6))
    return t.outline(OUT)


def insect(sp, frame):
    """Butterfly, bee or ladybird, side-on and tiny."""
    t = Img(16, 16)
    k = sp.get("kind", "butterfly")
    c = sp["fur"]
    y = 7 - frame
    if k == "butterfly":
        w = 3 if frame == 0 else 2
        t.ellipse(5.5, y, w + 1, 3, c); t.ellipse(10.5, y, w + 1, 3, c)
        t.ellipse(5.5, y + 3, 2, 2, sp.get("w2", shade(c, 1.2))); t.ellipse(10.5, y + 3, 2, 2, sp.get("w2", shade(c, 1.2)))
        t.rect(7, y - 2, 2, 7, "#3a2a2a")
        t.px(7, y - 3, "#3a2a2a"); t.px(8, y - 3, "#3a2a2a")
    elif k == "bee":
        t.ellipse(7, y + 2, 3.6, 2.6, "#f2c230")
        for x in (6, 9):
            t.vline(x, y, 5, "#2b2230")
        t.ellipse(11.5, y + 1.5, 1.8, 1.8, "#2b2230")
        t.ellipse(6, y - 1, 2, 1.4 + frame * 0.5, "#cfe6ff"); t.ellipse(9, y - 1, 2, 1.4 + frame * 0.5, "#cfe6ff")
        t.px(14, y + 3, "#2b2230")
    else:
        t.ellipse(7.5, y + 5, 4.6, 3.4, c)
        t.vline(7, y + 2, 6, "#2b2230")
        for (x, yy) in ((5, y + 4), (10, y + 4), (5, y + 6), (10, y + 6)):
            t.px(x, yy, "#2b2230")
        t.ellipse(12.5, y + 5.5, 1.8, 1.8, "#2b2230")
        t.px(11, y + 9 - frame, "#2b2230"); t.px(13, y + 9 - frame, "#2b2230")
    return t.outline(OUT)


def hedgehog(sp, frame):
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.2)
    t.ellipse(7, 9, 5, 4, sp["fur"])
    for x in range(3, 11, 2):
        t.px(x, 5 + (x % 3 == 0), shade(sp["fur"], 0.6)); t.px(x + 1, 6, shade(sp["fur"], 1.3))
    t.ellipse(12, 10, 2.6, 2, "#e8c9a0")
    t.px(13, 9, EYE); t.px(14, 10, EYE)
    t.rect(4, 12, 2, 2 - frame, "#8a6a4a"); t.rect(9, 12, 2, 1 + frame, "#8a6a4a")
    return t.outline(OUT)


def bat(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    y = 7 + frame
    t.ellipse(8, y, 2, 3, c)
    up = 0 if frame else 2
    t.line(7, y - 1, 1, y - 3 - up, c); t.line(7, y + 1, 1, y + 1, c); t.line(1, y - 3 - up, 1, y + 1, c)
    t.line(9, y - 1, 15, y - 3 - up, c); t.line(9, y + 1, 15, y + 1, c); t.line(15, y - 3 - up, 15, y + 1, c)
    t.px(7, y - 3, c); t.px(9, y - 3, c)
    t.px(7, y - 1, "#e8433f"); t.px(9, y - 1, "#e8433f")
    return t.outline(OUT)


def seal(sp, frame):
    t = Img(16, 16)
    c = sp["fur"]
    t.shadow(8, 14, 6, 1.2)
    t.ellipse(7, 10, 6, 3, c)
    t.ellipse(7, 11, 4, 1.4, shade(c, 1.3))
    t.ellipse(12.5, 6.5, 2.4, 2.4, c)
    t.rect(13, 7, 2, 1, shade(c, 1.4))
    t.px(13, 6, EYE); t.px(15, 7, EYE)
    t.line(1, 12, 0, 11 + frame, c); t.line(1, 11, 0, 13 - frame, c)
    t.rect(8, 12, 3, 2 - frame, shade(c, 0.8))
    if sp.get("whiskers"):
        t.px(15, 8, "#ffffff")
    return t.outline(OUT)


TEMPLATES = {"quad": quad, "bird": bird, "upright": upright, "fish": fish, "snake": snake, "croc": croc,
             "turtle": turtle, "frog": frog, "crab": crab, "spider": spider, "snail": snail, "insect": insect,
             "hedgehog": hedgehog, "bat": bat, "seal": seal}

BROWN, TAN, GREY, WHITE, BLACK = "#8a5a2e", "#d9b27a", "#9a9aa4", "#f4f1ea", "#3a3a44"

SPECS = {
    # ---- the big cats and other zoo mammals
    "lion": ("quad", dict(fur="#d9a441", dark="#b9852a", mane="#8a5a22", belly="#f1dcb8", rx=5.2, ry=3.2, hr=2.4, snout=1,
                          snoutc="#f1dcb8", ears="small", tail="long", tuft="#8a5a22", legs=3)),
    "tiger": ("quad", dict(fur="#e8843a", dark="#2b2230", belly="#f6ecd8", stripes="#3a2a22", rx=5.4, ry=3.2, hr=2.7,
                           snout=1, snoutc="#f6ecd8", ears="round", tail="long", legs=3)),
    "leopard": ("quad", dict(fur="#e0b45a", dark="#a8782a", spots="#3a2a22", belly="#f6ecd8", rx=5.4, ry=2.9, hr=2.5,
                             snout=1, snoutc="#f6ecd8", ears="round", tail="long", legs=3)),
    "cheetah": ("quad", dict(fur="#e6c070", dark="#b88a3a", spots="#3a2a22", belly="#f6ecd8", rx=5.4, ry=2.6, hr=2.2,
                             snout=1, snoutc="#f6ecd8", ears="small", tail="long", legs=4)),
    "elephant": ("quad", dict(fur="#9ea4b0", dark="#7c8290", rx=5.6, ry=4.2, hr=3.2, trunk=True, ears="big", tail="short",
                              legs=2, legw=2, snout=0, hdx=0.6)),
    "giraffe": ("quad", dict(fur="#e6b84a", dark="#b88a2a", spots="#8a5a22", bigspots=True, rx=3.6, ry=2.4, hr=1.9, neck=6,
                             snout=1, snoutc="#f1dcb8", ears="point", horns="giraffe", tail="long", tuft="#6a4a22", legs=5)),
    "zebra": ("quad", dict(fur=WHITE, dark=BLACK, stripes=BLACK, rx=5, ry=3, hr=2.4, snout=2, snoutc="#cfcfd6", ears="small",
                           tail="long", tuft=BLACK, mane=None, legs=3)),
    "hippo": ("quad", dict(fur="#9a7a98", dark="#7a5a78", belly="#c9a9c4", rx=5.8, ry=3.8, hr=3.2, snout=2, snoutc="#b898b4",
                           ears="small", tail="short", legs=1, legw=2, hdy=1)),
    "rhino": ("quad", dict(fur="#9a9ea8", dark="#767a84", rx=5.6, ry=3.6, hr=2.8, snout=2, horns="nose", ears="small", tail="short",
                           legs=2, legw=2)),
    "monkey": ("quad", dict(fur="#8a5a2e", dark="#6a3f1c", mask="#e8c9a0", rx=3.6, ry=3, hr=2.6, snout=0, ears="round",
                            tail="long", legs=3, cx=6, hdy=0.5)),
    "gorilla": ("quad", dict(fur="#3e3e48", dark="#2b2b34", mask="#6a5a58", rx=4.6, ry=4, hr=2.8, snout=0, ears="small",
                             tail="none", legs=3, legw=2)),
    "panda": ("quad", dict(fur=WHITE, dark=BLACK, rx=4.8, ry=3.6, hr=3, snout=1, snoutc="#f4f1ea", ears="round", tail="puff",
                           legs=2, legw=2, mask="#2b2b34")),
    "polar_bear": ("quad", dict(fur="#f6f4f0", dark="#dcdad6", rx=5.8, ry=3.5, hr=2.6, snout=2, snoutc="#f6f4f0", nose="#2b2230",
                                ears="round", tail="short", legs=2, legw=2)),
    "bear": ("quad", dict(fur="#7a4a28", dark="#5a3418", rx=5.4, ry=3.8, hr=2.8, snout=2, snoutc="#b88a5a", ears="round",
                          tail="short", legs=2, legw=2)),
    "kangaroo": ("quad", dict(fur="#c98a4a", dark="#a8683a", belly="#f1dcb8", rx=3.4, ry=3.6, hr=2.2, snout=2, ears="long",
                              tail="long", legs=4, legw=2, cx=6, pouch=True, hdy=0.2)),
    "koala": ("quad", dict(fur="#9a9aa4", dark="#7a7a84", belly="#e8e8ee", rx=3.6, ry=3, hr=2.8, snout=1, snoutc="#2b2230",
                           ears="big", tail="none", legs=3, cx=6)),
    "camel": ("quad", dict(fur="#c9a064", dark="#a8803f", hump=2, rx=5, ry=3, hr=2, neck=3, snout=1, snoutc="#d9b27a",
                           ears="small", tail="short", legs=4)),
    "llama": ("quad", dict(fur="#efe6d0", dark="#c9b898", rx=4.2, ry=2.8, hr=1.9, neck=4, snout=1, ears="long", tail="puff",
                           legs=4, tailc="#efe6d0")),
    "meerkat": ("quad", dict(fur="#c9a064", dark="#6a4a2a", belly="#efe0c0", rx=2.8, ry=3.6, hr=2.2, snout=1, ears="small",
                             tail="long", legs=3, cx=7, hdy=0.5)),
    "wolf": ("quad", dict(fur="#8a8e98", dark="#5a5e68", belly="#d8dade", rx=5.2, ry=3, hr=2.5, snout=2, snoutc="#c9ccd2",
                          ears="point", tail="bush", legs=4, tailc="#7a7e88", tipc="#5a5e68")),
    "fox": ("quad", dict(fur="#e0702a", dark="#3a2a22", belly="#f6ecd8", rx=4.6, ry=2.8, hr=2.4, snout=2, snoutc="#f6ecd8",
                         ears="point", tail="bush", legs=4, tailc="#e0702a", tipc="#f8f8f4")),
    "bison": ("quad", dict(fur="#5a3a22", dark="#3a2414", rx=5.4, ry=3.8, hr=2.7, mane="#3a2414", hump=1, snout=1, horns="short",
                           hornc="#d8d0b8", ears="small", tail="short", legs=2, legw=2)),
    "antelope": ("quad", dict(fur="#c9a064", dark="#8a6a38", belly="#f1e4c8", rx=4.6, ry=2.6, hr=2, snout=1, horns="curved",
                              hornc="#4a3a2a", ears="point", tail="short", legs=5)),
    "otter": ("quad", dict(fur="#7a5a3a", dark="#5a3f24", belly="#d9b88a", rx=5.4, ry=2.2, hr=2.2, snout=1, snoutc="#d9b88a",
                           ears="small", tail="long", legs=1, cy=11)),
    "red_panda": ("quad", dict(fur="#c9582a", dark="#3a2a22", belly="#3a2a22", mask="#f6ecd8", rx=3.8, ry=2.6, hr=2.4, snout=0,
                               ears="point", tail="bush", tailc="#c9582a", tipc="#7a3a1a", legs=2, cx=6)),
    "sloth": ("quad", dict(fur="#a08a6a", dark="#7a6a4a", mask="#d8c8a8", rx=4, ry=3, hr=2.4, snout=0, ears="small", tail="none",
                           legs=2, cx=6)),
    # ---- wild animals of the park
    "bear_cub": ("quad", dict(fur="#8a5a38", dark="#6a3f22", rx=3.8, ry=2.8, hr=2.4, snout=1, snoutc="#c9a070", ears="round",
                              tail="short", legs=2, cx=6.5)),
    "moose": ("quad", dict(fur="#5a3e2a", dark="#3e2a1a", rx=4.8, ry=3, hr=2.4, snout=3, snoutc="#6a4a32", antlers="#b89a6a",
                           moose=True, ears="point", tail="short", legs=5, neck=1, hdy=0.5)),
    "elk": ("quad", dict(fur="#a87a4a", dark="#6a4a2a", rx=4.8, ry=2.8, hr=2.2, snout=2, antlers="#d8c8a0", ears="point",
                         tail="short", legs=5, mane="#6a4a2a")),
    "boar": ("quad", dict(fur="#5a4a42", dark="#3a2e28", rx=4.8, ry=3.2, hr=2.6, snout=2, snoutc="#c9a090", tusks=True, ears="point",
                          tail="curl", legs=2, mane=None)),
    "hare": ("quad", dict(fur="#b89468", dark="#8a6a44", belly="#f1e4c8", rx=4, ry=2.6, hr=2, snout=1, ears="long", tail="puff",
                          legs=3, cx=6.5)),
    "badger": ("quad", dict(fur="#7a7e88", dark="#3a3a44", mask="#f4f1ea", rx=4.6, ry=2.6, hr=2.4, snout=2, ears="small",
                            tail="short", legs=1, cy=11)),
    "beaver": ("quad", dict(fur="#7a4a28", dark="#5a3418", rx=4.4, ry=3, hr=2.4, snout=1, snoutc="#c9a070", ears="small",
                            tail="long", legs=2, tuft="#3a2414")),
    "raccoon": ("quad", dict(fur="#8a8e98", dark="#3e3e48", mask="#3a3a44", rx=4.6, ry=2.8, hr=2.5, snout=1, ears="round",
                             tail="long", tuft="#3a3a44", legs=2)),
    "lynx": ("quad", dict(fur="#c9a070", dark="#6a4a2a", spots="#6a4a2a", belly="#efe0c8", rx=4.8, ry=2.8, hr=2.4, snout=1,
                          ears="point", tail="short", legs=4)),
    "mountain_goat": ("quad", dict(fur="#f4f1ea", dark="#dcdad6", rx=4.4, ry=2.8, hr=2.1, snout=1, horns="curved", hornc="#3a3a44",
                                   ears="point", tail="short", legs=3)),
    "mouse": ("quad", dict(fur="#a8a8b0", dark="#8a8a92", belly="#e8e8ee", rx=2.8, ry=2.2, hr=1.8, snout=1, ears="big",
                           tail="long", legs=1, cx=7, tuft="#e8a0a0")),
    "skunk": ("quad", dict(fur="#2e2e38", dark="#2b2b34", stripes="#f4f1ea", rx=4, ry=2.6, hr=2.2, snout=1, ears="round",
                           tail="bush", tailc="#f4f1ea", tipc="#2e2e38", legs=1, cy=11)),
    # ---- farm animals (the farm opens in a later part; their art is ready)
    "cow": ("quad", dict(fur=WHITE, dark="#3a3a44", spots="#3a3a44", bigspots=True, rx=5.4, ry=3.4, hr=2.6, snout=2,
                         snoutc="#f2b8b0", ears="point", horns="short", tail="long", tuft="#3a3a44", legs=3, legw=2)),
    "pig": ("quad", dict(fur="#f4b0b0", dark="#d88a8a", rx=4.8, ry=3.2, hr=2.6, snout=1, snoutc="#e89494", ears="droop",
                         tail="curl", legs=2)),
    "sheep": ("quad", dict(fur="#f4f1ea", dark="#3a3a44", rx=4.6, ry=3.4, hr=2.1, snout=1, snoutc="#3a3a44", ears="droop",
                           tail="puff", legs=3, mane=None, hdy=0.8)),
    "horse": ("quad", dict(fur="#9a5a32", dark="#5a3418", rx=5, ry=3, hr=2.1, neck=3, snout=2, snoutc="#7a4a28", ears="point",
                           tail="long", tuft="#3a2414", legs=4, mane=None)),
    "goat": ("quad", dict(fur="#e8e0cc", dark="#a89c80", rx=4.4, ry=2.8, hr=2.1, snout=1, horns="curved", hornc="#8a7a5a",
                          ears="droop", tail="short", legs=3)),
    "donkey": ("quad", dict(fur="#9a9aa4", dark="#6a6a74", belly="#e0e0e6", rx=4.8, ry=3, hr=2.2, snout=2, snoutc="#d8d8de",
                            ears="long", tail="long", tuft="#4a4a54", legs=3)),
    # ---- birds
    "penguin": ("upright", dict(body="#2e3446", belly=WHITE, crest=None)),
    "owl": ("upright", dict(body="#8a6a48", belly="#d8c098", owl=True)),
    "flamingo": ("bird", dict(body="#f48fa8", wing="#e8607f", beak="#2b2230", legs=5, neck=4, legc="#f48fa8", size=0.9,
                              neckc="#f48fa8", long_beak=True)),
    "ostrich": ("bird", dict(body="#3a3a44", wing="#2b2b34", head="#e8c9b0", neck=5, legs=4, size=1.1, beak="#e8a080",
                             legc="#d8b8a0", belly="#f4f1ea", neckc="#e8c9b0")),
    "peacock": ("bird", dict(body="#2f7fb8", wing="#1f6a9a", head="#2f7fb8", beak="#d8c898", legs=2, fan="#3fa860", fan2="#2f9ed8",
                             crest="#3fa860", size=0.9)),
    "parrot": ("bird", dict(body="#e8433f", wing="#3f6fd1", head="#e8433f", beak="#2b2230", legs=1, tail="long", tailc="#3f6fd1",
                            belly="#f2c230", hook=True)),
    "eagle": ("bird", dict(body="#6a4a2a", wing="#4a3220", head="#f4f1ea", beak="#f2c230", legs=2, size=1.2, hook=True,
                           legc="#f2c230")),
    "swan": ("bird", dict(body=WHITE, wing="#dcdce4", head=WHITE, beak="#f28c28", legs=0, neck=3, size=1.1, legc=WHITE)),
    "heron": ("bird", dict(body="#8a9ab0", wing="#6a7a90", head="#d8dce4", beak="#e8b040", legs=5, neck=3, legc="#8a7a5a",
                           long_beak=True, size=0.9)),
    "woodpecker": ("bird", dict(body="#2e2e38", wing="#2e2e38", head="#2e2e38", beak="#8a8a94", legs=1, crest="#e8433f",
                                belly="#f4f1ea", size=0.8, long_beak=True)),
    "crow": ("bird", dict(body="#2e2e38", wing="#1f1f28", head="#2e2e38", beak="#4a4a54", legs=2, legc="#4a4a54", size=0.9)),
    "goose": ("bird", dict(body="#efe6d8", wing="#cfc4b0", head="#efe6d8", beak="#f28c28", legs=2, neck=2, size=1.1)),
    "turkey": ("bird", dict(body="#7a4a2a", wing="#5a3418", head="#c8584a", beak="#f2c230", legs=2, size=1.1, neck=1,
                            fan="#9a6a3a", fan2="#e8c060", neckc="#c8584a")),
    "seagull": ("bird", dict(body=WHITE, wing="#9a9aa4", head=WHITE, beak="#f2c230", legs=2, size=1.0)),
    "rooster": ("bird", dict(body="#c9582a", wing="#8a3a1a", head="#c9582a", beak="#f2c230", legs=2, crest="#e8433f", tail="long",
                             tailc="#2f9e6b", size=1.0)),
    # ---- reptiles, amphibians, water
    "crocodile": ("croc", dict(fur="#4a8a4a")),
    "snake": ("snake", dict(fur="#6aa84a", dark="#3f7a2a")),
    "python": ("snake", dict(fur="#c9a040", dark="#6a4a22")),
    "turtle": ("turtle", dict(fur="#8ab45a", shell="#6a8a3a")),
    "tortoise": ("turtle", dict(fur="#a89a6a", shell="#8a6a3a")),
    "frog": ("frog", dict(fur="#4aaa4a")),
    "lizard": ("snake", dict(fur="#9ab43a", dark="#6a8a22")),
    "seal": ("seal", dict(fur="#8a8e98")),
    "sea_lion": ("seal", dict(fur="#7a5a3a", whiskers=True)),
    "fish": ("fish", dict(fur="#5a9ad8", belly="#d8ecf8", fin="#3f6fd1")),
    "trout": ("fish", dict(fur="#a8b46a", belly="#f1e8c0", fin="#7a8a4a", stripes="#8a5a4a")),
    "shark": ("fish", dict(fur="#7a8a9a", kind="shark")),
    "whale": ("fish", dict(fur="#4a6a9a", kind="whale")),
    "dolphin": ("fish", dict(fur="#7a9ab4", kind="dolphin")),
    "jellyfish": ("fish", dict(fur="#e8a0e8cc", kind="jelly")),
    "octopus": ("fish", dict(fur="#c9584a", kind="octopus")),
    "starfish": ("fish", dict(fur="#f28c4a", kind="star")),
    "crab": ("crab", dict(fur="#e8584a")),
    # ---- small creatures
    "butterfly": ("insect", dict(fur="#f28c28", kind="butterfly", w2="#f2c230")),
    "bee": ("insect", dict(fur="#f2c230", kind="bee")),
    "ladybug": ("insect", dict(fur="#e8433f", kind="ladybug")),
    "spider": ("spider", dict(fur="#3a3a44")),
    "snail": ("snail", dict(fur="#c9b898", shell="#c9784a")),
    "hedgehog": ("hedgehog", dict(fur="#7a5a3a")),
    "bat": ("bat", dict(fur="#4a3a58")),
}


def draw(name, frame):
    tpl, sp = SPECS[name]
    return TEMPLATES[tpl](sp, frame)


def animals(names=None):
    out = {}
    for name in (names or SPECS):
        for f in range(2):
            out["%s_%d" % (name, f)] = draw(name, f)
    return out


if __name__ == "__main__":
    import sys
    from preview import sheet
    sp = animals()
    sheet(sp, cols=16, scale=5).save("/tmp/animals.png")
    print(len(sp) // 2, "animals")
