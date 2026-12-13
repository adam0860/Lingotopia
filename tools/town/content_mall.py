"""Builds everything the mall adds to the content: words, generated phrases, people, conversations,
zones and the shop catalogues.  build_content.py merges the result."""
import re

from mall_items import SHOP_TEXT, SHOPS, FOOD_SHOPS
from mall_words import MALL_WORDS

LANGS = ["ru", "es", "ar", "ja"]

EN_OVERRIDE = {"street_mall": "Mall Street", "t_shirt": "T-shirt", "hot_dog": "hot dog", "computer_mouse": "computer mouse",
               "game_console": "game console", "ice_cream": "ice cream"}

NAMES = {
    "ru": ["Анто'н", "О'ля", "Ири'на", "Ната'ша", "Светла'на", "Ники'та", "Ю'лия", "Бори'с", "Ве'ра", "И'горь",
           "Тама'ра", "Оле'г", "Мари'на", "Дени'с", "Ли'дия", "Степа'н", "Али'на", "Рома'н", "Ге'нна", "Яросла'в",
           "Татья'на", "Ва'ся"],
    "es": ["Pedro", "Ana", "Luis", "Carmen", "Jorge", "Laura", "Sergio", "Pilar", "Hugo", "Irene", "Óscar", "Lola",
           "Rafael", "Eva", "Daniel", "Clara", "Adrián", "Julia", "Nuria", "Álvaro", "Beatriz", "Gonzalo"],
    "ar": ["نَادِر", "هِنْد", "سَامِي", "لَمَى", "مَاجِد", "دِينَا", "بَاسِل", "نُور", "زِيَاد", "رِيم", "فَادِي",
           "سَارَة", "جَمَال", "هَالَة", "وَلِيد", "أَمَل", "رَامِي", "سُهَى", "مَازِن", "رَغَد", "طَلَال", "غَادَة"],
    "ja": ["アキラ", "ミサキ", "ヒロ", "ユウタ", "サユリ", "ケイ", "マリ", "タクヤ", "ナナ", "ショウ", "リカ", "ダイ",
           "エミ", "ハルカ", "ツバサ", "マイ", "コウタ", "レン", "アイ", "カズ", "ミナ", "ユミ"],
}
# Russian accusative of words that already exist elsewhere in the vocabulary
EXTRA_ACC = {"pizza": "пи'ццу", "shirt": "руба'шку", "hat": "шля'пу", "book": "кни'гу", "pen": "ру'чку",
             "cup": "ча'шку", "backpack": "рюкза'к", "notebook": "тетра'дь", "dress": "пла'тье"}

CLERK_SPRITES = ["clerk0", "clerk1", "clerk2", "clerk3"]
COOK_SPRITES = ["cook0", "cook1"]

LOOK = ("I'm looking for {item}.", "Я ищу' {item}.", "Busco {item}.", "أَبْحَثُ عَنْ {item}.",
        "{item}を探しています。", "{item}をさがしています。")
WANT = ("I'd like {item}, please.", "Мне, пожа'луйста, {item}.", "Quisiera {item}, por favor.",
        "أُرِيدُ {item} مِنْ فَضْلِك.", "{item}をお願いします。", "{item}をおねがいします。")

DRINKS = ["soda", "milkshake", "lemonade", "smoothie", "green_tea", "kvass", "coffee", "juice"]


