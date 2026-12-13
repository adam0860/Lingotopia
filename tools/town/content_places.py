"""Builds everything the Avenue, the zoo, the wildlife park, the military base, the church and the restaurants add:
words, generated phrases, people, conversations, zones and the restaurant menus.  build_content.py merges it."""
import re

import content_mall as CM
from dining_items import DINING, DINING_TEXT
from pw_animals import ANIMAL_TEXT, EXISTING_ACC, FARM, SEA, WILD, ZOO
from pw_phrases import PW_PHRASES
from pw_verbs import EXISTING_AR, EXISTING_ES, EXISTING_JA, EXISTING_JR, _es_a
from pw_words import PLACE_WORDS

LANGS = ["ru", "es", "ar", "ja"]

EN = {"street_avenue": "Avenue", "army_medic": "medic", "magazine_clip": "magazine", "helmet_army": "helmet",
      "bear_cub": "bear cub", "hippo": "hippo", "rhino": "rhino", "mountain_goat": "mountain goat", "ammo": "ammo",
      "log": "log", "bell": "bell", "armored_vehicle": "armored vehicle", "fighter_jet": "fighter jet",
      "radio_set": "radio", "sniper_rifle": "sniper rifle", "mashed_potatoes": "mashed potatoes",
      "creme_brulee": "crème brûlée", "croque_monsieur": "croque monsieur", "hash_browns": "hash browns",
      "mess_hall": "mess hall", "curry_house": "Indian restaurant", "trattoria": "Italian restaurant",
      "bistro": "bistro", "diner": "diner", "wildlife_park": "nature reserve", "reptile_house": "reptile house"}

# Russian accusatives that the rule below gets wrong (plurals, shifted stress, indeclinable words)
ACC_FIX = {"water": "во'ду", "gate": "воро'та", "cereal": "хло'пья", "bread": "хлеб", "ammo": "патро'ны"}

GEAR = ["rifle", "pistol", "machine_gun", "sniper_rifle", "shotgun", "grenade", "grenade_launcher", "mortar", "cannon",
        "missile", "bullet", "ammo", "magazine_clip", "combat_knife", "bayonet", "helmet_army", "body_armor", "uniform",
        "combat_boots", "canteen", "compass", "radio_set", "night_vision", "gas_mask", "parachute", "binoculars"]
GROUND = ["tank", "armored_vehicle", "jeep", "military_truck"]
AIR = ["helicopter", "fighter_jet", "cargo_plane"]
SEAV = ["warship", "submarine", "aircraft_carrier"]
VEHICLES = GROUND + AIR + SEAV

NAMES = {
    "ru": ["Анато'лий", "Валенти'на", "Гри'ша", "До'ра", "Евге'ний", "Заха'р", "Ка'тя", "Лев", "Макси'м", "Па'вел",
           "Ра'иса", "Станисла'в", "Ульяна'", "Фёдор", "Эльвира'", "Арка'дий", "Бо'гдан", "Зо'я", "Кла'ва", "Любо'вь",
           "Миросла'в", "Но'нна", "Оксана'", "Пла'тон", "Фаи'на", "Эдуа'рд", "Ю'рий", "Ада'м", "Жа'нна", "Тимофе'й",
           "Ли'на", "Ро'за"],
    "es": ["Marcos", "Inés", "Raúl", "Elena", "Tomás", "Silvia", "Andrés", "Mónica", "Iván", "Paula", "Ricardo", "Teresa",
           "Félix", "Alicia", "Mario", "Sofía", "Emilio", "Marta", "Ramón", "Lidia", "Víctor", "Noelia", "Samuel",
           "Dolores", "Ignacio", "Cristina", "Arturo", "Alba", "Enrique", "Gloria", "Leo", "Miguel"],
    "ar": ["مُرَاد", "سَلْمَى", "عَادِل", "هُدَى", "كَمَال", "لُبْنَى", "حَسَن", "نَجْوَى", "إِبْرَاهِيم", "دَعْد", "رَشِيد",
           "زَيْنَب", "طَارِق", "عَائِشَة", "فَارِس", "مَرْيَم", "نَبِيل", "سَمِيرَة", "عَلِيّ", "شَهَد", "بِلَال", "جُود",
           "عِمَاد", "رَنَا", "حَمْزَة", "أَسْمَاء", "سُلَيْمَان", "يَاسْمِين", "مُصْطَفَى", "لَيْث", "ثُرَيَّا", "وَسِيم"],
    "ja": ["カナ", "リョウ", "ハヤト", "サキ", "ユイ", "ナオキ", "アサミ", "シン", "ミホ", "トモ", "ヨウコ", "ケンジ", "ノゾミ",
           "ゴウ", "チカ", "ヒデキ", "マナ", "ソラ", "ルカ", "イツキ", "アヤ", "ジュン", "ミズキ", "カイト", "ナツキ", "ヤスオ",
           "エリ", "リク", "ヒナタ", "タケシ", "スズ", "オサム"],
}

