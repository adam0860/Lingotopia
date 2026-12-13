"""The military base, its buildings, the church and the restaurant street (see maps_places.py)."""
import random

from maps import Map
from maps_places import Builder

GEAR = ["rifle", "pistol", "machine_gun", "sniper_rifle", "shotgun", "grenade", "grenade_launcher", "mortar", "cannon",
        "missile", "bullet", "ammo", "magazine_clip", "combat_knife", "bayonet", "helmet_army", "body_armor", "uniform",
        "combat_boots", "canteen", "compass", "radio_set", "night_vision", "gas_mask", "parachute", "binoculars"]

BW, BH = 72, 52
BASE_DOORS = {"barracks": (25, 30), "armory": (26, 44), "mess": (43, 30)}


def _fence_ring(b, gap=None):
    m = b.m
    for x in range(m.w):
        b.add("fence", x, 0)
        if gap is None or not (gap[0] <= x <= gap[1]):
            b.add("fence", x, m.h - 1)
    for y in range(1, m.h - 1):
        b.add("fencev", 0, y)
        b.add("fencev", m.w - 1, y)


def base():
    m = Map("base", BW, BH, default_zone="base")
    rnd = random.Random(71)
    for y in range(BH):
        for x in range(BW):
            if rnd.random() < 0.04:
                m.at(x, y, rnd.choice("pwy"))
    # the main road, the parade ground, the airfield, the motor pool, the range, the obstacle course
    m.rect(34, 23, 3, 28, "P")
    m.rect(35, 23, 1, 28, "Q")
    m.rect(22, 10, 28, 13, "K")
    m.rect(47, 3, 23, 22, "P")
    m.rect(47, 18, 23, 1, "Q")
    m.rect(48, 30, 22, 18, "L")
    m.rect(3, 3, 18, 13, "L")
    m.rect(3, 19, 18, 17, "d")
    m.rect(21, 12, 2, 2, "K")
    m.rect(21, 25, 14, 1, "K")           # to the west
    m.rect(37, 25, 11, 1, "K")           # to the east
    m.rect(8, 16, 1, 4, "K")
    m.rect(37, 32, 11, 2, "K")
    m.rect(14, 36, 1, 8, "K"); m.rect(14, 40, 21, 1, "K")
    # aprons and short paths in front of the doors
    for (dx, dy) in ((25, 30), (43, 30), (26, 44)):
        m.rect(dx - 2, dy + 1, 5, 2, "K")
    m.rect(25, 31, 10, 1, "K")
    m.rect(36, 31, 8, 1, "K")
    m.rect(26, 45, 9, 1, "K")
    b = Builder(m, 72)
    _fence_ring(b, gap=(34, 36))
    m.at(35, 51, "m")
    m.portal(35, 51, "avenue", 27, 9, "d")
    m.spawn = {"x": 35, "y": 50, "d": "u"}
    # the gate
    b.add("booth", 31, 47)
    b.add("barrier", 34, 47)
    b.add("sandbags", 28, 48); b.add("sandbags", 39, 48)
    b.add("sign_base", 38, 50)
    b.add("lamp", 33, 44); b.add("lamp", 37, 44)
    m.npc("sentry", 33, 47, "r", wander=0)
    # headquarters, the flag, the parade ground
    b.add("bld_hq", 32, 9)
    b.add("flagpole", 29, 13)
    m.npc("officer", 31, 14, "r", wander=0)
    for x in (41, 43):
        b.add("parade_s", x, 13)
    for y in (16, 18, 20):
        for x in (25, 27, 29, 31):
            b.add("parade", x, y)
        for x in (38, 40, 42, 44, 46):
            b.add("parade", x, y)
    m.npc("sergeant", 36, 16, "d", wander=0)
    b.add("lamp", 24, 11); b.add("lamp", 48, 11)
    # buildings
    b.add("bld_barracks", 22, 30)
    m.portal(25, 30, "barracks", 11, 12, "u")
    b.add("bld_barracks2", 22, 37)
    b.add("bld_mess", 40, 30)
    m.portal(43, 30, "mess", 10, 12, "u")
    b.add("bld_armory", 24, 44)
    m.portal(26, 44, "armory", 11, 12, "u")
    b.add("bld_clinic", 40, 38)
    m.npc("army_medic", 43, 40, "u", wander=0)
    b.add("bld_depot", 41, 46)
    b.add("supplies", 38, 46); b.add("supplies", 38, 44)
    b.add("ammo_crate", 30, 40); b.add("ammo_crate", 31, 40)
    b.add("fuel_drum", 33, 42); b.add("fuel_drum", 37, 42)
    # radio tent
    b.add("tent_army", 6, 47)
    b.add("radio_table", 10, 47)
    m.npc("radio_operator", 10, 48, "u", wander=0)
    b.add("sandbags", 5, 50); b.add("sandbags", 12, 50)
    # the firing range
    for x in (5, 8, 11, 14, 17):
        b.add("target", x, 5)
    for x in (4, 8, 12, 16):
        b.add("sandbags", x, 13)
    b.add("ammo_crate", 19, 14); b.add("ammo_crate", 3, 14)
    # the obstacle course
    for x in (5, 10, 15):
        b.add("obstacle", x, 24)
    for x in (5, 9, 13, 17):
        b.add("pullup", x, 31)
    b.add("sign_base", 20, 34)
    # the airfield
    b.add("bld_hangar", 48, 9)
    b.add("helicopter", 59, 12)
    b.add("fighter", 49, 16); b.add("fighter", 54, 16)
    b.add("cargo", 60, 22)
    b.add("radar", 67, 8)
    b.add("watchtower", 68, 14)
    b.add("fuel_drum", 57, 6); b.add("fuel_drum", 58, 6)
    m.npc("pilot", 56, 14, "d", wander=0)
    # the motor pool
    b.add("tank", 50, 37); b.add("tank", 54, 37)
    b.add("armored", 58, 37)
    b.add("jeep", 50, 43); b.add("jeep", 54, 43)
    b.add("mtruck", 59, 44)
    b.add("fuel_drum", 65, 37); b.add("fuel_drum", 66, 37)
    b.add("bld_depot", 64, 46)
    b.add("watchtower", 66, 32)
    m.npc("mechanic", 53, 40, "d", wander=0)
    # watch towers in the corners
    b.add("watchtower", 2, 50)
    b.freeze((35, 50))
    b.reserve_npcs()
    for y in (24, 28, 34, 40, 46):
        m.leaf_spots.append([35, y])
        b.occ.add((35, y))
    b.scatter(["tree", "pine", "bush"], (2, 2, 69, 49), 60, on="gpwy", margin=1)
    m.zone("firing_range", 3, 3, 18, 13)
    m.zone("obstacle_course", 3, 19, 18, 17)
    m.zone("parade_ground", 22, 10, 28, 13)
    m.zone("airfield", 47, 3, 23, 22)
    m.zone("motor_pool", 48, 30, 22, 18)
    b.seal()
    return m


