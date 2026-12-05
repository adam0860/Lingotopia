#!/usr/bin/env python3
"""Builds assets/town/maps.json from maps.py, checks it, and draws previews.

    python3 tools/town/build_maps.py [--preview]     previews go to /tmp/town_maps/
"""
import json
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import maps as M

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "assets", "town", "maps.json")
SPR = os.path.join(ROOT, "assets", "town", "sprites.json")
CONTENT = os.path.join(ROOT, "assets", "town", "content.json")
DIRS = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}


def sprite_dims():
    d = json.load(open(SPR))["s"]
    return {k: (v["w"], v["h"]) for k, v in d.items()}


def variant(x, y, n):
    return ((x * 73 + y * 151) ^ (x * y)) % n


def kind_table(dims):
    out = {}
    for kid, k in M.KINDS.items():
        w, h = dims[k["sprite"]]
        tw, th = w // 16, h // 16
        b = k.get("block", "bottom")
        if b == "bottom":
            rows = ["." * tw] * (th - 1) + ["X" * tw]
        elif b == "all":
            rows = ["X" * tw] * th
        elif b == "none":
            rows = ["." * tw] * th
        else:
            rows = list(b)
            assert len(rows) == th and all(len(r) == tw for r in rows), kid
        e = {"sprite": k["sprite"], "w": tw, "h": th, "block": rows}
        if k.get("concept"):
            e["concept"] = k["concept"]
        if k.get("act"):
            e["act"] = k["act"]
        out[kid] = e
    return out


def cells(kinds, o):
    k = kinds[o["k"]]
    for j, row in enumerate(k["block"]):
        for i, ch in enumerate(row):
            yield (o["x"] + i, o["y"] - (k["h"] - 1) + j), ch == "X"


def emit(m, kinds):
    d = {
        "w": m.w, "h": m.h, "rows": m.rows(),
        "objects": [[o["k"], o["x"], o["y"]] for o in m.objects],
        "npcs": m.npcs, "animals": m.animals, "portals": m.portals, "zones": m.zones,
        "slots": m.slots, "cars": m.cars, "leaf": m.leaf_spots, "spawn": m.spawn,
        "defaultZone": m.default_zone,
    }
    return {k: v for k, v in d.items() if v not in (None, [], {})}


# ------------------------------------------------------------------ checks
def blocked_grid(m, kinds, extra_objects=()):
    blocked = [[False] * m.w for _ in range(m.h)]
    for y in range(m.h):
        for x in range(m.w):
            if m.g[y][x] in M.SOLID_GROUND:
                blocked[y][x] = True
    owners = {}
    errs = []
    for o in list(m.objects) + list(extra_objects):
        for (cx, cy), solid in cells(kinds, o):
            if not (0 <= cx < m.w and 0 <= cy < m.h):
                errs.append("%s: object %s at %d,%d sticks out of the map" % (m.id, o["k"], o["x"], o["y"]))
                continue
            if solid:
                if blocked[cy][cx] and (cx, cy) not in owners:
                    # a solid object on solid ground: only wall decorations may sit on a wall
                    errs.append("%s: solid %s at %d,%d is on solid ground" % (m.id, o["k"], cx, cy))
                if (cx, cy) in owners:
                    errs.append("%s: %s and %s overlap at %d,%d" % (m.id, owners[(cx, cy)], o["k"], cx, cy))
                owners[(cx, cy)] = o["k"]
                blocked[cy][cx] = True
    return blocked, errs


def bfs(blocked, w, h, start):
    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in DIRS.values():
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and not blocked[ny][nx]:
                seen.add((nx, ny))
                q.append((nx, ny))
    return seen


def zone_at(m, x, y):
    z = m.default_zone
    for r in m.zones:
        if r["x"] <= x < r["x"] + r["w"] and r["y"] <= y < r["y"] + r["h"]:
            z = r["id"]
    return z