FV = ("I like the {item}.", "Я люблю' {item}.", "Me {gust} {item}.", "أُحِبُّ {item}.", "{item}が好きです。", "{item}がすきです。")
SEE = ("I see the {item}.", "Я ви'жу {item}.", "Veo {item}.", "أَرَى {item}.", "{item}が見えます。", "{item}がみえます。")
LOOK = ("I'm looking for the {item}.", "Я ищу' {item}.", "Busco {item}.", "أَبْحَثُ عَنْ {item}.",
        "{item}を探しています。", "{item}をさがしています。")


def auto_acc(ru):
    """Russian accusative of an inanimate noun phrase: the adjectives and the first noun change."""
    words = ru.split(" ")
    out = []
    done = False
    for w in words:
        if done or w in ("на", "для", "с", "по", "в", "и"):
            done = True
            out.append(w)
            continue
        if re.search(r"а'?я$", w):
            w = re.sub(r"а('?)я$", lambda m: "у" + m.group(1) + "ю", w)
        elif re.search(r"я'?я$", w):
            w = re.sub(r"я('?)я$", lambda m: "ю" + m.group(1) + "ю", w)
        else:
            if re.search(r"[аы]й$|[ое]й$|[оеи]е$|[ое]го$", w):
                out.append(w)
                continue
            w = re.sub(r"а('?)$", lambda m: "у" + m.group(1), w)
            w = re.sub(r"я('?)$", lambda m: "ю" + m.group(1), w)
            done = True
        out.append(w)
    return " ".join(out)


