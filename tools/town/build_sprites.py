#!/usr/bin/env python3
"""Draws every sprite of Lingo Town and writes assets/town/sprites.json.

    python3 tools/town/build_sprites.py            # writes the JSON
    python3 tools/town/build_sprites.py --preview  # also writes /tmp/town_sheet_*.png
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import art_chars
import art_school
import art_mall
import mall_items
import art_objects as o
import art_tiles
import art_tiles2
import art_places
import art_animals
import art_dining
import preview
from pix import encode

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "assets", "town", "sprites.json")


def all_sprites():
    s = {}
    s.update(art_tiles.tiles())
    s["tree"] = o.tree()
    s["pine"] = o.tree("pine")
    s["bush"] = o.bush()
    for name, col in o.FLOWER_COLORS.items():
        s["fl_" + name] = o.flowerbed(col)
    s["mailbox"] = o.mailbox()
    s["fence"] = o.fence()
    s["fencev"] = o.fence(True)
    s["bench"] = o.bench()
    s["lamp"] = o.lamp_post()
    s["car_blue"] = o.car("#3f6fd1")
    s["car_red"] = o.car("#e8433f")
    s["car_yellow"] = o.car("#f2c230")
    s["leaf0"] = o.leaves(0)
    s["leaf1"] = o.leaves(1)
    s["doghouse"] = o.doghouse()
    s["coop"] = o.coop()
    s["shed"] = o.shed()
    s["rock"] = o.rock()
    s["sign"] = o.sign()
    for k in ("carrot", "tomato", "cabbage"):
        s["veg_" + k] = o.veg(k)
    s["bld_home"] = o.building(5, 4, "#f1d9a0", "#b5473f", chimney=True)
    s["bld_blue"] = o.building(5, 4, "#9ec3e6", "#5b6572")
    s["bld_pink"] = o.building(5, 4, "#f4c2d0", "#8c4a3a")
    s["bld_store"] = o.building(7, 4, "#f6efe0", "#3f7cc0", awning=("#e8433f", "#fafafa"), sign="coin")
    # furniture and fittings
    s["f_bed"] = o.bed()
    s["f_sofa"] = o.sofa()
    s["f_sofa2"] = o.sofa("#4f7fb8")
    s["f_armchair"] = o.armchair()
    s["f_table"] = o.table()
    s["f_chair"] = o.chair()
    s["f_fridge"] = o.fridge()
    s["f_stove"] = o.stove()
    s["f_counter"] = o.counter()
    s["f_sink"] = o.counter(True)
    s["f_toilet"] = o.toilet()
    s["f_tub"] = o.bathtub()
    s["f_basin"] = o.basin()
    s["f_washer"] = o.washer()
    s["f_tv"] = o.tv()
    s["f_bookshelf"] = o.bookshelf()
    s["f_lamp"] = o.floor_lamp()
    s["f_plant"] = o.plant()
    s["f_rug"] = o.rug()
    s["f_painting"] = o.painting()
    s["f_clock"] = o.clock()
    s["f_mirror"] = o.mirror()
    s["f_piano"] = o.piano()
    s["f_desk"] = o.desk()
    s["f_tank"] = o.fishtank()
    s["f_window"] = o.window_decor()
    s["f_shelf"] = o.shop_shelf()
    s["f_shcounter"] = o.shop_counter()
    s["f_shfridge"] = o.fridge(shop=True)
    s["f_crate_apple"] = o.crate("apple")
    s["f_crate_orange"] = o.crate("orange")
    s["f_crate_banana"] = o.crate("banana")
    for n in ("apple", "bread", "milk", "cheese", "egg", "tomato", "banana", "cake", "water", "orange",
              "carrot", "carp", "trout", "goldfish", "boot", "broom", "can", "rod", "bike", "coin",
              "heart", "flowers"):
        s["i_" + n] = o.icon(n)
    s.update(art_school.sprites())
    s.update(art_mall.sprites({k: (v[3], v[4]) for k, v in mall_items.SHOPS.items()}))
    s.update(art_chars.characters())
    s.update(art_chars.animals())
    # the second expansion: base, park, zoo, church, restaurants
    s.update(art_tiles2.tiles())
    s.update(art_places.sprites())
    s.update(art_animals.animals())
    s.update(art_dining.icons())
    return s


def animal_names():
    return sorted(set(art_chars.ANIMALS) | set(art_animals.SPECS))


def main():
    sprites = all_sprites()
    # Right-facing people are the left-facing ones mirrored; the game does that itself.
    data = {"v": 1, "animals": animal_names(), "s": {k: encode(v) for k, v in sprites.items()
                          if not (len(k) > 3 and k[-2] == "r" and k[-3] == "_" and k[-1] in "012")}}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, separators=(",", ":"))
    print("%d sprites, %d KB" % (len(sprites), os.path.getsize(OUT) // 1024))
    if "--preview" in sys.argv:
        names = list(sprites)
        preview.sheet({k: sprites[k] for k in names if k.startswith(("bld", "tree", "pine", "f_", "i_"))}, cols=12, scale=3).save("/tmp/town_sheet_objects.png")


if __name__ == "__main__":
    main()