def check(all_maps, kinds, content, dims):
    errs = []
    by = {m.id: m for m in all_maps}
    cid = {c["id"] for c in content["concepts"]}
    npc_ids = set(content["npcs"])
    seen_npcs = {}
    for m in all_maps:
        for r in m.g:
            for ch in r:
                if ch not in M.GROUND:
                    errs.append("%s: unknown ground %r" % (m.id, ch))
        for o in m.objects:
            if o["k"] not in kinds:
                errs.append("%s: unknown kind %s" % (m.id, o["k"]))
        for k, v in kinds.items():
            if v.get("concept") and v["concept"] not in cid:
                errs.append("kind %s: unknown concept" % k)
        # furniture in the slots, all full, as the worst case
        extra = []
        sol = {"floor": "f_plant", "wide": "f_piano", "wall": "f_clock"}
        for s in m.slots:
            extra.append({"k": sol[s["cat"]], "x": s["x"], "y": s["y"]})
        blocked, e = blocked_grid(m, kinds, extra)
        errs += e
        # slots must be on free floor (wall ones on a wall face row)
        for s in m.slots:
            w = 2 if s["cat"] == "wide" else 1
            for i in range(w):
                ch = m.g[s["y"]][s["x"] + i]
                if s["cat"] == "wall":
                    if ch not in "MB":
                        errs.append("%s: wall slot %s is not on a wall face (%s)" % (m.id, s["id"], ch))
                elif ch in M.SOLID_GROUND:
                    errs.append("%s: slot %s is on solid ground" % (m.id, s["id"]))
        # the map without slot furniture, to place things
        plain, _ = blocked_grid(m, kinds)
        sp = m.spawn
        if not sp:
            errs.append("%s: no spawn" % m.id)
            continue
        start = (sp["x"], sp["y"])
        if blocked[start[1]][start[0]]:
            errs.append("%s: spawn is blocked" % m.id)
            continue
        reach = bfs(blocked, m.w, m.h, start)

        def near(x, y):
            return (x, y) in reach or any((x + dx, y + dy) in reach for dx, dy in DIRS.values())

        occupied = {}
        for n in m.npcs:
            x, y = n["x"], n["y"]
            nid = n.get("id") or n.get("visitor")
            if "id" in n:
                if n["id"] not in npc_ids:
                    errs.append("%s: unknown npc %s" % (m.id, n["id"]))
                seen_npcs[n["id"]] = seen_npcs.get(n["id"], 0) + 1
            elif n["visitor"] + "_d0" not in dims and n["visitor"] + "_l0" not in dims:
                errs.append("%s: visitor sprite %s missing" % (m.id, n["visitor"]))
            if blocked[y][x]:
                errs.append("%s: npc %s stands on a blocked tile %d,%d" % (m.id, nid, x, y))
            elif (x, y) not in reach:
                errs.append("%s: npc %s cannot be reached" % (m.id, nid))
            if (x, y) in occupied:
                errs.append("%s: %s and %s on the same tile" % (m.id, nid, occupied[(x, y)]))
            occupied[(x, y)] = nid
        for a in m.animals:
            x, y = a["x"], a["y"]
            if a["a"] + "_0" not in dims:
                errs.append("%s: animal %s missing" % (m.id, a["a"]))
            water = m.g[y][x] == "W"
            if (blocked[y][x] and not (a.get("water") and water)) or ((x, y) in occupied):
                errs.append("%s: animal %s on a bad tile %d,%d" % (m.id, a["a"], x, y))
            occupied[(x, y)] = a["a"]
        for p in m.portals:
            if m.g[p["y"]][p["x"]] in M.SOLID_GROUND:
                errs.append("%s: portal on solid ground" % m.id)
            if (p["x"], p["y"]) not in reach:
                errs.append("%s: portal %d,%d unreachable" % (m.id, p["x"], p["y"]))
            targets = ["house1", "house2", "house3"] if p["to"] == "house" else [p["to"]]
            for t in targets:
                if t not in by:
                    errs.append("%s: portal to unknown map %s" % (m.id, t))
                    continue
                tm = by[t]
                tb, _ = blocked_grid(tm, kinds)
                if tb[p["ty"]][p["tx"]]:
                    errs.append("%s: arrival %d,%d in %s is blocked" % (m.id, p["tx"], p["ty"], t))
                # the way back must exist and land beside this portal
                back = [q for q in tm.portals if q["to"] in (m.id, "house" if m.id.startswith("house") else m.id)]
                if not back:
                    errs.append("%s: %s has no portal back" % (m.id, t))
                else:
                    if not any(abs(b["tx"] - p["x"]) + abs(b["ty"] - p["y"]) == 1 for b in back):
                        b = back[0]
                        errs.append("%s: return from %s lands at %d,%d, not beside %d,%d" % (m.id, t, b["tx"], b["ty"], p["x"], p["y"]))
        for o in m.objects:
            k = kinds[o["k"]]
            tiles = [c for c, _ in cells(kinds, o)]
            if k.get("act"):
                if not any(near(x, y) for x, y in tiles if 0 <= x < m.w and 0 <= y < m.h):
                    errs.append("%s: %s at %d,%d cannot be reached" % (m.id, o["k"], o["x"], o["y"]))
        for s in m.slots:
            w = 2 if s["cat"] == "wide" else 1
            if s["cat"] != "wall":
                if not any(near(s["x"] + i, s["y"]) for i in range(w)):
                    errs.append("%s: slot %s cannot be reached with all slots full" % (m.id, s["id"]))
        for (x, y) in m.leaf_spots:
            if plain[y][x] or not near(x, y):
                errs.append("%s: leaf spot %d,%d bad" % (m.id, x, y))
        # every walkable tile reachable?
        if m.id != "town":
            inner = [(x, y) for y in range(m.h) for x in range(m.w) if not blocked[y][x] and m.g[y][x] not in "C"]
        else:
            inner = [(x, y) for y in range(2, m.h - 2) for x in range(2, m.w - 2) if not blocked[y][x]]
        cut = [(x, y) for x, y in inner if (x, y) not in reach]
        if cut:
            errs.append("%s: %d walkable tiles cut off, e.g. %s" % (m.id, len(cut), cut[:6]))
        # zones
        zc = {d["zone"] if False else z for z in content["zones"]}
        for y in range(m.h):
            for x in range(m.w):
                if not blocked[y][x]:
                    z = zone_at(m, x, y)
                    if z not in content["zones"]:
                        errs.append("%s: tile %d,%d has no valid zone (%s)" % (m.id, x, y, z))
                        break
        for c in m.cars:
            if m.g[c["lane"]][0] not in "rl":
                errs.append("%s: car lane %d is not road" % (m.id, c["lane"]))
    for nid in npc_ids:
        if seen_npcs.get(nid) != 1:
            errs.append("npc %s appears %s times" % (nid, seen_npcs.get(nid, 0)))
    if len(by["town"].leaf_spots) < 12:
        errs.append("too few leaf spots")
    return errs