def _word(cid, en, ru, es, ar, ja, jr, kind):
    return {"id": cid, "kind": kind, "en": EN.get(cid, en or cid.replace("_", " ")),
            "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr else {}}


def parse_animals():
    words, acc = [], {}
    for line in ANIMAL_TEXT.strip().splitlines():
        f = [x.strip() for x in line.split("|")]
        aid, ru, a, es, ar, ja, jr = f
        words.append(_word(aid, "", ru, es, ar, ja, jr, "animal"))
        acc[aid] = a or ru
    return words, acc


def _fill(tpl, w, ru_item, es_item=None):
    es_item = es_item or w["t"]["es"]
    gust = "gustan" if es_item.startswith(("los ", "las ")) else "gusta"
    t = {"ru": tpl[1].replace("{item}", ru_item),
         "es": tpl[2].replace("{item}", es_item).replace("{gust}", gust),
         "ar": tpl[3].replace("{item}", w["t"]["ar"]), "ja": tpl[4].replace("{item}", w["t"]["ja"])}
    jword = w["r"].get("ja") or w["t"]["ja"]
    jr = tpl[5].replace("{item}", jword)
    return {"en": tpl[0].replace("{item}", w["en"]), "t": t, "r": {"ja": jr} if jr != t["ja"] else {}}


def parse_fixed():
    out = {}
    for line in PW_PHRASES.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 7, line
        pid, en, ru, es, ar, ja, jr = f
        assert pid not in out, "duplicate phrase " + pid
        out[pid] = {"en": en, "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr else {}}
    return out


def _pick(pool, k, n=3):
    return [pool[(k * n + j) % len(pool)] for j in range(n)]


def _variants(npc, steps_fn, count):
    """-> {topic id: steps}: <npc>, <npc>2 ..."""
    out = {}
    for k in range(count):
        out[npc if k == 0 else "%s%d" % (npc, k + 1)] = steps_fn(k)
    return out


def build(by_id, phrases):
    """by_id: every concept so far; phrases: every phrase so far."""
    animals, animal_acc = parse_animals()
    words = CM._words(PLACE_WORDS, "place") + animals
    for w in words:
        w["en"] = EN.get(w["id"], w["en"])
    shops, dish_words, dish_acc = CM.parse_shops(DINING_TEXT)
    words += dish_words
    allw = dict(by_id)
    for w in words:
        assert w["id"] not in allw, "duplicate word " + w["id"]
        allw[w["id"]] = w
    for sid, items in shops.items():
        for cid, _ in items:
            assert cid in allw, "unknown item %s in %s" % (cid, sid)
    assert set(shops) == set(DINING), set(shops) ^ set(DINING)

    acc = {}
    for cid, w in allw.items():
        acc[cid] = ACC_FIX.get(cid) or dish_acc.get(cid) or animal_acc.get(cid) or EXISTING_ACC.get(cid) \
            or auto_acc(w["t"]["ru"])
    shop_acc = {c: acc[c] for items in shops.values() for c, _ in items if acc[c] != allw[c]["t"]["ru"]}

    out = parse_fixed()

    def add(pid, p):
        if pid in phrases or pid in out:
            return
        out[pid] = p

    # who says what about which word
    def words_of(ids):
        return [allw[i] for i in ids]

    def es_obj(w, animate):
        return _es_a(w["t"]["es"]) if animate else w["t"]["es"]

    animal_ids = [w["id"] for w in animals] + [a for a in EXISTING_ACC if a in allw]
    for aid in animal_ids:
        w = allw[aid]
        add("fv_" + aid, _fill(FV, w, acc[aid]))
        add("see_" + aid, _fill(SEE, w, acc[aid], es_obj(w, True)))
    for cid in GEAR:
        add("lf_" + cid, _fill(LOOK, allw[cid], acc[cid]))
        add("see_" + cid, _fill(SEE, allw[cid], acc[cid]))
    for cid in VEHICLES:
        add("fv_" + cid, _fill(FV, allw[cid], acc[cid]))
        add("see_" + cid, _fill(SEE, allw[cid], acc[cid]))
    for sid, items in shops.items():
        for cid, _ in items:
            add("want_" + cid, _fill(CM.WANT, allw[cid], acc[cid]))
            add("fv_" + cid, _fill(FV, allw[cid], acc[cid]))

    # ---------------------------------------------------------------- people
    names = {l: list(NAMES[l]) for l in LANGS}
    counter = [0]

    def person(npc, concept, sprite):
        i = counter[0]
        counter[0] += 1
        npcs[npc] = (concept, sprite, {l: (names[l][i % len(names[l])], "") for l in LANGS})

    npcs, topics, zones, shops_json = {}, {}, {}, {}
    BAD = ["bye", "thanks", "sorry"]

    def q_items(q, ok_pool, ok_pre, bad_pool, bad_pre, k, re_ok=None, n=3):
        s = {"q": q, "ok": [ok_pre + x for x in _pick(ok_pool, k, n)],
             "bad": [bad_pre + x for x in _pick(bad_pool, k, n)]}
        if re_ok:
            s["reOk"] = re_ok
        return s

    # the base
    person("sentry", "sentry", "soldier")
    topics["sentry"] = [{"s": "gg_welcome"}, {"q": "gg_halt", "ok": ["gg_friend", "gg_visitor"], "bad": BAD, "reOk": "gg_pass"}]
    person("sergeant", "sergeant", "sergeant")
    acts = ["march", "exercise", "salute", "shoot", "clean", "climb", "guard", "drive", "flag"]
    topics.update(_variants("sergeant", lambda k: ([{"s": "sg_attention"}] if k == 0 else []) + [
        {"q": "sg_what", "ok": ["act_" + a for a in _pick(acts, k)], "bad": BAD, "reOk": "sg_good"}], 3))
    person("armorer", "armorer", "soldier2")
    topics.update(_variants("armorer", lambda k: ([{"s": "ar_welcome"}] if k == 0 else []) + [
        q_items("q_gear", GEAR, "lf_", animal_ids[:30], "see_", k, "ar_careful"),
        q_items("q_gear", GEAR, "lf_", animal_ids[30:60], "see_", k + 9, None)], 9))
    person("pilot", "pilot", "pilot")
    topics.update(_variants("pilot", lambda k: ([{"s": "pl_welcome"}] if k == 0 else []) + [
        {"q": "q_fav_aircraft", "ok": ["fv_" + x for x in AIR], "bad": ["fv_" + x for x in _pick(GROUND, k)],
         "reOk": "pl_fly"}], 2))
    person("mechanic", "mechanic", "mechanic")
    topics.update(_variants("mechanic", lambda k: ([{"s": "me_welcome"}] if k == 0 else []) + [
        {"q": "q_fav_vehicle", "ok": ["fv_" + x for x in _pick(GROUND, k)], "bad": ["fv_" + x for x in AIR],
         "reOk": "me_fix"}], 2))
    person("officer", "officer", "officer")
    topics["officer"] = [{"s": "of_morning"}, {"q": "how_are_you", "ok": ["fine_thanks", "so_so", "great"],
                                              "bad": ["bye", "sorry", "welcome"], "re": {"fine_thanks": "glad", "great": "glad"}},
                         {"s": "of_proud"}, {"s": "of_flag"}]
    person("radio_operator", "radio_operator", "soldier")
    topics["radio_operator"] = [{"q": "ro_over", "ok": ["ro_hear"], "bad": BAD}]
    person("recruit", "recruit", "recruit")
    topics["recruit"] = [{"q": "rc_tired", "ok": ["rc_no_sir", "rc_yes_sir"], "bad": BAD},
                         {"q": "q_fav_vehicle", "ok": ["fv_" + x for x in SEAV], "bad": ["fv_" + x for x in AIR[:2]]}]
    person("army_medic", "army_medic", "medic")
    topics["army_medic"] = [{"q": "bm_hurt", "ok": ["yes_please", "no_thanks"], "bad": ["bye", "sorry", "welcome"], "reOk": "bm_rest"}]

    # the park
    person("ranger", "ranger", "ranger")
    topics.update(_variants("ranger", lambda k: ([{"s": "rn_welcome"}] if k == 0 else [{"s": "rn_quiet"}] if k == 1 else [])
                            + [q_items("q_see_what", WILD, "see_", GEAR, "lf_", k),
                               q_items("q_fav_animal", WILD, "fv_", VEHICLES, "fv_", k + 5, "like_it_here")], 7))
    person("camper", "camper", "camper")
    camp = ["camp", "roast", "swim", "row", "picnic", "climb", "exercise"]
    topics.update(_variants("camper", lambda k: ([{"s": "cp_welcome"}] if k == 0 else [{"s": "cp_cold"}] if k == 1 else [])
                            + [{"q": "q_doing", "ok": ["act_" + a for a in _pick(camp, k)],
                                "bad": ["act_" + a for a in _pick(["shoot", "pray", "salute", "organ", "march", "radio"], k)],
                                "reOk": "cp_fire"}], 3))

    # the zoo
    person("ticket_seller", "cashier", "clerk1")
    topics["ticket_seller"] = [{"q": "tk_q", "ok": ["tk_one", "tk_two"], "bad": BAD, "reOk": "tk_enjoy"}, {"s": "tk_map"}]
    half = len(ZOO) // 2
    for npc, pool, spr in (("zookeeper", ZOO[:half], "keeper"), ("zookeeper2", ZOO[half:], "keeper2")):
        person(npc, "zookeeper", spr)
        topics.update(_variants(npc, lambda k, pool=pool: ([{"s": "zk_welcome"}] if k == 0 else [{"s": "zk_gentle"}] if k == 1 else [])
                                + [q_items("q_fav_animal", pool, "fv_", GEAR, "lf_", k),
                                   q_items("q_see_what", pool, "see_", VEHICLES, "fv_", k + 7, "zk_big")], 6))
    person("veterinarian", "veterinarian", "vet")
    topics["veterinarian"] = [{"q": "vet_q", "ok": ["vet_medicine"], "bad": BAD}, {"s": "zk_hungry"},
                              {"q": "zk_feed_q", "ok": ["act_feed", "act_watch"], "bad": BAD}]
    person("aq_keeper", "zookeeper", "keeper2")
    topics.update(_variants("aq_keeper", lambda k: [q_items("q_see_what", SEA, "see_", GEAR, "lf_", k),
                                                    q_items("q_fav_animal", SEA, "fv_", VEHICLES, "fv_", k + 4)], 4))

    # the church
    person("priest", "priest", "priest")
    topics["priest"] = [{"s": "pr_welcome"},
                        {"q": "pr_candle_q", "ok": ["yes_please", "no_thanks"], "bad": ["bye", "sorry", "welcome"],
                         "re": {"yes_please": "pr_candle_ok"}},
                        {"s": "pr_quiet"}, {"s": "pr_bless"}]
    person("organist", "organist", "organist")
    topics["organist"] = [{"q": "og_music_q", "ok": ["yes_please", "no_thanks"], "bad": ["bye", "sorry", "welcome"], "reOk": "og_play"},
                          {"q": "pr_sing_q", "ok": ["yes_please", "no_thanks"], "bad": BAD}]
    person("parishioner", "parishioner", "parishioner")
    topics["parishioner"] = [{"s": "pa_pray"}, {"q": "q_doing", "ok": ["act_pray", "act_candle", "act_bell"],
                                                "bad": ["act_shoot", "act_swim", "act_march"], "reOk": "pa_bell"}]

    # restaurants and the mess hall
    prices = set()
    chef_sprites = ["cook0", "cook1"]
    waiter_sprites = ["waiter0", "waiter1", "waiter2"]
    drink_words = ["coffee", "juice", "tea", "water", "milk", "lemonade", "soda", "milkshake", "green_tea", "smoothie"]
    for idx, (sid, (concept, colour, icon, drinks)) in enumerate(DINING.items()):
        items = shops[sid]
        mine = [c for c, _ in items if c not in drink_words]
        others = [c for s2, it in shops.items() if s2 != sid for c, _ in it if c not in mine and c not in drink_words]
        if sid == "mess":
            role, npc, sprite = "cook", "cook_mess", "cook0"
        else:
            role, npc, sprite = "waiter", "waiter_" + sid, waiter_sprites[idx % 3]
        person(npc, role, sprite)
        for n in range(3):
            ok = [p for p in dict.fromkeys("want_" + c for c in _pick(mine, n)) if p in phrases or p in out]
            bad = [p for p in dict.fromkeys("want_" + c for c in _pick(others, n + idx)) if (p in phrases or p in out) and p not in ok]
            if not ok or len(bad) < 2:
                continue
            q = "cook_q" if n % 2 == 0 else "wt_ready"
            steps = [{"q": q, "ok": ok, "bad": bad, "reOk": "ba_coming"},
                     {"q": "cook_drink_q", "ok": drinks, "bad": ["bye", "sorry", "like_bread"], "reOk": "ba_coming"}]
            if n == 0 and sid != "mess":
                steps.insert(0, {"s": "wt_table"})
            topics[npc if n == 0 else "%s%d" % (npc, n + 1)] = steps
        if sid != "mess":
            chef = "chef_" + sid
            person(chef, "chef", chef_sprites[idx % 2])
            topics.update(_variants(chef, lambda k: ([{"s": "ch_welcome"}] if k == 0 else [{"s": "ch_fresh"}] if k == 1 else [])
                                    + [q_items("q_fav_dish", mine, "fv_", animal_ids, "fv_", k, "ch_hot")], 3))
        shops_json[sid] = {"concept": concept, "npc": npc, "floor": 0, "food": True, "colour": colour, "sign": icon,
                           "items": [{"id": c, "price": p, "icon": "i_" + c} for c, p in items]}
        prices.update(p for _, p in items)

    zones.update({
        "avenue": ("street_avenue", "where_avenue"), "base": ("military_base", "where_base"),
        "barracks": ("barracks", "where_barracks"), "armory": ("armory", "where_armory"),
        "mess_hall": ("mess_hall", "where_mess_hall"), "motor_pool": ("motor_pool", "where_motor_pool"),
        "firing_range": ("firing_range", "where_firing_range"), "obstacle_course": ("obstacle_course", "where_obstacle_course"),
        "parade_ground": ("parade_ground", "where_parade_ground"), "airfield": ("airfield", "where_airfield"),
        "zoo": ("zoo", "where_zoo"), "savanna": ("savanna", "where_savanna"), "jungle": ("jungle", "where_jungle"),
        "arctic": ("arctic", "where_arctic"), "aviary": ("aviary", "where_aviary"), "reptile": ("reptile_house", "where_reptile"),
        "aquarium": ("aquarium", "where_aquarium"), "wild": ("wildlife_park", "where_wild"),
        "campsite": ("campsite", "where_campsite"), "church": ("church", "where_church"),
        "row": ("restaurant", "where_row"), "trattoria": ("trattoria", "where_trattoria"),
        "steakhouse": ("steakhouse", "where_steakhouse"), "bistro": ("bistro", "where_bistro"),
        "curry": ("curry_house", "where_curry"), "seafood": ("seafood_restaurant", "where_seafood"),
        "diner": ("diner", "where_diner"),
    })
    return {"words": words, "acc": shop_acc, "phrases": out, "npcs": npcs, "topics": topics, "zones": zones,
            "shops": shops_json, "prices": prices}
