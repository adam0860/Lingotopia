"""The places of Lingo Town, written as code that draws them.

Coordinates are tiles; (0, 0) is the top left. An object's (x, y) is its bottom-left tile and its
sprite grows up and to the right from there. build_maps.py turns this into assets/town/maps.json,
checks it and draws previews.
"""
import random

import mall_items

# ---------------------------------------------------------------- ground
GROUND = {
    "g": ["grass0", "grass1", "grass2", "grass3"], "p": "grass_fl_p", "w": "grass_fl_w", "y": "grass_fl_y",
    "d": "dirt", "s": "sidewalk", "n": "curb_n", "u": "curb_s", "r": "road", "l": "road_line", "c": "crosswalk",
    "a": "sand", "o": "soil", "W": ["water_0", "water_1"], "m": "mat", "k": "tile_kitchen", "f": "wood",
    "F": "wood2", "z": "carpet", "q": "shopfloor", "t": "tile", "M": "wall", "C": "wall_cap", "B": "wall_bath",
    "v": "void", "e": "field", "j": "court", "h": "hall", "x": "plank",
    "i": "mallfloor", "b": "foodfloor", "A": "arcadefloor", "G": "glass", "N": "mallwall",
}
SOLID_GROUND = set("MCBWvGN")

# ---------------------------------------------------------------- object kinds
# block: "bottom" (default, the bottom row), "all", "none", or explicit rows top to bottom
KINDS = {
    "tree": dict(sprite="tree", concept="tree"),
    "pine": dict(sprite="pine", concept="pine_tree"),
    "bush": dict(sprite="bush", concept="bush"),
    "mailbox": dict(sprite="mailbox", concept="mailbox"),
    "fence": dict(sprite="fence", concept="fence"),
    "fencev": dict(sprite="fencev", concept="fence"),
    "bench": dict(sprite="bench", concept="bench", act="sit"),
    "lamp": dict(sprite="lamp", concept="street_lamp"),
    "doghouse": dict(sprite="doghouse", concept="doghouse"),
    "coop": dict(sprite="coop", concept="chicken_coop"),
    "shed": dict(sprite="shed", concept="shed"),
    "rock": dict(sprite="rock", concept="rock"),
    "sign_flower": dict(sprite="sign", concept="street_flower"),
    "sign_market": dict(sprite="sign", concept="street_market"),
    "veg_carrot": dict(sprite="veg_carrot", concept="carrot_plant"),
    "veg_tomato": dict(sprite="veg_tomato", concept="tomato_plant"),
    "veg_cabbage": dict(sprite="veg_cabbage", concept="cabbage"),
    "leaf0": dict(sprite="leaf0", concept="leaves", act="leaf", block="none"),
    "leaf1": dict(sprite="leaf1", concept="leaves", act="leaf", block="none"),
    "bld_home": dict(sprite="bld_home", concept="house", block=["XXXXX", "XXXXX", "XXXXX", "XX.XX"]),
    "bld_blue": dict(sprite="bld_blue", concept="house", block="all"),
    "bld_pink": dict(sprite="bld_pink", concept="house", block="all"),
    "bld_store": dict(sprite="bld_store", concept="store",
                      block=["XXXXXXX", "XXXXXXX", "XXXXXXX", "XXX.XXX"]),
    # interior
    "f_bed": dict(sprite="f_bed", concept="bed", act="sleep", block="all"),
    "f_sofa": dict(sprite="f_sofa", concept="sofa", act="sit"),
    "f_armchair": dict(sprite="f_armchair", concept="armchair", act="sit"),
    "f_chair": dict(sprite="f_chair", concept="chair", act="sit"),
    "f_table": dict(sprite="f_table", concept="table"),
    "f_fridge": dict(sprite="f_fridge", concept="fridge", act="do:eat"),
    "f_stove": dict(sprite="f_stove", concept="stove", act="do:cook"),
    "f_counter": dict(sprite="f_counter", concept="counter"),
    "f_sink": dict(sprite="f_sink", concept="sink", act="do:wash"),
    "f_toilet": dict(sprite="f_toilet", concept="toilet"),
    "f_tub": dict(sprite="f_tub", concept="bathtub"),
    "f_basin": dict(sprite="f_basin", concept="washbasin"),
    "f_washer": dict(sprite="f_washer", concept="washing_machine"),
    "f_window": dict(sprite="f_window", concept="window", block="none"),
    "f_shelf": dict(sprite="f_shelf", concept=None),
    "f_shfridge": dict(sprite="f_shfridge", concept="fridge"),
    "f_shcounter": dict(sprite="f_shcounter", concept=None, act="npc:shopkeeper"),
    "f_crate_apple": dict(sprite="f_crate_apple", concept="apple"),
    "f_crate_orange": dict(sprite="f_crate_orange", concept="orange"),
    "f_crate_banana": dict(sprite="f_crate_banana", concept="banana"),
    # the second part of the town
    "bld_school": dict(sprite="bld_school", concept="school", block=["XXXXXXXXX"] * 4 + ["XXXX.XXXX"]),
    "bld_cafe": dict(sprite="bld_cafe", concept="cafe", block=["XXXXX"] * 3 + ["XX.XX"]),
    "kiosk": dict(sprite="kiosk", concept="news_stand", act="npc:newsagent"),
    "news_rack": dict(sprite="news_rack", concept="newspaper", act="do:news"),
    "goal": dict(sprite="goal", concept="goal", act="do:soccer"),
    "hoop": dict(sprite="hoop", concept="hoop", act="do:basketball"),
    "berry_bush": dict(sprite="berry_bush", concept="berry_bush", act="do:pick"),
    "camera_stand": dict(sprite="camera_stand", concept="camera", act="do:photo"),
    "sign_trail": dict(sprite="sign", concept="trail"),
    "sign_school": dict(sprite="sign", concept="street_school"),
    "school_desk": dict(sprite="school_desk", concept="school_desk", act="sit"),
    "blackboard": dict(sprite="blackboard", concept="blackboard", act="do:write", block="none"),
    "globe": dict(sprite="globe", concept="globe", act="do:study"),
    "easel": dict(sprite="easel", concept="easel", act="do:draw"),
    "mic_stand": dict(sprite="mic_stand", concept="microphone", act="do:sing"),
    "lunch_table": dict(sprite="lunch_table", concept="lunch_table", act="do:eat"),
    "locker": dict(sprite="locker", concept="locker"),
    "gym_mat": dict(sprite="gym_mat", concept="gym_mat", block="none"),
    "cafe_counter": dict(sprite="cafe_counter", concept=None, act="npc:barista"),
    "menu_board": dict(sprite="menu_board", concept="menu", act="do:order", block="none"),
    "bistro_table": dict(sprite="bistro_table", concept="cafe_table", act="do:drink"),
}
# the things you can buy: the same kinds, so a placed piece behaves like a fixed one
KINDS.update({
    "f_bookshelf": dict(sprite="f_bookshelf", concept="bookshelf", act="do:read"),
    "f_lamp": dict(sprite="f_lamp", concept="lamp"),
    "f_plant": dict(sprite="f_plant", concept="plant"),
    "f_tv": dict(sprite="f_tv", concept="tv", act="do:tv"),
    "f_tank": dict(sprite="f_tank", concept="fish_tank"),
    "f_rug": dict(sprite="f_rug", concept="rug", block="none"),
    "f_piano": dict(sprite="f_piano", concept="piano", act="do:piano"),
    "f_desk": dict(sprite="f_desk", concept="desk"),
    "f_sofa2": dict(sprite="f_sofa2", concept="sofa", act="sit"),
    "f_painting": dict(sprite="f_painting", concept="painting", block="none"),
    "f_clock": dict(sprite="f_clock", concept="clock", block="none"),
    "f_mirror": dict(sprite="f_mirror", concept="mirror", block="none"),
})
# the mall
KINDS.update({
    "bld_mall": dict(sprite="bld_mall", concept="mall", block=["XXXXXXXXXXX"] * 4 + ["XXXXX.XXXXX"]),
    "sign_mall": dict(sprite="sign", concept="street_mall"),
    "esc_up": dict(sprite="esc_up", concept="escalator", block=["X", "X", "."]),
    "esc_down": dict(sprite="esc_down", concept="escalator", block=["X", "X", "."]),
    "elevator": dict(sprite="elevator", concept="elevator", block=["XXX", "X.X"]),
    "fountain": dict(sprite="fountain", concept="fountain", block="all"),
    "m_rack": dict(sprite="m_rack", concept="rack", act="do:tryon"),
    "m_shoerack": dict(sprite="m_shoerack", concept="shelf", act="do:tryon"),
    "m_mannequin": dict(sprite="m_mannequin", concept="mannequin"),
    "m_books": dict(sprite="m_books", concept="bookshelf", act="do:read"),
    "m_case": dict(sprite="m_case", concept="shelf"),
    "m_info": dict(sprite="m_info", concept="info_desk", act="npc:info"),
    "m_table": dict(sprite="m_table", concept="food_table", act="do:dine", block="all"),
    "m_planter": dict(sprite="m_planter", concept="plant"),
})
for _i in range(4):
    KINDS["m_shelf%d" % _i] = dict(sprite="m_shelf%d" % _i, concept="shelf")
    KINDS["m_arcade%d" % _i] = dict(sprite="m_arcade%d" % _i, concept="arcade_machine", act="do:arcade")