def _interior(mid, w, h, zone, floor, door_x):
    m = Map(mid, w, h, fill="C", default_zone=zone)
    m.rect(1, 1, w - 2, 1, "M")
    m.rect(1, 2, w - 2, h - 3, floor)
    m.at(door_x, h - 1, "m")
    m.spawn = {"x": door_x, "y": h - 2, "d": "u"}
    return m


def barracks():
    m = _interior("barracks", 24, 14, "barracks", "Y", 11)
    m.portal(11, 13, "base", 25, 31, "d")
    b = Builder(m, 81)
    for y in (5, 10):
        for x in (3, 6, 9, 14, 17, 20):
            b.add("bunk", x, y)
            b.add("footlocker", x, y + 1)
    for x in (5, 12, 19):
        b.add("f_window", x, 1)
    b.add("f_plant", 1, 2); b.add("f_plant", 22, 2)
    m.npc("recruit", 11, 8, "d", wander=1)
    m.visitor("soldier", 21, 8, wander=1)
    return m


def armory():
    m = _interior("armory", 24, 14, "armory", "K", 11)
    m.portal(11, 13, "base", 26, 45, "d")
    b = Builder(m, 82)
    top = GEAR[:18]
    for i, g in enumerate(top):
        b.add("ex_" + g, 3 + i, 2)
    for i, g in enumerate(GEAR[18:]):
        b.add("ex_" + g, 8 + i, 6)
    b.add("ar_counter", 10, 9); b.add("ar_counter", 12, 9)
    m.npc("armorer", 11, 8, "d", wander=0)
    b.add("ammo_crate", 3, 10); b.add("ammo_crate", 4, 10); b.add("footlocker", 19, 10); b.add("ammo_crate", 20, 10)
    b.add("f_plant", 1, 2); b.add("f_plant", 22, 2)
    return m


def mess():
    m = _interior("mess", 22, 14, "mess_hall", "T", 10)
    m.portal(10, 13, "base", 43, 31, "d")
    b = Builder(m, 83)
    b.add("wcounter_mess", 3, 3); b.add("wcounter_mess", 5, 3)
    m.npc("cook_mess", 4, 2, "d", wander=0)
    b.add("menu_stand", 8, 3)
    b.add("cashier_desk", 12, 3)
    b.add("tip_jar", 15, 3)
    for x in (10, 17):
        b.add("f_window", x, 1)
    for x, y in ((3, 9), (9, 9), (15, 9), (3, 7)):
        b.add("m_table", x, y)
    for x, y in ((3, 10), (5, 10), (9, 10), (11, 10), (15, 10), (17, 10)):
        b.add("f_chair", x, y)
    b.add("f_plant", 1, 2); b.add("f_plant", 20, 2)
    m.visitor("soldier", 18, 6, wander=1)
    return m


