"""Who lives in Lingo Town and what they talk about.

An NPC conversation is a list of steps:
  {"q": phrase, "ok": [replies that fit], "bad": [replies that do not], "re": {reply: phrase}, "reOk": phrase}
      the NPC says `q`; the player is offered one fitting reply and up to two that do not fit
  {"s": phrase}      the NPC just says something
  {"give": item}     the NPC gives the player an item (once per day per topic)
`re` answers a particular reply; `reOk` answers any fitting reply that has no `re` entry.
"""

# id: (concept, sprite, {lang: (name, reading)})
NPCS = {
    "grandma":      ("grandma", "grandma",
                     {"ru": ("Нина'", ""), "es": ("Rosa", ""), "ar": ("فَاطِمَة", ""), "ja": ("ハナ", "")}),
    "gardener":     ("gardener", "gardener",
                     {"ru": ("Пётр", ""), "es": ("Mateo", ""), "ar": ("كَرِيم", ""), "ja": ("ケン", "")}),
    "shopkeeper":   ("shopkeeper", "shopkeeper",
                     {"ru": ("А'нна", ""), "es": ("Lucía", ""), "ar": ("لَيْلَى", ""), "ja": ("ユキ", "")}),
    "street_cleaner": ("street_cleaner", "cleaner",
                     {"ru": ("Серге'й", ""), "es": ("Carlos", ""), "ar": ("يُوسُف", ""), "ja": ("タロウ", "")}),
    "fisherman":    ("fisherman", "fisher",
                     {"ru": ("Ива'н", ""), "es": ("Pablo", ""), "ar": ("عُمَر", ""), "ja": ("ゴロウ", "")}),
    "child":        ("child", "kid",
                     {"ru": ("Ми'ша", ""), "es": ("Diego", ""), "ar": ("أَحْمَد", ""), "ja": ("ソウタ", "")}),
    "builder":      ("builder", "builder",
                     {"ru": ("Андре'й", ""), "es": ("Javier", ""), "ar": ("خَالِد", ""), "ja": ("ダイスケ", "")}),
}

BAD = ["bye", "thanks", "sorry"]