for _c in ("red", "orange", "yellow", "blue", "purple", "pink", "white"):
    KINDS["fl_" + _c] = dict(sprite="fl_" + _c, concept="flower", act="bed:" + _c)


# one counter / stall / sign per mall shop, so each counter talks to its own clerk or cook
for _sid, _v in mall_items.SHOPS.items():
    _npc = ("cook_" if _v[1] == "cook" else "clerk_") + _sid
    KINDS["sign_" + _sid] = dict(sprite="sign_" + _sid, concept=_v[0], block="none")
    if _v[1] == "cook":
        KINDS["stall_" + _sid] = dict(sprite="stall_" + _sid, concept=None, act="npc:" + _npc)
    else:
        KINDS["counter_" + _sid] = dict(sprite="m_counter", concept=None, act="npc:" + _npc)


class Map:
    def __init__(self, mid, w, h, fill="g", default_zone=None):
        self.id, self.w, self.h = mid, w, h
        self.g = [[fill] * w for _ in range(h)]
        self.objects, self.npcs, self.animals, self.portals = [], [], [], []
        self.zones, self.slots, self.cars, self.leaf_spots = [], [], [], []
        self.spawn = None
        self.default_zone = default_zone

    def rect(self, x, y, w, h, ch):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.g[yy][xx] = ch

    def at(self, x, y, ch):
        self.g[y][x] = ch

    def put(self, kind, x, y):
        self.objects.append({"k": kind, "x": x, "y": y})

    def row(self, kind, x0, x1, y):
        for x in range(x0, x1 + 1):
            self.put(kind, x, y)

    def col(self, kind, x, y0, y1):
        for y in range(y0, y1 + 1):
            self.put(kind, x, y)

    def npc(self, nid, x, y, d="d", wander=0):
        self.npcs.append({"id": nid, "x": x, "y": y, "d": d, "wander": wander})

    def visitor(self, sprite, x, y, d="d", wander=2):
        self.npcs.append({"visitor": sprite, "x": x, "y": y, "d": d, "wander": wander})

    def animal(self, kind, x, y, wander=3, water=False):
        self.animals.append({"a": kind, "x": x, "y": y, "wander": wander, "water": water})

    def portal(self, x, y, to, tx, ty, d, via=None):
        p = {"x": x, "y": y, "to": to, "tx": tx, "ty": ty, "d": d}
        if via:
            p["via"] = via
        self.portals.append(p)

    def zone(self, zid, x, y, w, h):
        self.zones.append({"id": zid, "x": x, "y": y, "w": w, "h": h})

    def slot(self, sid, cat, x, y):
        self.slots.append({"id": sid, "cat": cat, "x": x, "y": y})

    def rows(self):
        return ["".join(r) for r in self.g]