def church():
    m = _interior("church", 24, 20, "church", "D", 11)
    m.rect(11, 2, 2, 17, "R")
    m.portal(11, 19, "avenue", 16, 9, "d")
    b = Builder(m, 84)
    b.add("altar", 10, 4)
    b.add("wall_cross", 11, 2)
    for x in (4, 7, 15, 18):
        b.add("stained_window", x, 2)
    b.add("pulpit", 7, 4)
    b.add("lectern", 15, 4)
    b.add("organ", 18, 5)
    for x, y in ((9, 6), (14, 6), (2, 3), (21, 3)):
        b.add("candle_stand", x, y)
    for y in (9, 11, 13, 15):
        for x in (3, 5, 7):
            b.add("pew", x, y)
        for x in (15, 17, 19):
            b.add("pew", x, y)
    b.add("bell_rope", 2, 17)
    b.add("donation_box", 21, 17)
    b.add("f_plant", 1, 2); b.add("f_plant", 22, 2)
    m.npc("priest", 11, 6, "d", wander=0)
    m.npc("organist", 19, 7, "l", wander=0)
    m.npc("parishioner", 9, 12, "r", wander=1)
    return m


# ================================================================= THE RESTAURANT STREET
ROW_DOORS = {"trattoria": 3, "steakhouse": 13, "bistro": 23, "curry": 33, "seafood": 43, "diner": 53}


def row():
    W, H = 62, 18
    m = Map("row", W, H, default_zone="row")
    rnd = random.Random(91)
    for y in range(H):
        for x in range(W):
            if rnd.random() < 0.05:
                m.at(x, y, rnd.choice("pwy"))
    m.rect(1, 9, W - 2, 2, "s")
    m.rect(1, 11, W - 2, 6, "K")
    b = Builder(m, 92)
    for sid, x0 in ROW_DOORS.items():
        b.add("bld_r_" + sid, x0, 8)
        m.portal(x0 + 3, 8, "r_" + sid, 10, 12, "u")
        b.add("menu_stand", x0 + 1, 10)
        b.add("round_table_blue" if x0 % 20 else "round_table_green", x0 + 4, 13)
        b.add("f_chair", x0 + 3, 13); b.add("f_chair", x0 + 6, 13)
    b.add("fountain", 24, 16)
    for x in (9, 19, 29, 39, 49, 58):
        b.add("lamp", x, 10)
    b.add("sign_row", 1, 10)
    m.at(31, 17, "m")
    m.portal(31, 17, "avenue", 49, 9, "d")
    m.spawn = {"x": 31, "y": 16, "d": "u"}
    m.visitor("cust0", 8, 12, wander=3)
    m.visitor("cust1", 38, 12, wander=3)
    m.visitor("cust2", 60, 15, wander=3)
    for x in (6, 16, 26, 36, 46, 56):
        m.leaf_spots.append([x, 10])
    b.freeze((31, 16))
    b.reserve_npcs()
    b.scatter(["tree", "bush"], (2, 2, 59, 6), 14, on="gpwy", margin=1)
    b.seal()
    return m


FLOORS = {"trattoria": "F", "steakhouse": "D", "bistro": "E", "curry": "R", "seafood": "T", "diner": "H"}
TABLES = {"trattoria": "round_table", "steakhouse": "round_table", "bistro": "round_table_blue",
          "curry": "round_table", "seafood": "round_table_blue", "diner": "round_table_green"}


def restaurant(sid):
    m = _interior("r_" + sid, 22, 14, sid, FLOORS[sid], 10)
    m.portal(10, 13, "row", ROW_DOORS[sid] + 3, 9, "d")
    b = Builder(m, 100 + len(sid))
    b.add("kpass_" + sid, 3, 3)
    m.npc("chef_" + sid, 3, 2, "d", wander=0)
    b.add("wcounter_" + sid, 8, 3)
    m.npc("waiter_" + sid, 9, 2, "d", wander=0)
    b.add("cashier_desk", 13, 3)
    b.add("tip_jar", 16, 3)
    b.add("drink_shelf", 19, 2)
    b.add("menu_stand", 6, 11)
    for x in (6, 12):
        b.add("f_window", x, 1)
    tab = TABLES[sid]
    for x, y in ((4, 7), (10, 7), (16, 7), (4, 10), (16, 10)):
        b.add(tab, x, y)
        b.add("f_chair", x - 1, y)
        b.add("f_chair", x + 2, y)
    b.add("f_plant", 1, 2); b.add("f_plant", 20, 2); b.add("f_plant", 20, 12)
    m.visitor("cust1" if len(sid) % 2 else "cust2", 12, 11, wander=1)
    return m
