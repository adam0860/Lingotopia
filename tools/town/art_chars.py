"""People (16 x 24, four directions x three walk frames) and animals (16 x 16)."""
from pix import Img, shade, rgba

OUT = "#2b2230"

SPECS = {
    "player0": dict(hair="#5a3a24", skin="#f1c9a0", shirt="#3f6fd1", pants="#3b4a6b", style="short", shoes="#f4f4f4"),
    "player1": dict(hair="#2a2230", skin="#d9a373", shirt="#e8433f", pants="#2f3a4f", style="long", shoes="#f4f4f4"),
    "player2": dict(hair="#e0b84a", skin="#f6d3b3", shirt="#2f9e6b", pants="#5b4a3a", style="short", shoes="#6b4a2e"),
    "grandma": dict(hair="#dcdce2", skin="#f1c9a0", shirt="#8e6bbf", pants="#8e6bbf", style="bun", dress=True, glasses=True, shoes="#6b4a2e"),
    "gardener": dict(hair="#7a5a3c", skin="#e0a878", shirt="#f7f1d8", pants="#3f8a4a", style="short", hat="straw", overalls="#3f8a4a", shoes="#5a3d25"),
    "shopkeeper": dict(hair="#8a4a2a", skin="#f1c9a0", shirt="#4a8fd1", pants="#3b4a6b", style="pony", apron=True, shoes="#5a3d25"),
    "cleaner": dict(hair="#2a2230", skin="#c98f5d", shirt="#8a929c", pants="#3a3e46", style="short", hat="cap", vest="#f28c28", shoes="#2b2230"),
    "fisher": dict(hair="#cfcfd6", skin="#e0a878", shirt="#f2c230", pants="#3b4a6b", style="short", hat="bucket", stache="#e8e8ee", shoes="#2b2230"),
    "kid": dict(hair="#2a2230", skin="#f1c9a0", shirt="#e8433f", pants="#3f6fd1", style="short", shoes="#f4f4f4", short=3),
    "builder": dict(hair="#4a3322", skin="#d9a373", shirt="#6b7a8a", pants="#6b4a2e", style="short", hat="hard", vest="#d8e03a", stache="#4a3322", shoes="#2b2230"),
    "cust0": dict(hair="#2a2230", skin="#e0a878", shirt="#f58fb4", pants="#5b4a8a", style="long", shoes="#2b2230"),
    "cust1": dict(hair="#9a9aa4", skin="#f1c9a0", shirt="#4aa89a", pants="#3a3e46", style="short", hat="cap2", shoes="#2b2230"),
    "teacher": dict(hair="#6b3a2a", skin="#e0a878", shirt="#8e4a8a", pants="#3b3b4f", style="bun", glasses=True, shoes="#2b2230"),
    "pupil": dict(hair="#e0b84a", skin="#f6d3b3", shirt="#2f9e6b", pants="#3b4a6b", style="pony", shoes="#f4f4f4", short=3),
    "coach": dict(hair="#2a2230", skin="#c98f5d", shirt="#e8433f", pants="#2b2f36", style="short", hat="cap2", stache="#2a2230", shoes="#f4f4f4"),
    "barista": dict(hair="#5a3a24", skin="#f1c9a0", shirt="#6b4a2e", pants="#2b2f36", style="long", apron=True, shoes="#2b2230"),
    "newsie": dict(hair="#9a9aa4", skin="#e0a878", shirt="#7a5a3c", pants="#3a3e46", style="short", hat="cap", glasses=True, vest="#4a8fd1", shoes="#2b2230"),
    "hiker": dict(hair="#7a3a22", skin="#d9a373", shirt="#d9822b", pants="#4a5a3a", style="short", hat="bucket", shoes="#5a3d25"),
    "librarian": dict(hair="#cfcfd6", skin="#f1c9a0", shirt="#2f6fa8", pants="#2f6fa8", style="bun", dress=True, glasses=True, shoes="#2b2230"),
    "clerk0": dict(hair="#5a3a24", skin="#f1c9a0", shirt="#d8527e", pants="#2b2f36", style="long", vest="#f4f4f4", shoes="#2b2230"),
    "clerk1": dict(hair="#2a2230", skin="#d9a373", shirt="#3f6fd1", pants="#2b2f36", style="short", vest="#f4f4f4", shoes="#2b2230"),
    "clerk2": dict(hair="#e0b84a", skin="#f6d3b3", shirt="#2f9e6b", pants="#3a3e46", style="pony", vest="#f4f4f4", shoes="#2b2230"),
    "clerk3": dict(hair="#9a9aa4", skin="#e0a878", shirt="#8e4a8a", pants="#2b2f36", style="short", glasses=True, vest="#f4f4f4", shoes="#2b2230"),
    "cook0": dict(hair="#4a3322", skin="#e0a878", shirt="#f8f8fb", pants="#3a3e46", style="short", hat="chef", apron=True, stache="#4a3322", shoes="#2b2230"),
    "cook1": dict(hair="#2a2230", skin="#f1c9a0", shirt="#f8f8fb", pants="#2b2f36", style="long", hat="chef", apron=True, shoes="#2b2230"),
    "guard": dict(hair="#2a2230", skin="#c98f5d", shirt="#2f3a5a", pants="#1f2638", style="short", hat="guard", vest="#2b2f3a", stache="#2a2230", shoes="#1a1a22"),
    "soldier": dict(hair="#3a2a22", skin="#d9a373", shirt="#5a7a3a", pants="#4a6a2e", style="short", hat="army", vest="#6b8a45", shoes="#2b2230"),
    "soldier2": dict(hair="#2a2230", skin="#c98f5d", shirt="#6a7a4a", pants="#54633a", style="short", hat="army", hatc="#6a7a4a", shoes="#2b2230"),
    "recruit": dict(hair="#e0b84a", skin="#f6d3b3", shirt="#6a8a4a", pants="#4a5a3a", style="short", hat="army", hatc="#6a8a4a", shoes="#2b2230"),
    "officer": dict(hair="#4a3322", skin="#e0a878", shirt="#2f4a3a", pants="#243a2e", style="short", hat="peak", hatc="#2f4a3a", stache="#4a3322", shoes="#10131c"),
    "sergeant": dict(hair="#2a2230", skin="#c98f5d", shirt="#5a6a3a", pants="#3f4a2a", style="short", hat="ranger", hatc="#6a5a2a", stache="#2a2230", shoes="#10131c"),
    "pilot": dict(hair="#5a3a24", skin="#f1c9a0", shirt="#4a6a9a", pants="#3a5a8a", style="short", hat="cap2", hatc="#2f3a5a", glasses=True, shoes="#2b2230"),
    "mechanic": dict(hair="#2a2230", skin="#d9a373", shirt="#6b7a8a", pants="#4a5a6a", style="short", hat="cap", hatc="#8a929c", vest="#f28c28", stache="#4a3322", shoes="#2b2230"),
    "medic": dict(hair="#7a3a22", skin="#f1c9a0", shirt="#f4f4f4", pants="#5a7a3a", style="pony", hat="army", hatc="#6b8a45", vest="#e8433f", shoes="#2b2230"),
    "ranger": dict(hair="#7a3a22", skin="#e0a878", shirt="#5a8a4a", pants="#6b5a3a", style="short", hat="ranger", hatc="#7a6a3a", stache="#7a3a22", shoes="#5a3d25"),
    "camper": dict(hair="#2a2230", skin="#d9a373", shirt="#d9822b", pants="#3b4a6b", style="long", hat="bucket", hatc="#4a8a4a", shoes="#5a3d25"),
    "keeper": dict(hair="#5a3a24", skin="#f1c9a0", shirt="#c9b070", pants="#6b5a3a", style="pony", hat="cap", hatc="#c9b070", shoes="#5a3d25"),
    "keeper2": dict(hair="#2a2230", skin="#c98f5d", shirt="#7a9a5a", pants="#6b5a3a", style="short", hat="cap", hatc="#7a9a5a", stache="#2a2230", shoes="#5a3d25"),
    "vet": dict(hair="#6b3a2a", skin="#f6d3b3", shirt="#f8f8fb", pants="#3aa89a", style="bun", glasses=True, shoes="#f4f4f4"),
    "priest": dict(hair="#cfcfd6", skin="#f1c9a0", shirt="#2b2a36", pants="#2b2a36", style="short", dress=True, collar=True, glasses=True, shoes="#10131c"),
    "organist": dict(hair="#9a5a8a", skin="#e0a878", shirt="#8e4a8a", pants="#8e4a8a", style="bun", dress=True, shoes="#2b2230"),
    "parishioner": dict(hair="#8a4a2a", skin="#f1c9a0", shirt="#4a6a9a", pants="#4a6a9a", style="long", dress=True, shoes="#2b2230"),
    "waiter0": dict(hair="#2a2230", skin="#e0a878", shirt="#f8f8fb", pants="#1f2638", style="short", vest="#2b2f3a", stache="#2a2230", shoes="#10131c"),
    "waiter1": dict(hair="#7a3a22", skin="#f6d3b3", shirt="#f8f8fb", pants="#1f2638", style="pony", vest="#8a3a2a", shoes="#10131c"),
    "waiter2": dict(hair="#4a3322", skin="#d9a373", shirt="#f8f8fb", pants="#2b2f36", style="short", vest="#3f6fd1", shoes="#10131c"),
    "cust2": dict(hair="#7a3a22", skin="#d9a373", shirt="#f28c28", pants="#3b4a6b", style="short", glasses=True, shoes="#2b2230"),
}