# ------------------------------------------------------------------ preview
def preview(all_maps, kinds, outdir, scale=2):
    from PIL import Image, ImageDraw
    sys.path.insert(0, HERE)
    import build_sprites
    spr = build_sprites.all_sprites()
    os.makedirs(outdir, exist_ok=True)
    for m in all_maps:
        img = Image.new("RGBA", (m.w * 16, m.h * 16), (20, 20, 28, 255))
        for y in range(m.h):
            for x in range(m.w):
                g = M.GROUND[m.g[y][x]]
                name = g[variant(x, y, len(g))] if isinstance(g, list) else g
                img.alpha_composite(spr[name].to_pil(1), (x * 16, y * 16))
        draws = []
        for o in m.objects:
            k = kinds[o["k"]]
            im = spr[k["sprite"]].to_pil(1)
            draws.append((o["y"], o["x"], im, (o["x"] * 16, (o["y"] + 1) * 16 - im.height)))
        for n in m.npcs:
            nm = (n.get("id") and None) or n.get("visitor")
            if "id" in n:
                nm = json.load(open(CONTENT, encoding="utf-8"))["npcs"][n["id"]]["sprite"]
            im = spr[nm + "_d0"].to_pil(1)
            draws.append((n["y"], n["x"], im, (n["x"] * 16, (n["y"] + 1) * 16 - im.height)))
        for a in m.animals:
            im = spr[a["a"] + "_0"].to_pil(1)
            draws.append((a["y"], a["x"], im, (a["x"] * 16, (a["y"] + 1) * 16 - im.height)))
        for c in m.cars:
            im = spr[c["sprite"]].to_pil(1)
            if c["dir"] < 0:
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
            draws.append((c["lane"], c["x"], im, (int(c["x"] * 16), (c["lane"] + 1) * 16 - im.height)))
        for _, _, im, pos in sorted(draws, key=lambda d: (d[0], d[1])):
            img.alpha_composite(im, pos)
        dr = ImageDraw.Draw(img)
        for p in m.portals:
            dr.rectangle([p["x"] * 16, p["y"] * 16, p["x"] * 16 + 15, p["y"] * 16 + 15], outline=(255, 60, 60, 255))
        for s in m.slots:
            col = {"floor": (60, 200, 255, 255), "wide": (255, 200, 60, 255), "wall": (200, 120, 255, 255)}[s["cat"]]
            w = 2 if s["cat"] == "wide" else 1
            dr.rectangle([s["x"] * 16 + 2, s["y"] * 16 + 2, (s["x"] + w) * 16 - 3, s["y"] * 16 + 13], outline=col)
        for x, y in m.leaf_spots:
            dr.rectangle([x * 16 + 5, y * 16 + 5, x * 16 + 10, y * 16 + 10], outline=(255, 140, 0, 255))
        img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
        img.save(os.path.join(outdir, m.id + ".png"))


def main():
    dims = sprite_dims()
    all_maps = M.all_maps()
    kinds = kind_table(dims)
    content = json.load(open(CONTENT, encoding="utf-8"))
    errs = check(all_maps, kinds, content, dims)
    if "--preview" in sys.argv:
        preview(all_maps, kinds, "/tmp/town_maps")
    if errs:
        print("\n".join(errs[:60]))
        print("%d problem(s)" % len(errs))
        sys.exit(1)
    doc = {
        "v": 1,
        "ground": M.GROUND,
        "solid": "".join(sorted(M.SOLID_GROUND)),
        "kinds": kinds,
        "maps": {m.id: emit(m, kinds) for m in all_maps},
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    print("maps ok: %d maps, %d bytes" % (len(all_maps), os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
