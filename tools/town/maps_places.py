"""The second expansion of Lingo Town: the Avenue, the zoo, the aquarium and the nature reserve.
(maps_base.py has the military base, the church and the restaurants.)

Everything here is imported by maps.py, which adds the ground, the object kinds and the maps."""
import json
import os
import random
from collections import deque

import maps as M
from maps import Map, border_trees

HERE = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(os.path.dirname(os.path.dirname(HERE)), "assets", "town", "sprites.json")

# ---------------------------------------------------------------- ground
M.GROUND.update({
    "S": "savanna", "J": "jungle", "I": "snow", "U": "stone", "R": "redcarpet", "K": "concrete", "L": "gravel",
    "P": "tarmac", "Q": "tarmac_line", "H": "check_red", "T": "check_dark", "E": "check_blue", "D": "dark_wood",
    "O": "meadow", "Y": "pine_floor",
})

# ---------------------------------------------------------------- object kinds
_dims = None


def dims():
    global _dims
    if _dims is None:
        d = json.load(open(SPR))["s"]
        _dims = {k: (v["w"] // 16, v["h"] // 16) for k, v in d.items()}
    return _dims


def door_block(wt, ht):
    return ["X" * wt] * (ht - 1) + ["X" * (wt // 2) + "." + "X" * (wt // 2)]


def _k(name, sprite, concept=None, act=None, block=None):
    k = {"sprite": sprite, "concept": concept}
    if act:
        k["act"] = act
    if block:
        k["block"] = block
    M.KINDS[name] = k


# buildings you can enter have a door gap; the others are solid all over
for _n, _s, _c, _w, _h in (("bld_zoo", "bld_zoo", "zoo", 9, 5), ("bld_base", "bld_base", "military_base", 9, 5),
                           ("bld_wild", "bld_wild", "wildlife_park", 7, 5), ("bld_row", "bld_row", "restaurant", 9, 5),
                           ("bld_church", "bld_church", "church", 7, 7), ("bld_aquarium", "bld_aquarium", "aquarium", 7, 4),
                           ("bld_barracks", "bld_barracks", "barracks", 7, 4), ("bld_armory", "bld_armory", "armory", 5, 4),
                           ("bld_mess", "bld_mess", "mess_hall", 7, 4)):
    _k(_n, _s, _c, block=door_block(_w, _h))
for _sid in ("trattoria", "steakhouse", "bistro", "curry", "seafood", "diner"):
    _k("bld_r_" + _sid, "bld_r_" + _sid, {"curry": "curry_house", "seafood": "seafood_restaurant"}.get(_sid, _sid),
       block=door_block(7, 4))
_k("bld_barracks2", "bld_barracks", "barracks", block="all")
_k("bld_hq", "bld_hq", "headquarters", block="all")
_k("bld_depot", "bld_depot", "supply_depot", block="all")
_k("bld_clinic", "bld_clinic", None, block="all")
_k("bld_hangar", "bld_hangar", "hangar", block="all")
_k("bld_cabin", "bld_cabin", "log_cabin", block="all")

# the base
_k("tank", "p_tank", "tank", "do:drive", "all")
_k("armored", "p_armored", "armored_vehicle", "do:drive", "all")
_k("jeep", "p_jeep", "jeep", "do:drive", "all")
_k("mtruck", "p_mtruck", "military_truck", "do:drive", "all")
_k("helicopter", "p_helicopter", "helicopter", "do:fly", "all")
_k("fighter", "p_fighter", "fighter_jet", "do:fly", "all")
_k("cargo", "p_cargo", "cargo_plane", "do:fly", "all")
_k("radar", "p_radar", "radar")
_k("watchtower", "p_watchtower", "watchtower")
_k("flagpole", "p_flagpole", "flagpole", "do:flag")
_k("sandbags", "p_sandbags", "sandbag")
_k("target", "p_target", "target", "do:shoot")
_k("obstacle", "p_obstacle", "obstacle_course", "do:climb")
_k("pullup", "p_pullup", "obstacle_course", "do:exercise")
_k("bunk", "p_bunk", "bunk_bed", "do:clean", "all")
_k("footlocker", "p_footlocker", "footlocker")
_k("ammo_crate", "p_ammo_crate", "ammo_crate")
_k("fuel_drum", "p_fuel_drum", "fuel")
_k("barrier", "p_barrier", "gate", block="none")
_k("booth", "p_booth", "guard_post", "do:guard")
_k("parade", "p_parade", "parade_ground", "do:march", "none")
_k("parade_s", "p_parade", "parade_ground", "do:salute", "none")
_k("radio_table", "p_radio_table", "radio_set", "do:radio")
_k("supplies", "p_supplies", None)
_k("tent_army", "p_tent_army", "radio_tent", block="all")
_k("ar_counter", "cafe_counter", None, "npc:armorer")
for _g in ("rifle pistol machine_gun sniper_rifle shotgun grenade grenade_launcher mortar cannon missile bullet ammo "
           "magazine_clip combat_knife bayonet helmet_army body_armor uniform combat_boots canteen compass radio_set "
           "night_vision gas_mask parachute binoculars").split():
    _k("ex_" + _g, "ex_" + _g, _g)

# the zoo and the reserve
_k("acacia", "p_acacia", "tree")
_k("palm", "p_palm", "tree")
_k("fern", "p_fern", "plant")
_k("ice_rock", "p_ice_rock", "rock")
_k("igloo", "p_igloo", None, block="all")
_k("feeder", "p_feeder", "animal_food", "do:feed")
_k("zoo_train", "p_zoo_train", "zoo_train", "do:ride", "all")
_k("ticket_booth", "p_ticket_booth", "ticket_booth", "npc:ticket_seller", "all")
_k("kiosk_red", "p_kiosk_red", None, block="all")
_k("kiosk_blue", "p_kiosk_blue", None, block="all")
_k("campfire", "p_campfire", "campfire", "do:roast")
_k("canoe", "p_canoe", "canoe", "do:row", "none")
_k("dock", "p_dock", None, block="none")
_k("dive_board", "p_dive_board", None, "do:swim", "none")
_k("picnic_table", "p_picnic_table", "picnic_table", "do:picnic")
_k("fallen_log", "p_fallen_log", "log")
_k("cave", "p_cave", "cave", block="all")
_k("ranger_sign", "p_ranger_sign", "trail")
_k("info_board", "p_info_board", None)
_k("binocular_stand", "p_binocular_stand", "binoculars", "do:watch")
_k("aqua_plant", "p_aqua_plant", None)
_k("tent_orange", "p_tent_camp_orange", "tent", "do:camp", "all")
_k("tent_blue", "p_tent_camp_blue", "tent", "do:camp", "all")
_k("sign_zoo", "sign", "zoo")
_k("sign_wild", "sign", "wildlife_park")
_k("sign_base", "sign", "military_base")
_k("sign_church", "sign", "church")
_k("sign_row", "sign", "restaurant")

# the church
_k("pew", "p_pew", "pew", "sit")
_k("altar", "p_altar", "altar", "do:pray")
_k("wall_cross", "p_wall_cross", "cross", block="none")
_k("candle_stand", "p_candle_stand", "candle", "do:candle")
_k("bell_rope", "p_bell_rope", "bell", "do:bell")
_k("organ", "p_organ", "organ", "do:organ", "all")
_k("pulpit", "p_pulpit", "pulpit")
_k("lectern", "p_lectern", "bible")
_k("donation_box", "p_donation_box", "donation_box")
_k("stained_window", "p_stained_window", "stained_glass", block="none")

# the restaurants
_k("round_table", "p_round_table", "food_table", "do:dine", "all")
_k("round_table_blue", "p_round_table_blue", "food_table", "do:dine", "all")
_k("round_table_green", "p_round_table_green", "food_table", "do:dine", "all")
_k("menu_stand", "p_menu_stand", "menu", "do:menu")
_k("cashier_desk", "p_cashier_desk", "cash_register", "do:pay")
_k("tip_jar", "p_tip_jar", "tip_jar", "do:tip")
_k("drink_shelf", "p_drink_shelf", "shelf")
for _sid in ("trattoria", "steakhouse", "bistro", "curry", "seafood", "diner", "mess"):
    _npc = ("cook_mess" if _sid == "mess" else "waiter_" + _sid)
    _k("wcounter_" + _sid, "cafe_counter", None, "npc:" + _npc)
    if _sid != "mess":
        _k("kpass_" + _sid, "p_kitchen_pass", "kitchen_pass", "npc:chef_" + _sid)


# ---------------------------------------------------------------- the builder
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


class Builder:
    """Places things on a Map while keeping every walkable tile connected, so the map checks pass."""

    def __init__(self, m, seed):
        self.m = m
        self.rnd = random.Random(seed)
        self.blocked = [[m.g[y][x] in M.SOLID_GROUND for x in range(m.w)] for y in range(m.h)]
        self.occ = set()
        self.reach = None
        self.ref = None
        for o in m.objects:
            self._block(o["k"], o["x"], o["y"])

    def cells(self, kind, x, y):
        k = M.KINDS[kind]
        tw, th = dims()[k["sprite"]]
        b = k.get("block", "bottom")
        if b == "bottom":
            rows = ["." * tw] * (th - 1) + ["X" * tw]
        elif b == "all":
            rows = ["X" * tw] * th
        elif b == "none":
            rows = ["." * tw] * th
        else:
            rows = b
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                yield x + i, y - (th - 1) + j, ch == "X"

    def _block(self, kind, x, y):
        for cx, cy, solid in self.cells(kind, x, y):
            if solid and 0 <= cx < self.m.w and 0 <= cy < self.m.h:
                self.blocked[cy][cx] = True

    def add(self, kind, x, y):
        """Place without any checks (structure)."""
        self.m.put(kind, x, y)
        self._block(kind, x, y)

    def sync(self):
        """Recompute what is blocked from the ground and every object placed so far."""
        m = self.m
        self.blocked = [[m.g[y][x] in M.SOLID_GROUND for x in range(m.w)] for y in range(m.h)]
        for o in m.objects:
            self._block(o["k"], o["x"], o["y"])

    def freeze(self, ref):
        self.sync()
        self.ref = ref
        self.reach = self._bfs(ref)

    def reserve_npcs(self):
        for n in self.m.npcs:
            self.occ.add((n["x"], n["y"]))
        for a in self.m.animals:
            self.occ.add((a["x"], a["y"]))

    def seal(self, kind="bush"):
        """Fills walkable pockets that cannot be reached (behind the border trees) with bushes."""
        m = self.m
        self.sync()
        self.reach = self._bfs(self.ref)
        for y in range(m.h):
            for x in range(m.w):
                if not self.blocked[y][x] and (x, y) not in self.reach and m.g[y][x] != "C":
                    m.put(kind, x, y)
                    self.blocked[y][x] = True

    def _bfs(self, start):
        m = self.m
        seen = {start}
        q = deque([start])
        while q:
            x, y = q.popleft()
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m.w and 0 <= ny < m.h and (nx, ny) not in seen and not self.blocked[ny][nx]:
                    seen.add((nx, ny))
                    q.append((nx, ny))
        return seen

    def put(self, kind, x, y, on=None, margin=0):
        """Place a decoration if it fits: in bounds, on free tiles of `on` ground (if given), not on a reserved
        tile, and without cutting any walkable tile off.  Returns True when placed."""
        m = self.m
        cs = list(self.cells(kind, x, y))
        for cx, cy, solid in cs:
            if not (2 <= cx < m.w - 2 and 2 <= cy < m.h - 3):
                return False
            if solid:
                if self.blocked[cy][cx] or (cx, cy) in self.occ:
                    return False
                if on is not None and m.g[cy][cx] not in on:
                    return False
                if (cx, cy) not in self.reach:
                    return False
                # keep a gap round it so paths never pinch shut
                for ax in range(-margin, margin + 1):
                    for ay in range(-margin, margin + 1):
                        if (cx + ax, cy + ay) in self.occ:
                            return False
        newly = [(cx, cy) for cx, cy, s in cs if s]
        for cx, cy in newly:
            self.blocked[cy][cx] = True
        after = self._bfs(self.ref)
        want = self.reach - set(newly)
        if after != want:
            for cx, cy in newly:
                self.blocked[cy][cx] = False
            return False
        self.reach = after
        m.put(kind, x, y)
        return True

    def scatter(self, kinds, box, count, on=None, margin=1, tries=60):
        """Place up to `count` random decorations of the given kinds inside box (x0, y0, x1, y1)."""
        x0, y0, x1, y1 = box
        n = 0
        for _ in range(count * tries):
            if n >= count:
                break
            k = self.rnd.choice(kinds)
            if self.put(k, self.rnd.randint(x0, x1), self.rnd.randint(y0, y1), on, margin):
                n += 1
        return n

    def keep(self, x, y):
        """Reserve a tile (a gate, a doorstep) so nothing is placed on or next to it."""
        self.occ.add((x, y))

    def free_tiles(self, box, water=False):
        x0, y0, x1, y1 = box
        out = []
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if water:
                    if self.m.g[y][x] == "W" and (x, y) not in self.occ:
                        out.append((x, y))
                elif (x, y) in self.reach and (x, y) not in self.occ and self.m.g[y][x] not in "rlc":
                    out.append((x, y))
        return out

    def animal(self, kind, box, wander=3, water=False):
        tiles = self.free_tiles(box, water)
        if not tiles:
            raise ValueError("no room for %s in %s" % (kind, box))
        x, y = self.rnd.choice(tiles)
        self.occ.add((x, y))
        self.m.animal(kind, x, y, wander=wander, water=water)

    def animals(self, spec, box, wander=3, water=False):
        for kind in spec:
            self.animal(kind, box, wander, water)


def fenced(b, x0, y0, x1, y1, floor, gate_row=None, gate_x=None, fill=True):
    """A fenced habitat: floor inside, fence round it, a two-tile gap at (gate_x, gate_row)."""
    m = b.m
    if fill:
        m.rect(x0 + 1, y0 + 1, x1 - x0 - 1, y1 - y0 - 1, floor)
    for x in range(x0, x1 + 1):
        for y in (y0, y1):
            if y == gate_row and gate_x <= x <= gate_x + 1:
                continue
            b.add("fence", x, y)
    for y in range(y0 + 1, y1):
        for x in (x0, x1):
            b.add("fencev", x, y)


# ================================================================= THE AVENUE
AW, AH = 62, 26
AV_DOORS = {"zoo": (6, 8), "church": (16, 8), "base": (27, 8), "wild": (38, 8), "row": (49, 8)}


def avenue():
    m = Map("avenue", AW, AH, default_zone="avenue")
    rnd = random.Random(21)
    for y in range(AH):
        for x in range(AW):
            if rnd.random() < 0.05:
                m.at(x, y, rnd.choice("pwy"))
    # the pavements and the road
    m.rect(0, 9, AW, 2, "s")
    m.rect(0, 11, AW, 1, "u")
    m.rect(0, 12, AW, 1, "r")
    m.rect(0, 13, AW, 1, "l")
    m.rect(0, 14, AW, 1, "r")
    m.rect(0, 15, AW, 1, "n")
    m.rect(0, 16, AW, 1, "s")
    for cx in (21, 44):
        m.rect(cx, 12, 2, 3, "c")
    b = Builder(m, 22)
    # the five great buildings, doors at the bottom
    b.add("bld_zoo", 2, 8)
    b.add("bld_church", 13, 8)
    b.add("bld_base", 23, 8)
    b.add("bld_wild", 35, 8)
    b.add("bld_row", 45, 8)
    for name, (dx, dy) in AV_DOORS.items():
        m.portal(dx, dy, {"zoo": "zoo", "church": "church", "base": "base", "wild": "wild", "row": "row"}[name],
                 {"zoo": 33, "church": 11, "base": 35, "wild": 38, "row": 31}[name],
                 {"zoo": 49, "church": 18, "base": 50, "wild": 53, "row": 16}[name], "u")
        b.keep(dx, dy + 1)
    # the way back to the town
    m.portal(0, 9, "town", 88, 11, "l")
    m.at(0, 9, "s")
    b.keep(1, 9)
    b.keep(1, 10)
    # signs and flower beds along the front
    for x, kind in ((11, "sign_zoo"), (21, "sign_church"), (33, "sign_base"), (43, "sign_wild"), (55, "sign_row")):
        b.add(kind, x, 10)
    for x in (5, 8, 20, 27, 31, 41, 44, 53):
        b.add("lamp", x, 10)
    for x in (12, 22, 34, 44):
        b.add("bush", x, 8)
    # the zoo train stop, the kiosks
    b.add("zoo_train", 3, 17)
    b.add("kiosk_red", 56, 22)
    b.add("kiosk_blue", 10, 22)
    # the park along the south
    m.rect(40, 19, 8, 3, "W")
    m.rect(39, 18, 10, 1, "a"); m.rect(39, 22, 10, 1, "a")
    m.rect(39, 19, 1, 3, "a"); m.rect(48, 19, 1, 3, "a")
    b.add("fountain", 25, 22)
    for x in (8, 18, 33, 52):
        b.add("bench", x, 17)
    for x in (13, 28, 49):
        b.add("lamp", x, 17)
    m.animal("duck", 42, 20, wander=2, water=True)
    m.animal("duck", 45, 21, wander=2, water=True)
    m.animal("swan", 44, 19, wander=2, water=True)
    for x, y in ((16, 20), (35, 21), (55, 19)):
        b.add("picnic_table", x, y)
    m.spawn = {"x": 3, "y": 10, "d": "r"}
    b.freeze((3, 10))
    m.visitor("cust1", 14, 10, wander=3)
    m.visitor("cust0", 30, 9, wander=3)
    m.visitor("cust2", 47, 10, wander=3)
    m.visitor("cust0", 24, 19, wander=3)
    b.reserve_npcs()
    b.scatter(["tree", "pine", "bush"], (3, 18, 58, 23), 26, on="gpwyO", margin=1)
    b.scatter(["bush"], (3, 3, 58, 7), 0)
    m.cars = [
        {"lane": 12, "dir": -1, "x": 50.0, "sprite": "car_red", "speed": 2.0},
        {"lane": 12, "dir": -1, "x": 15.0, "sprite": "car_blue", "speed": 1.8},
        {"lane": 14, "dir": 1, "x": 8.0, "sprite": "car_yellow", "speed": 2.2},
        {"lane": 14, "dir": 1, "x": 35.0, "sprite": "car_red", "speed": 2.0},
    ]
    for x in (6, 14, 24, 34, 48, 58):
        m.leaf_spots.append([x, 9])
    for x in (4, 12, 30, 52):
        m.leaf_spots.append([x, 16])
    m.zone("avenue", 0, 0, AW, AH)
    border_trees(m, skip=[(0, 8, 1, 17), (AW - 2, 8, AW - 1, 17)])
    b.seal()
    return m


# ================================================================= THE ZOO
ZW, ZH = 68, 52
ZOO_DOOR = (33, 50)
HAB = {
    "savanna": (2, 3, 21, 12), "jungle": (24, 3, 43, 12), "arctic": (46, 3, 65, 12),
    "aviary": (2, 17, 21, 26), "reptile": (24, 17, 43, 26), "farm": (2, 31, 21, 44),
}


def zoo():
    m = Map("zoo", ZW, ZH, default_zone="zoo")
    rnd = random.Random(31)
    m.rect(0, 0, ZW, ZH, "O")
    for y in range(ZH):
        for x in range(ZW):
            if rnd.random() < 0.04:
                m.at(x, y, rnd.choice("pwy"))
    # paths: two long strips, the lanes between the columns, the plaza and the way in
    m.rect(2, 13, 64, 4, "L")
    m.rect(2, 27, 64, 4, "L")
    m.rect(22, 3, 2, 43, "L")
    m.rect(44, 3, 2, 43, "L")
    m.rect(24, 31, 20, 15, "K")
    m.rect(32, 46, 4, 5, "L")
    m.at(33, 50, "m")
    b = Builder(m, 32)
    m.portal(33, 50, "avenue", 6, 9, "d")
    m.spawn = {"x": 33, "y": 49, "d": "u"}
    # habitats
    gx = {"savanna": 11, "jungle": 33, "arctic": 55, "aviary": 11, "reptile": 33, "farm": 11}
    fl = {"savanna": "S", "jungle": "J", "arctic": "I", "aviary": "O", "reptile": "a", "farm": "g"}
    for name, (x0, y0, x1, y1) in HAB.items():
        top = name in ("aviary", "reptile", "farm")
        gate_row = y0 if top else y1
        fenced(b, x0, y0, x1, y1, fl[name], gate_row, gx[name])
        m.rect(gx[name], gate_row, 2, 1, "L")
        for gxx in (gx[name], gx[name] + 1):
            b.keep(gxx, gate_row)
    # the aquarium building, its plaza
    m.rect(46, 17, 20, 10, "K")
    b.add("bld_aquarium", 52, 25)
    m.portal(55, 25, "aquarium", 12, 16, "u")
    b.keep(55, 26)
    b.add("kiosk_red", 60, 25)
    b.add("kiosk_blue", 48, 25)
    for x in (48, 50, 62, 64):
        b.add("bench", x, 20)
    # the plaza: ticket booth, signs
    b.add("ticket_booth", 28, 37)
    m.npc("ticket_seller", 30, 37, "d", wander=0)
    b.add("info_board", 36, 37)
    b.add("sign_zoo", 31, 44)
    for x, y in ((26, 33), (41, 33), (26, 43), (41, 43)):
        b.add("lamp", x, y)
    # the picnic lawn and the zoo train
    m.rect(46, 31, 20, 15, "g")
    b.add("zoo_train", 50, 41)
    b.add("kiosk_red", 58, 34)
    for x, y in ((50, 34), (54, 37), (60, 40), (63, 36)):
        b.add("picnic_table", x, y)
    for x, y in ((52, 44), (60, 44)):
        b.add("bench", x, y)
    # inside the habitats
    # -- savanna
    m.rect(14, 7, 6, 3, "a")
    m.rect(15, 8, 4, 1, "W")
    # -- arctic pool
    m.rect(51, 6, 10, 2, "W")
    m.rect(50, 5, 12, 4, "I")
    m.rect(51, 6, 10, 2, "W")
    # -- aviary pond
    m.rect(14, 21, 6, 2, "W")
    # -- reptile pond
    m.rect(28, 21, 8, 2, "W")
    # -- farm pond
    m.rect(15, 38, 4, 2, "W")
    b.add("feeder", 6, 6); b.add("feeder", 28, 6); b.add("feeder", 50, 10)
    b.add("feeder", 6, 24); b.add("feeder", 38, 24); b.add("feeder", 6, 42); b.add("feeder", 19, 34)
    # path markers
    for x, y in ((6, 14), (28, 14), (50, 14), (28, 28), (6, 28)):
        b.add("binocular_stand", x, y)
    for x in (4, 14, 26, 38, 48, 58):
        b.add("lamp", x, 13)
    for x in (4, 18, 40, 60):
        b.add("lamp", x, 27)
    b.freeze((33, 49))
    # people
    m.npc("zookeeper", 12, 15, "u", wander=0)
    m.npc("zookeeper2", 34, 15, "u", wander=0)
    m.npc("veterinarian", 12, 29, "d", wander=1)
    m.visitor("cust1", 30, 30, wander=3)
    m.visitor("cust0", 38, 14, wander=3)
    m.visitor("cust2", 56, 29, wander=3)
    b.reserve_npcs()
    # decorations
    b.scatter(["acacia"], (3, 4, 20, 11), 6, on="Sa", margin=1)
    b.scatter(["palm", "fern", "fern", "fern"], (25, 4, 42, 11), 22, on="J", margin=1)
    b.scatter(["ice_rock", "igloo"], (47, 4, 64, 11), 7, on="I", margin=1)
    b.scatter(["tree", "bush", "fern"], (3, 18, 20, 25), 9, on="O", margin=1)
    b.scatter(["ice_rock", "fern"], (25, 18, 42, 25), 10, on="a", margin=1)
    b.scatter(["tree", "bush"], (3, 32, 20, 43), 6, on="g", margin=1)
    b.scatter(["tree", "pine", "bush"], (3, 3, 65, 50), 36, on="gpwyO", margin=1)
    # animals
    b.animals(["lion", "cheetah", "elephant", "giraffe", "zebra", "rhino", "antelope", "ostrich", "meerkat", "kangaroo",
               "camel", "bison", "zebra"], (3, 4, 20, 11))
    b.animal("hippo", (15, 8, 18, 8), 1, water=True)
    b.animals(["tiger", "leopard", "monkey", "gorilla", "panda", "red_panda", "sloth", "koala", "peacock", "llama"],
              (25, 4, 42, 11))
    b.animals(["polar_bear", "wolf", "bear", "wolf"], (47, 4, 64, 11))
    b.animals(["penguin", "seal", "sea_lion", "otter", "penguin"], (51, 6, 60, 7), 2, water=True)
    b.animals(["flamingo", "flamingo", "owl", "parrot", "parrot", "eagle", "bird", "crow"], (3, 18, 20, 25))
    b.animals(["swan", "heron", "duck"], (14, 21, 19, 22), 2, water=True)
    b.animals(["python", "tortoise", "lizard", "lizard", "snake", "turtle", "frog"], (25, 18, 42, 25))
    b.animals(["crocodile", "crocodile"], (28, 21, 35, 22), 2, water=True)
    b.animals(["cow", "pig", "sheep", "horse", "goat", "donkey", "rooster", "turkey", "goose", "chicken", "chicken",
               "rabbit", "cat", "dog"], (3, 32, 20, 43))
    b.animals(["duck"], (15, 38, 18, 39), 1, water=True)
    for x in (6, 12, 30, 48, 60):
        m.leaf_spots.append([x, 15])
    m.zone("zoo", 0, 0, ZW, ZH)
    for name, (x0, y0, x1, y1) in HAB.items():
        m.zone({"farm": "zoo"}.get(name, name), x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    border_trees(m, skip=[(31, 48, 36, 51)])
    b.seal()
    return m


# ================================================================= THE AQUARIUM
def aquarium():
    W, H = 26, 18
    m = Map("aquarium", W, H, fill="C", default_zone="aquarium")
    m.rect(1, 1, 24, 1, "M")
    m.rect(1, 2, 24, 15, "E")
    m.at(12, 17, "m")
    m.portal(12, 17, "zoo", 55, 26, "d")
    m.spawn = {"x": 12, "y": 16, "d": "u"}
    # four long pools, two tiles deep so every animal is beside a walkable tile
    for x0, y0 in ((2, 4), (14, 4), (2, 10), (14, 10)):
        m.rect(x0, y0, 10, 2, "W")
    b = Builder(m, 41)
    for x in (3, 8, 15, 20):
        b.add("f_plant", x, 2)
    for x in (6, 18):
        b.add("f_window", x, 1)
    b.add("info_board", 11, 2)
    b.add("bench", 5, 8); b.add("bench", 17, 8)
    b.add("bench", 5, 13); b.add("bench", 17, 13)
    b.add("binocular_stand", 12, 8)
    m.npc("aq_keeper", 12, 9, "d", wander=1)
    b.freeze((12, 16))
    b.animals(["shark", "trout", "fish", "fish", "turtle"], (2, 4, 11, 5), 2, water=True)
    b.animals(["dolphin", "whale", "fish"], (14, 4, 23, 5), 2, water=True)
    b.animals(["jellyfish", "octopus", "starfish", "crab", "jellyfish"], (2, 10, 11, 11), 2, water=True)
    b.animals(["seal", "sea_lion", "penguin", "penguin"], (14, 10, 23, 11), 2, water=True)
    return m


# ================================================================= THE NATURE RESERVE
WW, WH = 76, 56
WILD_DOOR = (38, 54)


def wild():
    m = Map("wild", WW, WH, default_zone="wild")
    rnd = random.Random(51)
    for y in range(WH):
        for x in range(WW):
            r = rnd.random()
            if r < 0.07:
                m.at(x, y, rnd.choice("pwy"))
    # the meadow in the middle west
    m.rect(5, 12, 28, 16, "O")
    # the lake in the north east, with sand round it
    m.rect(49, 6, 24, 13, "a")
    m.rect(50, 7, 22, 11, "W")
    # paths
    m.rect(37, 28, 2, 26, "d")           # in from the gate
    m.rect(37, 12, 2, 16, "d")
    m.rect(38, 12, 11, 1, "d")           # east to the lake
    m.rect(6, 30, 32, 1, "d")            # west along the camp
    m.rect(38, 44, 28, 1, "d")           # east to the campsite
    m.rect(6, 20, 1, 11, "d")
    m.rect(44, 12, 17, 1, "x")           # the pier into the lake
    m.rect(52, 7, 1, 11, "x")            # a second pier across it
    m.rect(5, 8, 33, 1, "d")             # along the north of the meadow
    m.rect(37, 5, 1, 7, "d")
    # the campsite
    m.rect(44, 36, 28, 17, "g")
    m.rect(52, 42, 3, 3, "d")
    m.at(38, 54, "m")
    m.portal(38, 54, "avenue", 38, 9, "d")
    m.spawn = {"x": 38, "y": 53, "d": "u"}
    b = Builder(m, 61)
    # camp
    b.add("campfire", 53, 43)
    for x, y in ((50, 41), (56, 41)):
        b.add("fallen_log", x, y + 3)
    b.add("tent_orange", 48, 40); b.add("tent_blue", 60, 40); b.add("tent_orange", 66, 40)
    for x, y in ((48, 47), (58, 47), (64, 47)):
        b.add("picnic_table", x, y)
    b.add("bld_cabin", 46, 52)
    b.add("ranger_sign", 44, 46)
    b.add("info_board", 45, 44)
    m.npc("ranger", 52, 51, "d", wander=0)
    m.npc("camper", 54, 46, "u", wander=1)
    # the piers
    b.add("canoe", 47, 13)
    b.add("dive_board", 58, 12)
    b.add("dock", 60, 12)
    # the meadow and the lookouts
    for x, y in ((8, 14), (20, 14), (30, 14), (10, 26), (26, 26)):
        b.add("binocular_stand", x, y)
    b.add("sign_wild", 36, 50)
    b.add("cave", 30, 6)
    for x, y in ((10, 11), (24, 11), (14, 29), (26, 29)):
        b.add("fallen_log", x, y)
    b.freeze((38, 53))
    b.reserve_npcs()
    b.scatter(["tree", "pine"], (2, 2, 73, 53), 190, on="gpwyO", margin=1)
    b.scatter(["rock", "bush"], (2, 2, 73, 53), 40, on="gpwyO", margin=1)
    b.scatter(["pine", "tree"], (3, 30, 36, 52), 20, on="gpwy", margin=1)
    # animals
    meadow = (6, 13, 31, 26)
    b.animals(["deer", "deer", "elk", "elk", "moose", "hare", "hare", "rabbit", "rabbit", "boar", "fox", "badger"],
              meadow)
    b.animals(["bison", "mountain_goat", "lynx", "wolf", "wolf", "bear", "bear", "bear_cub", "raccoon", "skunk"],
              (3, 2, 36, 11))
    b.animals(["squirrel", "squirrel", "mouse", "mouse", "hedgehog", "bat", "woodpecker", "crow", "crow", "bird",
               "owl", "eagle", "fox", "wolf", "snake", "turtle", "frog", "frog", "butterfly", "butterfly", "bee", "bee",
               "ladybug", "spider", "snail", "snail"], (3, 30, 36, 52))
    b.animals(["squirrel", "deer", "goose", "seagull", "bird", "bird", "butterfly", "ladybug", "bee", "hare", "boar"],
              (39, 20, 72, 34))
    b.animals(["swan", "swan", "heron", "duck", "duck", "duck", "otter", "otter", "beaver", "beaver", "trout", "trout",
               "trout", "goose", "goose", "turtle"], (50, 7, 71, 17), 2, water=True)
    for y in (20, 32, 40, 48):
        m.leaf_spots.append([38, y])
        b.occ.add((38, y))
    m.zone("wild", 0, 0, WW, WH)
    m.zone("lake", 49, 6, 24, 13)
    m.zone("campsite", 44, 36, 28, 17)
    m.zone("forest", 0, 30, 38, 26)
    border_trees(m, skip=[(36, 52, 40, 55)])
    b.seal()
    return m


def maps():
    from maps_base import base, barracks, armory, mess, church, row, restaurant
    out = [avenue(), zoo(), aquarium(), wild(), base(), barracks(), armory(), mess(), church(), row()]
    out += [restaurant(s) for s in ("trattoria", "steakhouse", "bistro", "curry", "seafood", "diner")]
    return out