TOPICS = {
    # every NPC, the first time and any time after
    "meet": [
        {"q": "hello", "ok": ["hello", "hi"], "bad": ["bye", "thanks", "sorry"]},
        {"q": "my_name_npc_you", "ok": ["my_name_you"], "bad": ["fine_thanks", "yes", "bye"]},
        {"q": "nice_meet", "ok": ["nice_meet_too"], "bad": ["sorry", "no", "welcome"]},
    ],
    "howare": [
        {"q": "how_are_you", "ok": ["fine_thanks", "so_so", "great"], "bad": ["bye", "sorry", "welcome"],
         "re": {"fine_thanks": "glad", "great": "glad"}},
        {"q": "nice_day", "ok": ["yes", "me_too"], "bad": ["bye", "sorry", "welcome"], "reOk": "very_good"},
    ],
    # one of their own
    "grandma": [
        {"q": "gm_sleep", "ok": ["in_bedroom"], "bad": ["in_kitchen", "in_bathroom", "in_living_room"], "reOk": "very_good"},
        {"q": "gm_cook", "ok": ["in_kitchen"], "bad": ["in_bedroom", "in_bathroom", "in_living_room"], "reOk": "very_good"},
        {"q": "gm_tv", "ok": ["in_living_room"], "bad": ["in_kitchen", "in_bedroom", "in_bathroom"], "reOk": "very_good"},
        {"q": "gm_wash", "ok": ["in_bathroom"], "bad": ["in_kitchen", "in_bedroom", "in_living_room"], "reOk": "very_good"},
        {"q": "gm_hungry", "ok": ["hungry_yes"], "bad": ["bye", "sorry", "no"], "reOk": "gm_bread"},
        {"give": "bread"},
    ],
    "gardener": [
        {"q": "gd_like_q", "ok": ["like_flowers", "dont_like"], "bad": BAD,
         "re": {"like_flowers": "gd_glad", "dont_like": "gd_pity"}},
        {"q": "gd_color_q", "ok": ["fav_red", "fav_blue", "fav_green", "fav_yellow", "fav_white"],
         "bad": ["like_flowers", "bye", "thanks"], "reOk": "nice_color"},
    ],
    "shopkeeper": [
        {"q": "sk_food_q", "ok": ["like_apples", "like_bread", "like_cheese", "like_cake"], "bad": BAD, "reOk": "sk_have_all"},
        {"q": "sk_pay_q", "ok": ["count_yes", "count_no"], "bad": ["bye", "sorry", "like_bread"], "reOk": "sk_count_ok"},
    ],
    "street_cleaner": [
        {"q": "sc_see_q", "ok": ["see_car", "see_tree", "see_bird"], "bad": ["have_cat", "like_flowers", "hungry_yes"],
         "reOk": "sc_careful"},
        {"q": "sc_leaves_q", "ok": ["many_leaves", "few_leaves"], "bad": ["bye", "like_fishing", "have_dog"],
         "reOk": "sc_leaves_ok"},
    ],
    "fisherman": [
        {"q": "fi_like_q", "ok": ["like_fishing", "dont_like"], "bad": ["bye", "thanks", "hungry_yes"],
         "re": {"like_fishing": "great", "dont_like": "gd_pity"}},
        {"q": "fi_pond_q", "ok": ["pond_carp", "pond_goldfish"], "bad": ["pond_car", "bye", "sorry"],
         "re": {"pond_car": "fi_laugh"}, "reOk": "fi_right"},
    ],
    "child": [
        {"q": "kd_pet_q", "ok": ["have_cat", "have_dog", "have_none"], "bad": BAD,
         "re": {"have_cat": "kd_cool", "have_dog": "kd_cool", "have_none": "gd_pity"}},
        {"q": "kd_animal_q", "ok": ["like_dogs", "like_cats", "like_rabbits"], "bad": ["see_car", "like_bread", "bye"],
         "reOk": "kd_cool"},
    ],
    "builder": [
        {"q": "bd_kitchen_q", "ok": ["a_fridge", "a_stove"], "bad": ["a_bed", "a_piano", "bye"], "reOk": "very_good"},
        {"q": "bd_bedroom_q", "ok": ["a_bed"], "bad": ["a_fridge", "a_stove", "a_piano"], "reOk": "very_good"},
    ],
}

# said by someone you already know, instead of a topic
IDLE = ["nice_day", "good_to_see", "see_you"]

# what the "what are we doing" question can be, and which phrase says it
ACTIONS = {
    "walk": "act_walk", "cross": "act_cross", "stand": "act_stand", "sit": "act_sit", "sleep": "act_sleep",
    "fish": "act_fish", "sweep": "act_sweep", "water": "act_water", "shop": "act_shop", "talk": "act_talk",
    "bike": "act_bike", "pet": "act_pet",
}

# zone -> concept shown as its name, and the phrase for "we are in the ..."
ZONES = {
    "home": ("house", "where_home"),
    "kitchen": ("kitchen", "where_kitchen"),
    "living_room": ("living_room", "where_living_room"),
    "bedroom": ("bedroom", "where_bedroom"),
    "bathroom": ("bathroom", "where_bathroom"),
    "study": ("study", "where_study"),
    "guest_room": ("guest_room", "where_guest_room"),
    "front_yard": ("front_yard", "where_front_yard"),
    "backyard": ("backyard", "where_backyard"),
    "street_flower": ("street_flower", "where_street"),
    "street_market": ("street_market", "where_street"),
    "store": ("store", "where_store"),
    "park": ("park", "where_park"),
}

# only these are the same as a Russian accusative object after "I'd like"
ORDER_FORMS = {"ru": {"water": "во'ду"}}


# the second wave: school, café, trail and small talk
from content_talk2 import NPCS2, TOPICS2, ZONES2  # noqa: E402

NPCS.update(NPCS2)
TOPICS.update(TOPICS2)
ZONES.update(ZONES2)