def border_trees(m, skip=()):
    """Two-tile-thick ring of trees round the edge; `skip` is a list of (x0, y0, x1, y1) boxes left open."""
    def free(x, y):
        return not any(a <= x <= c and b <= y <= d for a, b, c, d in skip)
    for x in range(0, m.w, 2):
        for y in (1, m.h - 1):
            if free(x, y) and free(x + 1, y - 1):
                m.put("tree" if (x // 2) % 3 else "pine", x, y)
    for y in range(3, m.h - 2, 2):
        for x in (0, m.w - 2):
            if free(x, y) and free(x + 1, y - 1):
                m.put("tree" if (y // 2) % 3 else "pine", x, y)


# ================================================================= TOWN
def town():
    W, H = 90, 30
    m = Map("town", W, H, default_zone="street_flower")
    rnd = random.Random(4)
    # sprinkle flowers on the grass
    for y in range(H):
        for x in range(W):
            if rnd.random() < 0.05:
                m.at(x, y, rnd.choice("pwy"))
    # the main road: lane y13 runs west, y15 east, y14 is the centre line; sidewalks above and below
    m.rect(0, 12, W, 1, "u")
    m.rect(0, 13, W, 1, "r")
    m.rect(0, 14, W, 1, "l")
    m.rect(0, 15, W, 1, "r")
    m.rect(0, 16, W, 1, "n")
    for cx in (6, 26, 70):
        m.rect(cx, 13, 2, 3, "c")
    # sidewalk strip on the north side leads off to the paths
    # ---- the player's property (x 2..16, y 2..11)
    m.rect(7, 7, 1, 5, "d")           # path from the front door to the street
    m.rect(10, 2, 1, 6, "d")          # path round the side to the back garden
    m.row("fence", 2, 6, 11); m.row("fence", 8, 16, 11)
    m.row("fence", 2, 9, 2); m.row("fence", 11, 16, 2)
    m.col("fencev", 2, 3, 10); m.col("fencev", 16, 3, 10)
    m.put("bld_home", 5, 6)
    m.portal(7, 6, "house", 3, 8, "u")
    m.portal(10, 2, "backyard", 9, 12, "u")
    m.put("mailbox", 8, 10)
    for x, c in ((3, "red"), (4, "yellow"), (5, "pink")):
        m.put("fl_" + c, x, 9)
    m.put("fl_white", 11, 9); m.put("fl_blue", 12, 9)
    m.put("bush", 3, 4); m.put("bush", 3, 5); m.put("bush", 14, 4)
    m.put("bench", 13, 7)
    m.put("tree", 14, 6)
    m.animal("cat", 13, 9, wander=2)
    m.npc("grandma", 14, 9, "l", wander=0)
    # ---- the gardener's house and flower beds (x 17..23)
    m.put("bld_pink", 18, 6)
    for i, c in enumerate(("red", "orange", "yellow", "blue", "purple", "pink", "white")):
        m.put("fl_" + c, 17 + i, 9)
    m.npc("gardener", 20, 10, "u", wander=0)
    m.put("bush", 23, 7); m.put("bush", 17, 7)
    # ---- the store (x 25..31), its front door at (28, 6)
    m.put("bld_store", 25, 6)
    m.rect(28, 7, 1, 5, "s")
    m.rect(24, 8, 8, 1, "s")
    m.portal(28, 6, "store", 7, 9, "u")
    m.put("bush", 24, 7); m.put("bush", 32, 7)
    m.put("sign_market", 24, 11)
    m.put("sign_flower", 1, 11)
    # ---- the park and its pond (x 34..42)
    m.rect(36, 4, 4, 4, "W")
    m.rect(35, 3, 6, 1, "a"); m.rect(35, 8, 6, 1, "a")
    m.rect(35, 4, 1, 4, "a"); m.rect(40, 4, 1, 4, "a")
    m.put("bench", 36, 10); m.put("bench", 39, 10)
    m.put("tree", 34, 3); m.put("tree", 34, 10); m.put("tree", 42, 10)
    m.put("lamp", 38, 9)
    m.put("rock", 41, 9)
    m.animal("duck", 37, 5, wander=2, water=True); m.animal("duck", 39, 6, wander=2, water=True)
    m.animal("rabbit", 38, 10, wander=3); m.animal("bird", 35, 9, wander=4)
    m.npc("fisherman", 41, 6, "l", wander=0)
    # ---- street furniture along the north sidewalk
    for x in (18, 22, 33):
        m.put("lamp", x, 11)
    m.npc("street_cleaner", 15, 12, "d", wander=0)
    # ---- south of the road: the builder's lot (x 3..13)
    m.put("shed", 5, 20)
    m.put("rock", 9, 21); m.put("rock", 11, 22); m.put("rock", 4, 24)
    m.put("tree", 12, 26)
    m.rect(7, 17, 1, 10, "d")
    m.npc("builder", 8, 21, "l", wander=0)
    # ---- the farm pen (x 15..23)
    m.row("fence", 15, 18, 18); m.row("fence", 20, 23, 18); m.row("fence", 15, 23, 25)
    m.rect(19, 17, 1, 2, "d")
    m.col("fencev", 15, 19, 24); m.col("fencev", 23, 19, 24)
    m.rect(16, 19, 7, 6, "d")
    m.put("coop", 19, 21)
    m.animal("chicken", 17, 23, wander=2); m.animal("chicken", 21, 23, wander=2); m.animal("chicken", 18, 24, wander=2)
    m.npc("child", 24, 20, "l", wander=2)
    # ---- the neighbours south (x 27..33): a blue house, a dog
    m.put("bld_blue", 29, 21)
    m.put("doghouse", 34, 22)
    m.animal("dog", 33, 24, wander=3)
    m.put("bush", 28, 21); m.put("bush", 34, 21)
    m.row("fence", 26, 36, 27)
    m.put("bench", 38, 18)
    m.put("lamp", 40, 17)
    for x in (14, 24, 34):
        m.put("lamp", x, 17)
    m.put("sign_market", 37, 17)
    # ---- the news kiosk by the park (x 44..47)
    m.put("kiosk", 44, 10)
    m.npc("newsagent", 45, 9, "d", wander=0)
    m.put("news_rack", 47, 10)
    m.put("lamp", 48, 11)
    # ---- the school (x 49..57) and its yard
    m.put("bld_school", 49, 6)
    m.rect(53, 7, 1, 5, "s")
    m.rect(49, 8, 9, 1, "s")
    m.portal(53, 6, "school", 15, 13, "u")
    m.put("bush", 48, 7); m.put("bush", 58, 7)
    m.put("bench", 50, 10); m.put("bench", 56, 10)
    m.put("tree", 46, 4); m.put("tree", 59, 2)
    m.put("sign_school", 52, 11)
    m.npc("pupil", 55, 9, "l", wander=2)
    # ---- the cafe (x 60..64)
    m.put("bld_cafe", 60, 7)
    m.rect(62, 8, 1, 4, "s")
    m.portal(62, 7, "cafe", 5, 8, "u")
    m.put("bush", 59, 8); m.put("bush", 64, 9)
    m.put("lamp", 60, 11)
    # ---- the way to the trail (x 65)
    m.rect(65, 2, 1, 9, "d")
    m.rect(63, 11, 3, 1, "s")
    m.portal(65, 2, "trail", 19, 23, "u")
    m.put("sign_trail", 64, 10)
    # ---- the sports field (x 46..62) and the court (x 63..65)
    m.rect(46, 19, 17, 8, "e")
    m.rect(63, 19, 3, 8, "j")
    m.rect(53, 17, 2, 2, "s")
    m.row("fence", 46, 52, 18); m.row("fence", 55, 65, 18)
    m.row("fence", 46, 65, 27)
    m.col("fencev", 45, 19, 26)
    m.put("goal", 47, 22); m.put("goal", 60, 22)
    m.put("hoop", 64, 21); m.put("hoop", 64, 26)
    m.put("bench", 49, 17); m.put("bench", 57, 17)
    m.npc("coach", 54, 20, "d", wander=0)
    m.visitor("cust1", 52, 24, wander=3)
    m.visitor("cust0", 58, 24, wander=3)
    m.put("lamp", 44, 17); m.put("lamp", 64, 17)
    # ---- the mall (x 74..84), its door at (79, 6)
    m.put("bld_mall", 74, 6)
    m.rect(79, 7, 1, 5, "s")
    m.rect(72, 8, 15, 1, "s")
    m.rect(70, 11, 19, 1, "s")
    m.portal(79, 6, "mall1", 31, 28, "u")
    m.put("bush", 73, 7); m.put("bush", 85, 7)
    m.put("bench", 75, 10); m.put("bench", 83, 10)
    m.put("lamp", 77, 11); m.put("lamp", 81, 11); m.put("lamp", 72, 11); m.put("lamp", 87, 11)
    m.put("sign_mall", 78, 10)
    m.put("tree", 70, 4); m.put("tree", 86, 3); m.put("tree", 68, 9)
    m.put("pine", 86, 9)
    m.at(89, 11, "s")                 # the way east, to the Avenue
    m.portal(89, 11, "avenue", 1, 9, "r")
    # a small park south of the road, east side
    m.put("bench", 72, 18); m.put("bench", 80, 18)
    m.put("tree", 70, 23); m.put("tree", 76, 25); m.put("pine", 84, 22); m.put("tree", 87, 26)
    m.put("lamp", 74, 17); m.put("lamp", 84, 17); m.put("lamp", 69, 17)
    m.put("rock", 79, 24)
    m.animal("rabbit", 78, 21, wander=3); m.animal("bird", 82, 20, wander=4)
    m.visitor("cust2", 78, 9, wander=3)
    m.visitor("cust0", 82, 9, wander=3)
    # ---- the road itself: cars in both lanes
    m.cars = [
        {"lane": 13, "dir": -1, "x": 40.0, "sprite": "car_red", "speed": 2.2},
        {"lane": 13, "dir": -1, "x": 15.0, "sprite": "car_yellow", "speed": 1.8},
        {"lane": 15, "dir": 1, "x": 5.0, "sprite": "car_blue", "speed": 2.0},
        {"lane": 15, "dir": 1, "x": 28.0, "sprite": "car_red", "speed": 2.4},
        {"lane": 13, "dir": -1, "x": 62.0, "sprite": "car_blue", "speed": 2.0},
        {"lane": 15, "dir": 1, "x": 50.0, "sprite": "car_yellow", "speed": 2.1},
        {"lane": 13, "dir": -1, "x": 82.0, "sprite": "car_yellow", "speed": 1.9},
        {"lane": 15, "dir": 1, "x": 72.0, "sprite": "car_blue", "speed": 2.2},
    ]
    # leaves land on the pavements and the grass beside them
    for x in (3, 6, 9, 12, 19, 22, 27, 31, 35, 39, 41, 71, 76, 83):
        m.leaf_spots.append([x, 12])
    for x in (3, 6, 10, 13, 17, 21, 25, 29, 33, 37, 41):
        m.leaf_spots.append([x, 16])
    for p in ((6, 17), (12, 17), (20, 17), (30, 17)):
        m.leaf_spots.append(list(p))
    m.spawn = {"x": 7, "y": 9, "d": "d"}
    border_trees(m, skip=[(0, 11, 1, 17), (W - 2, 11, W - 1, 17), (64, 0, 66, 3)])
    # ---- zones (later ones win)
    m.zone("street_flower", 0, 0, 22, H)
    m.zone("street_market", 22, 0, 22, H)
    m.zone("street_school", 44, 0, 24, H)
    m.zone("street_mall", 68, 0, W - 68, H)
    m.zone("front_yard", 3, 3, 13, 8)
    m.zone("park", 34, 2, 9, 9)
    m.zone("schoolyard", 48, 7, 11, 5)
    m.zone("field", 45, 18, 23, 11)
    return m


# ================================================================= BACKYARD
def backyard():
    W, H = 20, 14
    m = Map("backyard", W, H, default_zone="backyard")
    rnd = random.Random(8)
    for y in range(H):
        for x in range(W):
            if rnd.random() < 0.05:
                m.at(x, y, rnd.choice("pwy"))
    m.rect(9, 8, 1, 6, "d")
    m.row("fence", 0, 8, 13); m.row("fence", 10, 19, 13)
    m.portal(9, 13, "town", 10, 3, "d")
    m.row("fence", 0, 19, 0)
    m.col("fencev", 0, 1, 12); m.col("fencev", 19, 1, 12)
    # vegetable patch
    m.rect(2, 3, 6, 4, "o")
    for i, k in enumerate(("veg_carrot", "veg_tomato", "veg_cabbage")):
        m.put(k, 2 + i, 4); m.put(k, 5 + i, 4)
        m.put(k, 2 + i, 6); m.put(k, 5 + i, 6)
    # the coop and the hens
    m.put("coop", 14, 5)
    m.animal("chicken", 13, 7, wander=2); m.animal("chicken", 16, 7, wander=2)
    # the dog
    m.put("doghouse", 16, 11)
    m.animal("dog", 14, 11, wander=3)
    m.put("shed", 3, 11)
    m.put("tree", 11, 4); m.put("pine", 17, 4)
    m.put("bush", 1, 8); m.put("bush", 1, 9)
    m.put("rock", 6, 9)
    m.animal("rabbit", 6, 11, wander=2)
    m.animal("bird", 11, 9, wander=4)
    m.spawn = {"x": 9, "y": 12, "d": "u"}
    return m


# ================================================================= STORE
def store():
    W, H = 16, 11
    m = Map("store", W, H, fill="q", default_zone="store")
    m.rect(0, 0, W, 1, "C"); m.rect(0, 1, W, 1, "M")
    m.rect(0, 0, 1, H, "C"); m.rect(W - 1, 0, 1, H, "C"); m.rect(0, H - 1, W, 1, "C")
    m.at(7, H - 1, "m")
    m.portal(7, H - 1, "town", 28, 7, "d")
    for x in (1, 2, 3, 4):
        m.put("f_shelf", x, 2)
    m.put("f_shfridge", 11, 2); m.put("f_shfridge", 12, 2)
    m.put("f_window", 6, 1); m.put("f_window", 9, 1)
    m.put("f_shcounter", 5, 5); m.put("f_shcounter", 7, 5)
    m.npc("shopkeeper", 6, 4, "d", wander=0)
    m.put("f_crate_apple", 12, 9); m.put("f_crate_orange", 13, 9); m.put("f_crate_banana", 14, 9)
    m.visitor("cust0", 3, 7, wander=2)
    m.visitor("cust1", 11, 6, wander=2)
    m.visitor("cust2", 10, 4, "d", wander=1)
    m.spawn = {"x": 7, "y": 9, "d": "u"}
    return m


# ================================================================= HOUSE
# One floor plan that grows to the right: level 1 is the left 14 columns, level 2 adds a study,
# level 3 a guest room. Furniture slots keep their ids, so a placed sofa stays put when you move up.
def house(level):
    W = {1: 14, 2: 20, 3: 26}[level]
    H = 11
    m = Map("house%d" % level, W, H, fill="C", default_zone="home")
    m.rect(1, 1, 12, 1, "M")
    # living room (x 1..6, y 2..4) and kitchen (x 1..6, y 6..8)
    m.rect(1, 2, 6, 3, "f")
    m.rect(1, 5, 4, 1, "M"); m.rect(5, 5, 2, 1, "f")
    m.rect(1, 6, 6, 3, "k")
    # bedroom (x 8..12, y 2..4), bathroom (x 8..12, y 6..8)
    m.rect(8, 2, 5, 3, "z")
    m.rect(8, 5, 5, 1, "B")
    m.rect(8, 6, 5, 3, "t")
    m.at(7, 4, "f"); m.at(7, 7, "k")
    # the way out: a mat in the bottom wall
    m.at(3, 9, "m")
    m.portal(3, 9, "town", 7, 7, "d")
    m.spawn = {"x": 3, "y": 8, "d": "u"}
    # kitchen
    m.put("f_fridge", 1, 6); m.put("f_counter", 2, 6); m.put("f_sink", 3, 6); m.put("f_stove", 4, 6)
    # bathroom
    m.put("f_tub", 8, 6); m.put("f_basin", 10, 6); m.put("f_toilet", 11, 6); m.put("f_washer", 12, 6)
    # bedroom
    m.put("f_bed", 11, 3)
    m.put("f_window", 9, 1)
    m.animal("cat", 5, 3, wander=2)
    # slots of the base house
    m.slot("a1", "wall", 2, 1); m.slot("a2", "wall", 5, 1)
    m.slot("w1", "wide", 3, 2)
    m.slot("f1", "floor", 1, 2); m.slot("f2", "floor", 6, 2); m.slot("f3", "floor", 6, 3)
    m.slot("a3", "wall", 11, 1)
    m.slot("f4", "floor", 8, 2); m.slot("f5", "floor", 10, 2)
    zones = [("living_room", 1, 2, 6, 3), ("kitchen", 1, 5, 6, 4), ("bedroom", 8, 2, 5, 3), ("bathroom", 8, 5, 5, 4)]
    if level >= 2:
        m.rect(13, 4, 1, 1, "z")          # door between bedroom and study
        m.rect(14, 1, 5, 1, "M")
        m.rect(14, 2, 5, 7, "F")
        m.put("f_window", 16, 1)
        m.put("f_bookshelf", 18, 2)
        m.slot("a4", "wall", 15, 1); m.slot("a5", "wall", 17, 1)
        m.slot("w2", "wide", 14, 2)
        m.slot("f6", "floor", 14, 6); m.slot("f7", "floor", 18, 5); m.slot("f8", "floor", 16, 7)
        zones.append(("study", 14, 2, 5, 7))
    if level >= 3:
        m.rect(19, 4, 1, 1, "F")
        m.rect(20, 1, 5, 1, "M")
        m.rect(20, 2, 5, 7, "z")
        m.put("f_bed", 23, 5)
        m.put("f_window", 21, 1)
        m.slot("a6", "wall", 22, 1); m.slot("a7", "wall", 24, 1)
        m.slot("f9", "floor", 20, 2); m.slot("f10", "floor", 20, 7); m.slot("f11", "floor", 24, 7)
        zones.append(("guest_room", 20, 2, 5, 7))
    for z in zones:
        m.zone(*z)
    return m



# ================================================================= SCHOOL
def school():
    W, H = 32, 15
    m = Map("school", W, H, fill="C", default_zone="hallway")
    # upper rooms: classroom, library, art room (y 2..5), a hallway (y 7..9), lower rooms (y 11..13)
    m.rect(1, 1, 30, 1, "M")
    m.rect(1, 2, 10, 4, "f")      # classroom
    m.rect(12, 2, 10, 4, "z")     # library
    m.rect(23, 2, 8, 4, "F")      # art room
    m.rect(1, 6, 30, 1, "M")
    for dx in (5, 16, 26):
        m.at(dx, 6, "h")
    m.rect(1, 7, 30, 3, "h")      # the hallway
    m.rect(1, 10, 30, 1, "M")
    m.rect(14, 10, 4, 1, "h")
    m.rect(1, 11, 12, 3, "q")     # cafeteria
    m.rect(14, 11, 4, 3, "h")     # lobby
    m.rect(19, 11, 12, 3, "F")    # gym
    m.at(13, 12, "h"); m.at(18, 12, "h")
    m.at(15, 14, "m")
    m.portal(15, 14, "town", 53, 7, "d")
    m.spawn = {"x": 15, "y": 13, "d": "u"}
    # classroom
    m.put("blackboard", 6, 1)
    m.put("f_window", 2, 1); m.put("f_window", 9, 1)
    m.put("f_desk", 3, 2)
    m.npc("teacher", 5, 2, "d", wander=0)
    for x in (2, 4, 6, 8):
        m.put("school_desk", x, 4)
    m.put("globe", 10, 3)
    m.npc("pupil2", 8, 2, "d", wander=0) if False else None
    # library
    for x in (13, 14, 15, 20, 21):
        m.put("f_bookshelf", x, 3)
    m.put("f_window", 17, 1)
    m.put("f_table", 17, 4)
    m.put("f_chair", 17, 3); m.put("f_chair", 19, 4)
    m.npc("librarian", 18, 3, "d", wander=0)
    # art and music room
    m.put("f_window", 26, 1)
    m.put("easel", 24, 3)
    m.put("f_piano", 27, 3)
    m.put("mic_stand", 25, 5)
    m.put("f_plant", 30, 3)
    # hallway: lockers and a few people
    for x in (2, 3, 8, 9, 12, 19, 20, 23, 29):
        m.put("locker", x, 8)
    m.visitor("cust0", 22, 9, wander=2)
    m.visitor("cust2", 10, 9, wander=2)
    # cafeteria
    for x in (2, 6, 10):
        m.put("lunch_table", x, 11)
        m.put("f_chair", x, 12); m.put("f_chair", x + 1, 12)
    m.put("f_window", 4, 10)
    # gym
    m.put("hoop", 21, 12); m.put("hoop", 29, 12)
    m.put("gym_mat", 24, 13); m.put("gym_mat", 26, 13)
    m.visitor("cust1", 25, 11, wander=2)
    for z in (("classroom", 1, 2, 10, 4), ("library", 12, 2, 10, 4), ("art_room", 23, 2, 8, 4),
              ("cafeteria", 1, 11, 12, 3), ("gym", 19, 11, 12, 3)):
        m.zone(*z)
    return m


# ================================================================= CAFE
def cafe():
    W, H = 12, 10
    m = Map("cafe", W, H, fill="C", default_zone="cafe")
    m.rect(1, 1, 10, 1, "M")
    m.rect(1, 2, 10, 7, "f")
    m.at(5, 9, "m")
    m.portal(5, 9, "town", 62, 8, "d")
    m.spawn = {"x": 5, "y": 8, "d": "u"}
    m.put("cafe_counter", 2, 3); m.put("cafe_counter", 4, 3)
    m.npc("barista", 3, 2, "d", wander=0)
    m.put("menu_board", 7, 1)
    m.put("f_window", 2, 1); m.put("f_window", 10, 1)
    m.put("f_plant", 10, 3)
    for x, y in ((3, 6), (7, 6), (9, 4)):
        m.put("bistro_table", x, y)
    for x, y in ((2, 6), (4, 6), (6, 6), (8, 6), (8, 4), (10, 4)):
        m.put("f_chair", x, y)
    m.visitor("cust1", 8, 7, wander=1)
    return m


# ================================================================= TRAIL
def trail():
    W, H = 40, 26
    m = Map("trail", W, H, default_zone="trail")
    rnd = random.Random(12)
    for y in range(H):
        for x in range(W):
            if rnd.random() < 0.06:
                m.at(x, y, rnd.choice("pwy"))
    # the stream, with a bridge
    m.rect(24, 0, 2, H, "W")
    m.rect(24, 8, 2, 2, "x")
    # the trail: up from the gate, west, north, then east over the bridge to the lookout and the lake
    m.rect(19, 16, 1, 9, "d")
    m.rect(10, 16, 10, 1, "d")
    m.rect(10, 8, 1, 9, "d")
    m.rect(10, 8, 15, 1, "d"); m.rect(10, 9, 14, 1, "d")
    m.rect(26, 8, 8, 1, "d"); m.rect(26, 9, 8, 1, "d")
    m.rect(33, 3, 1, 7, "d")
    m.rect(31, 3, 7, 4, "d")                 # the lookout
    m.rect(28, 13, 9, 7, "W")                # the lake
    m.rect(27, 12, 11, 1, "a"); m.rect(27, 20, 11, 1, "a")
    m.rect(27, 13, 1, 7, "a"); m.rect(37, 13, 1, 7, "a")
    m.rect(30, 10, 1, 2, "d")                # a path down to the shore
    m.rect(29, 11, 3, 1, "d")
    m.at(19, 24, "m")
    m.portal(19, 24, "town", 65, 3, "d")
    m.spawn = {"x": 19, "y": 23, "d": "u"}
    # the lookout
    m.put("camera_stand", 35, 5)
    m.put("sign_trail", 32, 4)
    m.put("bench", 35, 7) if False else None
    m.put("bench", 31, 6)
    m.put("rock", 36, 3)
    # the forest: berry bushes, rocks and a log of trees
    for x, y in ((6, 12), (7, 14), (13, 12), (14, 5), (5, 6)):
        m.put("berry_bush", x, y)
    m.put("rock", 8, 10); m.put("rock", 16, 13)
    m.put("bench", 12, 17)
    # trees, away from the paths and the water
    road = set()
    for yy in range(H):
        for xx in range(W):
            if m.g[yy][xx] in "dWxam":
                for ddx in range(-2, 3):
                    for ddy in range(-2, 3):
                        road.add((xx + ddx, yy + ddy))
    taken = {(o["x"], o["y"]) for o in m.objects}
    for y in range(3, H - 2, 3):
        for x in range(1, W - 2, 3):
            if rnd.random() < 0.55 and (x, y) not in road and (x + 1, y) not in road:
                if any(abs(x - tx) < 3 and abs(y - ty) < 2 for tx, ty in taken):
                    continue
                m.put("tree" if rnd.random() < 0.6 else "pine", x, y)
                taken.add((x, y))
    # creatures
    m.animal("deer", 7, 8, wander=3); m.animal("deer", 15, 10, wander=3)
    m.animal("squirrel", 12, 6, wander=3); m.animal("squirrel", 4, 14, wander=3)
    m.animal("rabbit", 21, 18, wander=3)
    m.animal("bird", 29, 7, wander=4)
    m.animal("duck", 31, 15, wander=2, water=True); m.animal("duck", 34, 17, wander=2, water=True)
    m.npc("hiker", 17, 16, "r", wander=0)
    for z in (("forest", 0, 0, 24, 8), ("forest", 0, 8, 9, 18), ("bridge", 23, 7, 4, 4), ("lake", 27, 11, 11, 11),
              ("lookout", 31, 2, 8, 6)):
        m.zone(*z)
    return m


# ================================================================= THE MALL
# Two floors, 64 x 30.  Shops along the top wall (8 wide, 9 apart), a wide concourse in the middle and
# shops along the bottom.  Escalators at x 14 and x 48 and the lift at x 59 join the floors at the same
# places, so you always arrive just below the one you took.
MW, MH = 64, 30
ESC_X = (14, 48)
LIFT_X = 59
ESC_Y = 18
TOP_SHOPS = ["clothes", "shoes", "electronics", "books", "toys", "sports", "pets"]


def _shop_ids(shop):
    role = mall_items.SHOPS[shop][1]
    return ("cook_" if role == "cook" else "clerk_") + shop


# what stands in each shop: (kind, local x, local y of the bottom row).  Local y 0 is the room's top row.
DRESS = {
    "clothes": [("m_shelf0", 0, 1), ("m_shelf0", 1, 1), ("m_shelf1", 2, 1), ("m_shelf1", 3, 1),
                ("m_rack", 0, 4), ("m_rack", 3, 4), ("m_rack", 0, 6), ("m_rack", 3, 6),
                ("m_mannequin", 6, 5), ("m_mannequin", 7, 5)],
    "shoes": [("m_shoerack", 0, 0), ("m_shoerack", 2, 0), ("m_shoerack", 0, 4), ("m_shoerack", 3, 4),
              ("m_shoerack", 0, 6), ("m_shoerack", 3, 6), ("f_chair", 6, 5), ("f_chair", 7, 5)],
    "electronics": [("m_shelf2", 0, 1), ("m_shelf2", 1, 1), ("m_shelf2", 2, 1), ("m_shelf2", 3, 1),
                    ("m_case", 0, 4), ("m_case", 3, 4), ("m_case", 0, 6), ("m_case", 3, 6), ("f_tv", 7, 5)],
    "books": [("m_books", 0, 1), ("m_books", 1, 1), ("m_books", 2, 1), ("m_books", 3, 1),
              ("m_books", 1, 5), ("m_books", 2, 5), ("m_books", 4, 5), ("m_books", 5, 5),
              ("f_armchair", 6, 7), ("f_plant", 0, 7)],
    "toys": [("m_shelf1", 0, 1), ("m_shelf1", 1, 1), ("m_shelf3", 2, 1), ("m_shelf3", 3, 1),
             ("m_case", 0, 4), ("m_case", 3, 4), ("m_shelf0", 1, 7), ("m_shelf0", 2, 7), ("m_shelf0", 5, 7)],
    "sports": [("m_shelf2", 0, 1), ("m_shelf2", 1, 1), ("m_shelf0", 2, 1), ("m_shelf0", 3, 1),
               ("m_rack", 0, 4), ("m_rack", 3, 4), ("m_case", 0, 6), ("m_case", 3, 6)],
    "pets": [("m_shelf3", 0, 1), ("m_shelf3", 1, 1), ("m_shelf3", 2, 1), ("m_shelf3", 3, 1),
             ("doghouse", 1, 5), ("m_case", 3, 5), ("f_tank", 6, 6)],
    "pharmacy": [("m_shelf2", 0, 1), ("m_shelf2", 1, 1), ("m_shelf2", 2, 1), ("m_shelf2", 3, 1),
                 ("m_case", 0, 4), ("m_case", 3, 4), ("f_chair", 6, 5), ("f_chair", 7, 5)],
    "jewelry": [("m_case", 0, 1), ("m_case", 2, 1), ("m_shelf1", 4, 1), ("m_case", 0, 4), ("m_case", 3, 4),
                ("m_mannequin", 7, 5)],
    "home": [("m_shelf3", 0, 1), ("m_shelf3", 1, 1), ("m_shelf0", 2, 1), ("m_shelf0", 3, 1),
             ("f_sofa", 0, 5), ("f_lamp", 3, 5), ("f_plant", 7, 6), ("f_table", 3, 6)],
    "gifts": [("m_shelf1", 0, 1), ("m_shelf1", 1, 1), ("m_shelf0", 2, 1), ("m_shelf0", 3, 1),
              ("m_case", 0, 4), ("m_case", 3, 4), ("m_planter", 7, 5), ("m_case", 0, 6)],
    "accessories": [("m_rack", 0, 1), ("m_rack", 2, 1), ("m_case", 0, 4), ("m_case", 3, 4),
                    ("m_mannequin", 7, 5), ("m_shelf2", 3, 6)],
}


def _mall_shell(mid, zone):
    m = Map(mid, MW, MH, fill="i", default_zone=zone)
    m.rect(0, 0, MW, 1, "C"); m.rect(0, 1, MW, 1, "N")
    m.rect(0, 0, 1, MH, "C"); m.rect(MW - 1, 0, 1, MH, "C"); m.rect(0, MH - 1, MW, 1, "C")
    return m


def _room(m, shop, x0, y0, rows, top):
    """A shop room 8 wide.  top=True: it hangs from the top wall (sign on y 1), open towards the
    concourse; top=False: it sits against the bottom wall behind a front wall (y0 - 1) with a doorway."""
    m.rect(x0, y0, 8, rows, "q")
    if not top:
        m.rect(x0, y0 - 1, 4, 1, "N"); m.rect(x0 + 4, y0 - 1, 3, 1, "q"); m.at(x0 + 7, y0 - 1, "N")
        m.put("sign_" + shop, x0, y0 - 1)
    else:
        m.put("sign_" + shop, x0 + 2, 1)
    npc = _shop_ids(shop)
    m.put("counter_" + shop, x0 + 5, y0 + 2)
    sprite_of = {"clerk": None}
    m.npc(npc, x0 + 5, y0 + 1, "d", wander=0)
    for kind, lx, ly in DRESS[shop]:
        m.put(kind, x0 + lx, y0 + ly)
    m.zone("shop_" + shop, x0, y0, 8, rows)


def _divider(m, x, y0, y1):
    for y in range(y0, y1 + 1):
        m.at(x, y, "C")


def mall1():
    m = _mall_shell("mall1", "mall1")
    for i, shop in enumerate(TOP_SHOPS):
        x0 = 1 + 9 * i
        _room(m, shop, x0, 2, 8, True)
        if i < 6:
            _divider(m, x0 + 8, 1, 9)
    # the pharmacy, bottom left
    _room(m, "pharmacy", 1, 22, 7, False)
    _divider(m, 9, 21, 28)
    # the arcade, bottom right
    m.rect(46, 22, 17, 7, "A")
    _divider(m, 45, 21, 28)
    m.rect(45, 21, 18, 1, "N")
    m.rect(50, 21, 5, 1, "A")
    m.zone("arcade", 46, 22, 17, 7)
    for i, x in enumerate(range(47, 62, 2)):
        m.put("m_arcade%d" % (i % 4), x, 24)
    for i, x in enumerate(range(48, 62, 2)):
        m.put("m_arcade%d" % ((i + 2) % 4), x, 28)
    m.put("m_arcade1", 47, 28)
    # the atrium: a fountain with benches
    m.put("fountain", 30, 14)
    for x, y in ((28, 13), (35, 13), (30, 16), (33, 16)):
        m.put("bench", x, y)
    for x in (6, 22, 40, 56):
        m.put("m_planter", x, 12)
    for x in (4, 26, 37, 52):
        m.put("m_planter", x, 20)
    for x in (ESC_X[0], ESC_X[1]):
        m.put("esc_up", x, ESC_Y)
        m.portal(x, ESC_Y, "mall2", x, ESC_Y + 1, "d", via="escalator")
    m.put("elevator", LIFT_X - 1, ESC_Y)
    m.portal(LIFT_X, ESC_Y, "mall2", LIFT_X, ESC_Y + 1, "d", via="elevator")
    # the entrance hall with the information desk and the guard
    m.put("m_info", 26, 24)
    m.npc("info", 27, 23, "d", wander=0)
    m.npc("guard", 36, 25, "l", wander=0)
    m.put("m_planter", 24, 28); m.put("m_planter", 39, 28)
    m.put("bench", 12, 24); m.put("bench", 12, 27); m.put("bench", 42, 24); m.put("bench", 42, 27)
    m.at(31, MH - 1, "m")
    m.portal(31, MH - 1, "town", 79, 7, "d")
    m.spawn = {"x": 31, "y": 27, "d": "u"}
    for sp, x, y in (("cust0", 20, 12), ("cust1", 44, 15), ("cust2", 8, 16), ("cust0", 36, 19), ("cust1", 52, 18),
                     ("cust2", 18, 26)):
        m.visitor(sp, x, y, wander=3)
    m.animal("bird", 33, 18, wander=4)
    return m


def mall2():
    m = _mall_shell("mall2", "mall2")
    food = list(mall_items.FOOD_SHOPS)
    m.rect(1, 6, 62, 11, "b")                 # the food court floor
    for i, shop in enumerate(food):
        x0 = 1 + 7 * i
        m.rect(x0, 2, 6, 4, "k")
        m.put("sign_" + shop, x0 + 1, 1)
        m.put("stall_" + shop, x0 + 1, 5)
        m.put("stall_" + shop, x0 + 3, 5)
        m.npc(_shop_ids(shop), x0 + 2, 4, "d", wander=0)
        m.zone("shop_" + shop, x0, 2, 6, 4)
        _divider(m, x0 + 6, 1, 5)
    m.rect(57, 2, 6, 4, "b")
    m.put("m_planter", 57, 5); m.put("m_planter", 62, 5); m.put("bench", 59, 4); m.put("bench", 61, 4)
    m.zone("food_court", 1, 6, 62, 11)
    # the opening onto the first floor's fountain
    m.rect(28, 11, 8, 6, "G")
    # tables
    for y in (9, 13):
        for x in (3, 10, 17, 24, 31, 38, 45, 52, 59):
            if y == 13 and x == 31:
                continue
            m.put("m_table", x, y)
    # shops along the bottom
    for i, shop in ((0, "jewelry"), (1, "home"), (2, "gifts")):
        _room(m, shop, 1 + 9 * i, 22, 7, False)
        _divider(m, 9 + 9 * i, 21, 28)
    _room(m, "accessories", 55, 22, 7, False)
    _divider(m, 54, 21, 28)
    # the lounge between them
    m.rect(28, 22, 26, 7, "F")
    m.zone("lounge", 28, 22, 26, 7) if False else None
    m.put("f_sofa", 30, 24); m.put("f_sofa2", 34, 24); m.put("f_tv", 38, 24)
    m.put("f_sofa2", 42, 24); m.put("f_sofa", 46, 24)
    m.put("m_planter", 29, 28); m.put("m_planter", 52, 28); m.put("f_rug", 36, 27)
    for x in (4, 22, 40, 56):
        m.put("m_planter", x, 20)
    for x in ESC_X:
        m.put("esc_down", x, ESC_Y)
        m.portal(x, ESC_Y, "mall1", x, ESC_Y + 1, "d", via="escalator")
    m.put("elevator", LIFT_X - 1, ESC_Y)
    m.portal(LIFT_X, ESC_Y, "mall1", LIFT_X, ESC_Y + 1, "d", via="elevator")
    m.spawn = {"x": 14, "y": 20, "d": "u"}
    for sp, x, y in (("cust0", 20, 7), ("cust1", 36, 8), ("cust2", 48, 11), ("cust0", 7, 11), ("cust1", 56, 15),
                     ("cust2", 24, 19), ("cust0", 44, 19)):
        m.visitor(sp, x, y, wander=3)
    return m


import maps_places  # noqa: E402  (adds the Avenue's ground, kinds and maps)


def all_maps():
    return [town(), backyard(), store(), house(1), house(2), house(3), school(), cafe(), trail(), mall1(), mall2()] \
        + maps_places.maps()