def _words(text, kind):
    """-> (concepts, kind) for lines 'id | ru | es | ar | ja | jr' with '# group' headings."""
    out = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            kind = line[1:].strip()
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 6, line
        cid, ru, es, ar, ja, jr = f
        out.append({"id": cid, "kind": kind, "en": EN_OVERRIDE.get(cid, cid.replace("_", " ")),
                    "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr else {}})
    return out


def parse_shops(text=None):
    """-> (shops {id: [(item id, price)]}, new concepts, accusative forms {id: ru}, kinds)"""
    shops, concepts, acc = {}, [], {}
    cur, kind = None, ""
    for line in (text or SHOP_TEXT).strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("# shop"):
            _, _, sid, kind = line.split()
            cur = shops.setdefault(sid, [])
            continue
        if line.startswith("="):
            cid, price = [x.strip() for x in line[1:].split("|")]
            cur.append((cid, int(price)))
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 8, line
        cid, ru, es, ar, ja, jr, ruacc, price = f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7]
        # the line has an extra empty field when no reading is given; normalise
        concepts.append({"id": cid, "kind": kind, "en": EN_OVERRIDE.get(cid, cid.replace("_", " ")),
                         "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr else {}})
        if ruacc:
            acc[cid] = ruacc
        cur.append((cid, int(price)))
    return shops, concepts, acc


def _fill(tpl, word):
    """tpl: (en, ru, es, ar, ja, jr); word: concept dict -> phrase dict.  Russian takes the accusative."""
    t = {"ru": tpl[1].replace("{item}", word["o_ru"]), "es": tpl[2].replace("{item}", word["t"]["es"]),
         "ar": tpl[3].replace("{item}", word["t"]["ar"]), "ja": tpl[4].replace("{item}", word["t"]["ja"])}
    jword = word["r"].get("ja") or word["t"]["ja"]
    jr = tpl[5].replace("{item}", jword)
    return {"en": tpl[0].replace("{item}", word["en"]), "t": t, "r": {"ja": jr} if jr != t["ja"] else {}}


def build(by_id, existing_phrases):
    """by_id: concepts so far {id: concept}.  Returns a dict with what to merge."""
    shops, item_words, acc = parse_shops()
    acc.update(EXTRA_ACC)
    words = _words(MALL_WORDS, "place") + item_words
    allw = dict(by_id)
    for w in words:
        assert w["id"] not in allw, "duplicate word " + w["id"]
        allw[w["id"]] = w
    for sid, items in shops.items():
        for cid, _ in items:
            assert cid in allw, "unknown item %s in %s" % (cid, sid)
    assert set(shops) == set(SHOPS), set(shops) ^ set(SHOPS)

    def ru_acc(cid):
        w = allw[cid]
        return acc.get(cid) or w["t"]["ru"]

    for cid, w in allw.items():
        w["o_ru"] = ru_acc(cid)

    phrases = {}
    for sid, items in shops.items():
        tpl = WANT if sid in FOOD_SHOPS else LOOK
        pre = "want_" if sid in FOOD_SHOPS else "lf_"
        for cid, _ in items:
            pid = pre + cid
            if pid in existing_phrases or pid in phrases:
                continue
            phrases[pid] = _fill(tpl, allw[cid])

    npcs, topics, zones, shops_json = {}, {}, {}, {}
    names = {l: list(NAMES[l]) for l in LANGS}
    for idx, (sid, (concept, role, floor, colour, icon)) in enumerate(SHOPS.items()):
        npc = "%s_%s" % (role, sid)
        sprites = CLERK_SPRITES if role == "clerk" else COOK_SPRITES
        sprite = sprites[idx % len(sprites)]
        npcs[npc] = (role, sprite, {l: (names[l][idx], "") for l in LANGS})
        items = shops[sid]
        mine = [c for c, _ in items]
        others = [c for s2, it in shops.items() if s2 != sid and (s2 in FOOD_SHOPS) == (sid in FOOD_SHOPS)
                  for c, _ in it if c not in mine]
        pre = "want_" if sid in FOOD_SHOPS else "lf_"
        # spread the questions over the shop's whole catalogue instead of always the first items
        steps = []
        for k in range(3 if sid in FOOD_SHOPS else 4):
            ok = [pre + mine[(k * 3 + j) % len(mine)] for j in range(3)]
            bad = [pre + others[(k * 5 + j * 7 + idx) % len(others)] for j in range(3)]
            ok = [p for p in dict.fromkeys(ok)]
            bad = [p for p in dict.fromkeys(bad) if p not in ok]
            if len(bad) < 2:
                continue
            if sid in FOOD_SHOPS:
                steps.append([{"q": "cook_q", "ok": ok, "bad": bad, "reOk": "ba_coming"},
                              {"q": "cook_drink_q", "ok": ["want_" + d for d in DRINKS[k:k + 3]] or ["want_soda"],
                               "bad": ["bye", "sorry", "like_bread"], "reOk": "ba_coming"}])
            else:
                steps.append([{"q": "sh_help_q", "ok": ok, "bad": bad, "reOk": "sh_good"},
                              {"q": "sh_more_q", "ok": ["no_more", "yes_more"], "bad": ["bye", "sorry", "like_bread"],
                               "reOk": "sh_ok"}])
        for n, st in enumerate(steps):
            topics[npc if n == 0 else "%s%d" % (npc, n + 1)] = st
        zones["shop_" + sid] = (concept, "where_shop_" + sid)
        shops_json[sid] = {"concept": concept, "npc": npc, "floor": floor, "food": sid in FOOD_SHOPS,
                           "colour": colour, "sign": icon,
                           "items": [{"id": c, "price": p, "icon": "i_" + c} for c, p in items]}

    # the information desk and the guard
    npcs["info"] = ("clerk", "clerk2", {l: (names[l][20], "") for l in LANGS})
    topics["info"] = [{"q": "info_q", "ok": ["look_clothes", "look_food", "look_gift"],
                       "bad": ["bye", "thanks", "sorry"],
                       "re": {"look_clothes": "info_clothes", "look_food": "info_food", "look_gift": "info_gift"}}]
    npcs["guard"] = ("security_guard", "guard", {l: (names[l][21], "") for l in LANGS})
    topics["guard"] = [{"s": "mall_closed"},
                       {"q": "how_are_you", "ok": ["fine_thanks", "so_so", "great"], "bad": ["bye", "sorry", "welcome"],
                        "re": {"fine_thanks": "glad", "great": "glad"}}]
    zones["street_mall"] = ("street_mall", "where_street")
    zones.update({"mall1": ("first_floor", "where_mall1"), "mall2": ("second_floor", "where_mall2"),
                  "food_court": ("food_court", "where_food_court"), "arcade": ("arcade", "where_arcade")})

    prices = {p for items in shops.values() for _, p in items}
    for w in allw.values():
        w.pop("o_ru", None)
    return {"words": words, "acc": acc, "phrases": phrases, "npcs": npcs, "topics": topics, "zones": zones,
            "shops": shops_json, "prices": prices}