def _ell(m, cx, cy, rx, ry):
    for y in range(24):
        for x in range(16):
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0:
                m.add((x, y))


def person(spec, d, frame):
    """d in 'dulr'; frame 0 idle, 1 and 2 the two steps."""
    if d == "r":
        return person(spec, "l", frame).mirror()
    sp = dict(spec)
    skin = sp["skin"]
    hair = sp["hair"]
    shirt = sp["shirt"]
    pants = sp["pants"]
    shoes = sp.get("shoes", "#2b2230")
    short = sp.get("short", 0)
    t = Img(16, 24)
    t.shadow(8, 22, 5, 1.6, 80)
    bob = 1 if frame in (1, 2) else 0
    top = short  # kids sit lower in the frame
    side = d == "l"

    # ---- legs
    ly = 17 + top
    if not side:
        lifts = {0: (0, 0), 1: (1, 0), 2: (0, 1)}[frame]
        for i, x in enumerate((5, 8)):
            lh = 4 - lifts[i] - (top and 1)
            col = pants
            if sp.get("dress"):
                col = skin
            t.rect(x, ly + 1, 3, max(lh, 1), col)
            t.rect(x, ly + 1 + max(lh, 1) - 1 + 0, 3, 2 if not lifts[i] else 1, shoes) if False else None
            t.rect(x, ly + max(lh, 1), 3, 2, shoes)
    else:
        sw = {0: (0, 0), 1: (-1, 1), 2: (1, -1)}[frame]
        for off, c in ((sw[0], shade(pants, 0.82)), (sw[1], pants)):
            col = skin if sp.get("dress") else c
            t.rect(6 + off, ly + 1, 3, 4 - (top and 1), col)
            t.rect(6 + off, ly + 4 - (top and 1), 4, 2, shoes)
    # ---- torso
    ty = 11 + top - bob + (0)
    tx0, tx1 = (4, 11) if not side else (5, 10)
    t.rect(tx0, ty, tx1 - tx0 + 1, 7 - (0), shirt)
    t.hline(tx0, ty, tx1 - tx0 + 1, shade(shirt, 1.2))
    t.hline(tx0, ty + 6, tx1 - tx0 + 1, shade(shirt, 0.8))
    if sp.get("dress"):
        for k in range(4):
            t.hline(tx0 - k // 2, ty + 7 + k, (tx1 - tx0 + 1) + (k // 2) * 2, shirt)
    if sp.get("overalls"):
        o = sp["overalls"]
        t.rect(tx0 + 1, ty + 3, tx1 - tx0 - 1, 4, o)
        t.vline(tx0 + 1, ty, 3, o)
        t.vline(tx1 - 1, ty, 3, o)
    if sp.get("apron"):
        t.rect(tx0 + 1, ty + 2, tx1 - tx0 - 1, 5, "#f8f8fb")
        t.hline(tx0 + 1, ty + 2, tx1 - tx0 - 1, "#dcdce4")
        t.rect(tx0 + 1, ty + 7, tx1 - tx0 - 1, 2, "#f8f8fb")
    if sp.get("vest"):
        v = sp["vest"]
        t.rect(tx0, ty + 1, 2, 6, v)
        t.rect(tx1 - 1, ty + 1, 2, 6, v)
        t.hline(tx0, ty + 4, tx1 - tx0 + 1, "#f4f4f4")
    # ---- arms
    swing = {0: (0, 0), 1: (1, -1), 2: (-1, 1)}[frame]
    if not side:
        for i, x in enumerate((3, 12)):
            ay = ty + 1 + swing[i]
            t.rect(x, ay, 1, 4, shade(shirt, 0.9) if not sp.get("vest") else shirt)
            t.px(x, ay + 4, skin)
    else:
        ax = 7 + swing[0]
        t.rect(ax, ty + 1, 2, 4, shade(shirt, 0.88))
        t.rect(ax, ty + 5, 2, 1, skin)
    # ---- head
    hy = 1 + top - bob
    head = set()
    _ell(head, 8, hy + 5, 5, 4.6) if not side else _ell(head, 8, hy + 5, 4.6, 4.6)
    for (x, y) in head:
        t.px(x, y, skin)
    for (x, y) in head:   # soft shading under the chin
        if y == hy + 9:
            t.px(x, y, shade(skin, 0.88))
    style = sp.get("style", "short")
    hair_px = set()
    for (x, y) in head:
        if d == "u":
            hair_px.add((x, y)) if y <= hy + 8 else None
        elif d == "d":
            if y <= hy + 3 or (x <= 3 and y <= hy + 6) or (x >= 12 and y <= hy + 6):
                hair_px.add((x, y))
            if y == hy + 4 and (x in (4, 5, 6, 10, 11)):
                hair_px.add((x, y))
        else:
            if y <= hy + 3 or x >= 9 and y <= hy + 8:
                hair_px.add((x, y))
            if y == hy + 4 and x >= 7:
                hair_px.add((x, y))
    if style == "long":
        for y in range(hy + 5, hy + 11):
            if d == "d":
                hair_px.add((3, y)); hair_px.add((12, y))
            elif d == "u":
                for x in range(3, 13):
                    hair_px.add((x, y))
            else:
                for x in (9, 10, 11):
                    hair_px.add((x, y))
    if style == "bun":
        if d != "l" or True:
            for (x, y) in ((7, hy - 1), (8, hy - 1), (9, hy - 1), (7, hy), (8, hy), (9, hy)) if d != "l" else ((10, hy), (11, hy), (10, hy + 1), (11, hy + 1)):
                hair_px.add((x, y))
    if style == "pony":
        if d == "u":
            for y in range(hy + 9, hy + 13):
                hair_px.add((8, y)); hair_px.add((7, y))
        elif d == "l":
            for y in range(hy + 5, hy + 12):
                hair_px.add((11, y)); hair_px.add((12, y))
        else:
            hair_px.add((12, hy + 5)); hair_px.add((12, hy + 6))
    for (x, y) in hair_px:
        t.px(x, y, hair)
    for (x, y) in hair_px:
        if (x + y) % 5 == 0:
            t.px(x, y, shade(hair, 1.2))
    # ---- face
    if d == "d":
        for x in (6, 10):
            t.px(x, hy + 6, OUT)
            t.px(x, hy + 7, OUT)
        t.px(5, hy + 8, "#f29a8e")
        t.px(11, hy + 8, "#f29a8e")
        t.px(8, hy + 8, shade(skin, 0.7))
        t.px(9, hy + 8, shade(skin, 0.7))
        if sp.get("glasses"):
            for x in (5, 6, 7, 9, 10, 11):
                t.px(x, hy + 5, "#3a3e46") if False else None
            t.frame(5, hy + 5, 3, 3, "#3a3e46") if False else None
            for x in (5, 6, 7):
                t.px(x, hy + 5, "#4a4f58"); t.px(x, hy + 8, "#4a4f58")
            for x in (9, 10, 11):
                t.px(x, hy + 5, "#4a4f58"); t.px(x, hy + 8, "#4a4f58")
        if sp.get("stache"):
            t.hline(6, hy + 8, 5, sp["stache"])
    elif d == "l":
        t.px(5, hy + 6, OUT)
        t.px(5, hy + 7, OUT)
        t.px(4, hy + 8, "#f29a8e")
        t.px(3, hy + 7, shade(skin, 0.8))
        if sp.get("glasses"):
            t.px(4, hy + 5, "#4a4f58"); t.px(4, hy + 8, "#4a4f58") if False else None
            t.px(3, hy + 6, "#4a4f58")
        if sp.get("stache"):
            t.hline(3, hy + 8, 3, sp["stache"])
    if sp.get("collar") and d == "d":
        t.rect(7, hy + 10, 2, 2, "#f8f8fb")
    # ---- hats
    hat = sp.get("hat")
    if hat:
        if hat == "straw":
            for x in range(1, 15):
                t.px(x, hy + 3, "#e9c46a")
            for x in range(2, 14):
                t.px(x, hy + 2, "#d9ac45")
            for y in range(hy - 1, hy + 2):
                t.hline(4, y, 8, "#f0d27a")
            t.hline(4, hy + 1, 8, "#b5472f")
        elif hat in ("cap", "cap2"):
            c = sp.get("hatc") or ("#f28c28" if hat == "cap" else "#3f6fd1")
            for y in range(hy, hy + 3):
                t.hline(3, y, 10, c)
            t.hline(4, hy - 1, 8, c)
            if d == "d":
                t.hline(3, hy + 3, 10, shade(c, 0.8))
            elif d == "l":
                t.hline(1, hy + 3, 7, shade(c, 0.8))
        elif hat == "hard":
            for y in range(hy, hy + 3):
                t.hline(3, y, 10, "#f2d02a")
            t.hline(4, hy - 1, 8, "#f2d02a")
            t.hline(2, hy + 3, 12, "#d1ae12")
            t.px(7, hy, "#fff2a0")
        elif hat == "chef":
            for y in range(hy - 2, hy + 3):
                t.hline(3, y, 10, "#fafafa")
            t.hline(4, hy - 3, 8, "#fafafa")
            t.hline(5, hy - 4, 6, "#fafafa")
            t.hline(3, hy + 3, 10, "#dcdce4")
            t.px(6, hy - 2, "#dcdce4"); t.px(9, hy - 1, "#dcdce4")
        elif hat == "guard":
            for y in range(hy, hy + 3):
                t.hline(3, y, 10, "#1f2638")
            t.hline(4, hy - 1, 8, "#1f2638")
            t.hline(2, hy + 3, 12, "#10131c")
            t.px(7, hy, "#f2c230"); t.px(8, hy, "#f2c230")
        elif hat == "bucket":
            c = sp.get("hatc") or "#f2c230"
            for y in range(hy, hy + 3):
                t.hline(3, y, 10, c)
            t.hline(4, hy - 1, 8, c)
            t.hline(2, hy + 3, 12, shade(c, 0.82))
        elif hat == "army":
            c = sp.get("hatc") or "#5a7a3a"
            for y in range(hy, hy + 3):
                t.hline(3, y, 10, c)
            t.hline(4, hy - 1, 8, c)
            t.hline(2, hy + 3, 12, shade(c, 0.7))
            t.px(5, hy, shade(c, 0.6)); t.px(9, hy + 1, shade(c, 0.6)); t.px(7, hy - 1, shade(c, 1.3))
            t.px(11, hy, shade(c, 1.3))
        elif hat == "beret":
            c = sp.get("hatc") or "#6a2a3a"
            for y in range(hy, hy + 2):
                t.hline(3, y, 11, c)
            t.hline(4, hy - 1, 9, c)
            t.hline(5, hy - 2, 5, c)
            t.hline(3, hy + 2, 10, shade(c, 0.75))
            t.px(10, hy, "#f2c230")
        elif hat == "ranger":
            c = sp.get("hatc") or "#7a6a3a"
            for y in range(hy - 1, hy + 2):
                t.hline(4, y, 8, c)
            t.hline(5, hy - 2, 6, c)
            t.hline(1, hy + 2, 14, shade(c, 0.85))
            t.hline(1, hy + 3, 14, shade(c, 0.65))
            t.hline(4, hy + 1, 8, "#f2c230") if False else None
        elif hat == "peak":
            c = sp.get("hatc") or "#2f3a5a"
            for y in range(hy - 1, hy + 2):
                t.hline(3, y, 10, c)
            t.hline(4, hy - 2, 8, c)
            t.hline(2, hy + 2, 12, "#10131c")
            t.px(7, hy, "#f2c230"); t.px(8, hy, "#f2c230")
    return t.outline(OUT)


# ------------------------------------------------------------------ animals
def dog(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.6)
    fur, dk = "#b8793f", "#8a5a2e"
    t.ellipse(6.5, 9, 5.5, 3.3, fur)
    t.ellipse(5.5, 8, 3, 1.6, shade(fur, 1.2))
    t.ellipse(11.5, 6, 3.2, 3, fur)
    t.rect(13, 6, 3, 3, "#e8c9a0")          # snout
    t.px(15, 6, "#2b2230"); t.px(15, 7, "#2b2230")
    t.px(12, 5, "#2b2230")
    t.rect(9, 3, 2, 4, dk)                  # floppy ear
    t.px(14, 9, "#f29a8e")                  # tongue
    t.rect(3, 11, 2, 4 - frame, dk)
    t.rect(6, 11, 2, 4, fur)
    t.rect(9, 11, 2, 4 - (1 - frame), dk)
    t.line(1, 7 + frame, 2, 8, dk)
    t.px(1, 6 + frame, dk)
    t.hline(6, 11, 4, "#f4e6d0")
    return t.outline(OUT)


def cat(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 5.5, 1.5)
    fur, dk = "#e0903a", "#b36a22"
    t.ellipse(7, 10, 5, 3.3, fur)
    for x in (4, 7, 10):
        t.vline(x, 8, 4, dk)
    t.ellipse(12, 7.5, 3, 2.8, fur)
    t.px(10, 4, fur); t.px(10, 5, fur); t.px(13, 4, fur); t.px(13, 5, fur)
    t.px(10, 4, dk) if False else None
    t.px(12, 7, "#2b2230")
    t.px(14, 8, "#f29a8e")
    t.rect(3, 12, 2, 2, dk)
    t.rect(10, 12, 2, 2, fur)
    curl = [(1, 9), (1, 8), (1, 7), (2, 6), (3, 6)] if frame == 0 else [(1, 9), (1, 8), (2, 7), (2, 6), (3, 5)]
    for (x, y) in curl:
        t.px(x, y, dk)
    return t.outline(OUT)


def chicken(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.4)
    t.ellipse(7, 9, 4.8, 3.8, "#f8f8f4")
    t.ellipse(6, 9, 2.5, 2, "#e4e4dc")
    t.ellipse(11, 5 + frame, 2.4, 2.4, "#f8f8f4")
    t.rect(11, 2 + frame, 2, 2, "#e8433f")
    t.px(13, 5 + frame, "#f28c28"); t.px(14, 5 + frame, "#f28c28")
    t.px(12, 5 + frame, "#2b2230")
    t.px(2, 6, "#e4e4dc"); t.px(2, 7, "#e4e4dc"); t.px(1, 7, "#e4e4dc")
    t.vline(6, 12, 3, "#f28c28"); t.vline(9, 12, 3, "#f28c28")
    return t.outline(OUT)


def duck(frame):
    t = Img(16, 16)
    t.ellipse(8, 11, 6.5, 2, "#ffffff80")  # ripple
    t.ellipse(7, 9, 4.6, 3.2, "#f6f0d8")
    t.ellipse(6, 9, 2.5, 1.8, "#e0d8b8")
    t.ellipse(11, 5, 2.4, 2.4, "#2f9e6b")
    t.hline(10, 7, 3, "#ffffff")
    t.rect(13, 5, 3, 2, "#f28c28")
    t.px(11, 4, "#2b2230")
    t.px(2, 8, "#e0d8b8"); t.px(2, 7, "#e0d8b8")
    return t.outline(OUT)


def bird(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 3, 1)
    t.ellipse(8, 9 - frame, 3.8, 3, "#5a8fd8")
    t.ellipse(7, 9 - frame, 2.2, 1.6, "#8fb6ee")
    t.ellipse(11, 7 - frame, 2.2, 2.2, "#5a8fd8")
    t.px(13, 7 - frame, "#f2c230"); t.px(14, 7 - frame, "#f2c230")
    t.px(11, 6 - frame, "#2b2230")
    t.line(4, 10 - frame, 1, 12 - frame, "#3f6fb8")
    t.vline(7, 12 - frame, 2 + frame, "#f28c28"); t.vline(9, 12 - frame, 2 + frame, "#f28c28")
    return t.outline(OUT)


def rabbit(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 5, 1.4)
    fur = "#e8e2d8"
    t.ellipse(7, 10 - frame, 4.8, 3.6, fur)
    t.ellipse(11, 7 - frame, 2.6, 2.4, fur)
    t.rect(10, 1 - frame, 2, 5, fur)
    t.rect(13, 2 - frame, 2, 4, fur)
    t.px(11, 3 - frame, "#f29a8e"); t.px(14, 4 - frame, "#f29a8e")
    t.px(12, 7 - frame, "#2b2230")
    t.px(13, 8 - frame, "#f29a8e")
    t.ellipse(2.5, 10, 1.6, 1.6, "#ffffff")
    t.rect(5, 13 - frame, 4, 2, "#cfc8bc")
    return t.outline(OUT)


def deer(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 6, 1.5)
    fur, dk = "#b9803f", "#8a5a2e"
    t.ellipse(7, 9, 5, 3.2, fur)
    t.ellipse(6, 10, 3, 1.4, "#f1dcb8")
    t.rect(10, 4, 2, 5, fur)
    t.ellipse(12, 4, 2.4, 2, fur)
    t.rect(13, 4, 2, 2, "#e8c9a0")
    t.px(14, 4, "#2b2230")
    t.px(11, 2, dk); t.px(10, 1, dk); t.px(12, 1, dk); t.px(13, 2, dk)
    t.rect(3, 11, 1, 4 - frame, dk); t.rect(5, 11, 1, 4, fur)
    t.rect(9, 11, 1, 4, fur); t.rect(11, 11, 1, 4 - (1 - frame), dk)
    t.px(2, 8, "#f6f0e0"); t.px(2, 9, "#f6f0e0")
    for x, y in ((5, 8), (7, 7), (9, 8)):
        t.px(x, y, "#f1dcb8")
    return t.outline(OUT)


def squirrel(frame):
    t = Img(16, 16)
    t.shadow(8, 14, 4, 1.2)
    fur, dk = "#b46b3a", "#8a4f28"
    t.ellipse(8, 10, 3.6, 3.2, fur)
    t.ellipse(8, 11, 2, 1.6, "#f1dcb8")
    t.ellipse(11, 7, 2.4, 2.4, fur)
    t.px(10, 4, dk); t.px(12, 4, dk)
    t.px(12, 6, "#2b2230")
    t.px(13, 7, "#2b2230")
    t.ellipse(4, 6 + frame, 2.6, 4.4, fur)
    t.ellipse(4, 5 + frame, 1.4, 3, "#d49a68")
    t.rect(7, 12, 2, 2, dk)
    t.rect(10, 12, 2, 2, dk)
    return t.outline(OUT)


ANIMALS = {"deer": deer, "squirrel": squirrel, "dog": dog, "cat": cat, "chicken": chicken, "duck": duck, "bird": bird, "rabbit": rabbit}


def characters():
    out = {}
    for name, spec in SPECS.items():
        for d in "dulr":
            for f in range(3):
                out["%s_%s%d" % (name, d, f)] = person(spec, d, f)
    return out


def animals():
    out = {}
    for name, fn in ANIMALS.items():
        for f in range(2):
            out["%s_%d" % (name, f)] = fn(f)
    return out
