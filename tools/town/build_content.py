#!/usr/bin/env python3
"""Builds assets/town/content.json from the content_*.py sources and checks it.

    python3 tools/town/build_content.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import content_phrases as P
import content_talk as T
import content_words as W
import economy as E
import numwords
import content_verbs as V
import content_lessons as L
import content_phrases2 as P2
import mall_phrases as MP
import content_mall as CM
import verbs_build as VB
import content_places as CP

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "assets", "town", "content.json")
LANGS = ["ru", "es", "ar", "ja"]
ACUTE = "́"


def st(s):
    return s.replace("'", ACUTE)


def parse_phrases():
    out = {}
    for line in (P.PHRASES + P2.PHRASES2 + MP.MALL_PHRASES).strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 7, line
        pid, en, ru, es, ar, ja, jr = f
        assert pid not in out, "duplicate phrase " + pid
        out[pid] = {"en": en, "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr else {}}
    return out


def fill(tpl, key, repl_t, repl_r):
    """tpl: a phrase dict; replace {key} in each language; Japanese reading follows along."""
    t, r = {}, {}
    for lang in LANGS:
        t[lang] = tpl["t"][lang].replace("{%s}" % key, repl_t[lang])
    base = tpl["r"].get("ja") or tpl["t"]["ja"]
    jr = base.replace("{%s}" % key, repl_r.get("ja") or repl_t["ja"])
    if jr != t["ja"]:
        r["ja"] = jr
    return {"t": t, "r": r}


def build():
    concepts = W.parse_words()
    by_id = {c["id"]: c for c in concepts}
    phrases = parse_phrases()
    verb_phrases, acts = VB.build()
    for pid, p in verb_phrases.items():
        assert pid not in phrases, "duplicate phrase " + pid
        phrases[pid] = p
    lesson_phrases, lesson_topics = L.build({c["id"]: c for c in concepts})
    for pid, p in lesson_phrases.items():
        assert pid not in phrases, "duplicate phrase " + pid
        phrases[pid] = p
    topics = dict(T.TOPICS)
    topics.update(lesson_topics)

    # the mall
    mall = CM.build({c["id"]: c for c in concepts}, phrases)
    concepts.extend(mall["words"])
    by_id.update({c["id"]: c for c in mall["words"]})
    T.ORDER_FORMS.setdefault("ru", {}).update(mall["acc"])
    for pid, p in mall["phrases"].items():
        assert pid not in phrases, "duplicate phrase " + pid
        phrases[pid] = p
    T.NPCS.update(mall["npcs"])
    topics.update(mall["topics"])
    T.ZONES.update(mall["zones"])

    # the Avenue: zoo, wildlife park, military base, church, restaurants
    places = CP.build({c["id"]: c for c in concepts}, phrases)
    concepts.extend(places["words"])
    by_id.update({c["id"]: c for c in places["words"]})
    T.ORDER_FORMS.setdefault("ru", {}).update(places["acc"])
    for pid, p in places["phrases"].items():
        assert pid not in phrases, "duplicate phrase " + pid
        phrases[pid] = p
    T.NPCS.update(places["npcs"])
    topics.update(places["topics"])
    T.ZONES.update(places["zones"])
    mall["shops"].update(places["shops"])
    mall["prices"] |= places["prices"]

    # Russian order forms for "I'd like ..."
    for c in concepts:
        for lang, forms in T.ORDER_FORMS.items():
            if c["id"] in forms:
                c.setdefault("o", {})[lang] = forms[c["id"]]

    # favourite colour, one phrase per colour
    for col in P.FAV_COLORS:
        c = by_id[col]
        en = P.FAV[0].replace("{c}", col)
        tpl = {"t": dict(zip(LANGS, [P.FAV[1], P.FAV[2], P.FAV[3], P.FAV[4]])), "r": {"ja": P.FAV[5]}}
        f = fill(tpl, "c", c["t"], c["r"])
        phrases["fav_" + col] = {"en": en, **f}

    # "water the red flowers" per colour
    for col, (ru, es, ar, ja, jr) in W.FLOWER_NP.items():
        np_t = {"ru": ru, "es": es, "ar": ar, "ja": ja}
        tpl = {"t": dict(zip(LANGS, [P.WATER_REQ[1], P.WATER_REQ[2], P.WATER_REQ[3], P.WATER_REQ[4]])),
               "r": {"ja": P.WATER_REQ[5]}}
        f = fill(tpl, "np", np_t, {"ja": jr})
        phrases["water_req_" + col] = {"en": "Water the %s flowers, please." % col, **f}

    flowers = {col: {"t": dict(zip(LANGS, v[:4])), "r": {"ja": v[4]}} for col, v in W.FLOWER_NP.items()}

    # stress marks
    for c in concepts:
        c["t"]["ru"] = st(c["t"]["ru"])
        if "o" in c and "ru" in c["o"]:
            c["o"]["ru"] = st(c["o"]["ru"])
    for p in phrases.values():
        p["t"]["ru"] = st(p["t"]["ru"])
    for f in flowers.values():
        f["t"]["ru"] = st(f["t"]["ru"])

    npcs = {}
    for nid, (concept, sprite, names) in T.NPCS.items():
        npcs[nid] = {"concept": concept, "sprite": sprite,
                     "name": {l: [st(n[0]), n[1]] for l, n in names.items()}}

    # money
    money = {l: {} for l in LANGS}
    needed = set(E.all_prices()) | set(range(6, 61, 6)) | {10, 20, 30, 12, 15} | mall["prices"]
    for n in sorted(needed):
        for l in LANGS:
            text, reading = numwords.money(l, n)
            money[l][str(n)] = [text, reading]

    items = {
        "groceries": [{"id": i, "price": p, "icon": ic, "count": i in E.COUNTABLE} for i, p, ic in E.GROCERIES],
        "tools": [{"id": i, "price": p, "icon": ic} for i, p, ic in E.TOOLS],
        "fish": [{"id": i, "price": p, "icon": ic} for i, p, ic in E.FISH],
        "furniture": [{"id": i, "price": p, "slot": s, "sprite": sp, "solid": so} for i, p, s, sp, so in E.FURNITURE],
        "house": {str(k): v for k, v in E.HOUSE_PRICES.items()},
        "pay": E.PAY,
    }

    doc = {
        "v": 1,
        "langs": LANGS,
        "concepts": [{k: v for k, v in c.items() if v} for c in concepts],
        "phrases": phrases,
        "flowers": flowers,
        "npcs": npcs,
        "topics": topics,
        "idle": T.IDLE,
        "actions": {a: "act_" + a for a in acts},
        "acts": acts,
        "teach": V.TEACHING_ORDER,
        "zones": {z: {"concept": c, "where": w} for z, (c, w) in T.ZONES.items()},
        "join": P.ORD_JOIN,
        "money": money,
        "items": items,
        "shops": mall["shops"],
    }
    return doc


# ------------------------------------------------------------------------------ checks
LATIN = re.compile(r"[A-Za-z]")
CYR = re.compile(r"[Ѐ-ӿ]")
ARAB = re.compile(r"[؀-ۿ]")
JA = re.compile(r"[぀-ヿ一-鿿]")
PLACE = re.compile(r"\{(\w+)\}")


def check(doc, sprites):
    errs = []
    cid = {c["id"]: c for c in doc["concepts"]}
    ph = doc["phrases"]

    def need_lang(label, t):
        for l in LANGS:
            if not t.get(l):
                errs.append("%s: missing %s" % (label, l))
        for l, rx in (("ru", CYR), ("ar", ARAB), ("ja", JA)):
            txt = PLACE.sub("", t.get(l, ""))
            if txt and not rx.search(txt):
                errs.append("%s: %s text has no %s letters: %r" % (label, l, l, txt))
            if txt and l != "es" and LATIN.search(txt):
                errs.append("%s: %s has Latin letters: %r" % (label, l, txt))
        for l in ("ru", "ar", "ja"):
            if "'" in t.get(l, ""):
                errs.append("%s: stray apostrophe in %s" % (label, l))

    for c in doc["concepts"]:
        need_lang("concept " + c["id"], c["t"])
        if JA.search(c["t"]["ja"]) and re.search(r"[一-鿿]", c["t"]["ja"]) and not c.get("r", {}).get("ja"):
            errs.append("concept %s: kanji without reading" % c["id"])
    for pid, p in ph.items():
        need_lang("phrase " + pid, p["t"])
        # same placeholders in every language
        sets = {l: sorted(PLACE.findall(p["t"][l])) for l in LANGS}
        if len({tuple(v) for v in sets.values()}) != 1:
            errs.append("phrase %s: placeholders differ %s" % (pid, sets))
        if re.search(r"[一-鿿]", p["t"]["ja"]) and not p["r"].get("ja"):
            errs.append("phrase %s: kanji without reading" % pid)
        r = p["r"].get("ja")
        if r and re.search(r"[一-鿿]", r):
            errs.append("phrase %s: reading has kanji %r" % (pid, r))
        if not p["en"]:
            errs.append("phrase %s: no English" % pid)

    # Russian stress: a word of two or more vowels (outside a placeholder) should carry a mark
    vow = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
    for pid, p in ph.items():
        for female in (False, True):
            ru = VB.expand_gender(p["t"]["ru"], female)
            for w in re.findall(r"[Ѐ-ӿ́]+(?:-[Ѐ-ӿ́]+)*", PLACE.sub("", ru)):
                if "ё" in w or "Ё" in w or ACUTE in w:
                    continue
                if any(sum(1 for ch in part if ch in vow) >= 2 for part in w.split("-")):
                    errs.append("phrase %s: no stress on %r" % (pid, w))
        for l in LANGS:
            if "{" in PLACE.sub("", p["t"][l]).replace("{", "", 0) and not VB.GENDER.search(p["t"][l]):
                errs.append("phrase %s: stray brace in %s" % (pid, l))

    for sprite_ref in ():
        pass

    # topics
    def has(pid, where):
        if pid not in ph:
            errs.append("%s: unknown phrase %r" % (where, pid))

    for name, steps in doc["topics"].items():
        for i, s in enumerate(steps):
            w = "topic %s step %d" % (name, i)
            if "q" in s:
                has(s["q"], w)
                if not s["ok"]:
                    errs.append(w + ": no ok replies")
                if len(s["bad"]) < 2:
                    errs.append(w + ": needs two bad replies")
                for r in s["ok"] + s["bad"]:
                    has(r, w)
                if set(s["ok"]) & set(s["bad"]):
                    errs.append(w + ": reply both ok and bad")
                for k, v in s.get("re", {}).items():
                    has(v, w)
                    if k not in s["ok"] + s["bad"]:
                        errs.append(w + ": re for unknown reply " + k)
                if "reOk" in s:
                    has(s["reOk"], w)
                for r in s["ok"]:
                    if r not in s.get("re", {}) and "reOk" not in s:
                        pass  # no reaction is fine
            elif "s" in s:
                has(s["s"], w)
            elif "give" in s:
                if s["give"] not in cid:
                    errs.append(w + ": unknown item")
            else:
                errs.append(w + ": unknown step")
    for nid in doc["npcs"]:
        if nid not in doc["topics"]:
            errs.append("npc %s has no topic" % nid)
    for pid in doc["idle"]:
        has(pid, "idle")
    for a, pid in doc["actions"].items():
        has(pid, "action " + a)
        has("past_" + a, "action " + a)
        has("will_" + a, "action " + a)
        for place in doc["acts"].get(a, []):
            for pre in ("act", "past", "will"):
                has("%s_%s@%s" % (pre, a, place), "place " + place)
    for a in doc["teach"]:
        if a not in doc["actions"]:
            errs.append("teaching order: unknown act " + a)
    for a in doc["actions"]:
        if a not in doc["teach"]:
            errs.append("act %s is not in the teaching order" % a)
    for z, d in doc["zones"].items():
        has(d["where"], "zone " + z)
        if d["concept"] not in cid:
            errs.append("zone %s: unknown concept" % z)

    # fixed phrases the engine asks for by name
    for pid in ("hello", "bye", "thanks", "huh", "fb_right", "fb_wrong", "q_doing", "q_where", "q_what", "q_color",
                "q_who", "q_heard", "q_howmuch", "q_did", "q_didtoday", "q_will", "q_plan", "plan_title", "plan_done", "plan_step", "shop_welcome", "shop_want_this", "shop_price", "shop_confirm",
                "yes_please", "no_thanks", "shop_here", "shop_poor", "shop_thanks", "shop_sell_prompt", "shop_pay",
                "shop_nothing", "already_have", "need_broom", "need_can", "need_rod", "job_pay", "job_tomorrow",
                "sweep_offer", "sweep_done", "water_offer", "water_good", "water_wrong", "water_done", "fish_wait",
                "fish_bite", "fish_caught", "fish_nothing", "order_offer", "order_customer", "order_right",
                "order_wrong", "order_tip", "builder_offer", "builder_cost", "builder_done", "builder_max",
                "friends_now", "gift_prompt", "gift_thanks", "come_again"):
        has(pid, "engine")
    for col in W.FLOWER_NP:
        has("water_req_" + col, "engine")

    # items
    it = doc["items"]
    for g in ("groceries", "tools", "fish"):
        for x in it[g]:
            if x["id"] not in cid:
                errs.append("%s item %s: no concept" % (g, x["id"]))
            if sprites is not None and x["icon"] not in sprites:
                errs.append("%s item %s: no sprite %s" % (g, x["id"], x["icon"]))
            if str(x["price"]) not in doc["money"]["ru"]:
                errs.append("price %s has no money words" % x["price"])
    for x in it["furniture"]:
        if x["id"] not in cid:
            errs.append("furniture %s: no concept" % x["id"])
        if sprites is not None and x["sprite"] not in sprites:
            errs.append("furniture %s: no sprite" % x["id"])
        if str(x["price"]) not in doc["money"]["ru"]:
            errs.append("price %s has no money words" % x["price"])
    for k, v in it["house"].items():
        if str(v) not in doc["money"]["ru"]:
            errs.append("house price %s has no money words" % v)
    for npc, d in doc["npcs"].items():
        if d["concept"] not in cid:
            errs.append("npc %s: no concept" % npc)
        if sprites is not None and (d["sprite"] + "_d0") not in sprites:
            errs.append("npc %s: no sprite %s" % (npc, d["sprite"]))
        for l in LANGS:
            if not d["name"].get(l) or not d["name"][l][0]:
                errs.append("npc %s: no name in %s" % (npc, l))
    return errs


def main():
    doc = build()
    spr_path = os.path.join(ROOT, "assets", "town", "sprites.json")
    sprites = None
    if os.path.exists(spr_path):
        sprites = set(json.load(open(spr_path, encoding="utf-8"))["s"].keys())
        # right-facing frames are mirrored at run time
        for k in list(sprites):
            if "_l" in k:
                sprites.add(k.replace("_l", "_r"))
    errs = check(doc, sprites)
    if errs:
        print("\n".join(errs[:80]))
        print("%d problem(s)" % len(errs))
        sys.exit(1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    print("content ok: %d concepts, %d phrases, %d bytes" % (len(doc["concepts"]), len(doc["phrases"]), os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
