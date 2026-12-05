"""The second wave of Lingo Town: the school, the café, the trail, and many more things to talk about.

Merged into content_talk.NPCS / TOPICS / ZONES at the bottom of content_talk.py.

Topic naming: an NPC's own topics are "<id>", "<id>2", "<id>3" ... ; the engine picks the one it
asked longest ago.  "chat_*" topics are small talk any NPC can start (sports, work, news, school,
yesterday, tomorrow, family, weather, food, free time).
"""

BAD = ["bye", "thanks", "sorry"]

NPCS2 = {
    "newsagent": ("newsagent", "newsie",
                  {"ru": ("Ви'ктор", ""), "es": ("Andrés", ""), "ar": ("سَمِير", ""), "ja": ("ヒロシ", "")}),
    "pupil":     ("pupil", "pupil",
                  {"ru": ("Ка'тя", ""), "es": ("Sofía", ""), "ar": ("سَلْمَى", ""), "ja": ("ミキ", "")}),
    "coach":     ("coach", "coach",
                  {"ru": ("Дми'трий", ""), "es": ("Raúl", ""), "ar": ("طَارِق", ""), "ja": ("ケンジ", "")}),
    "teacher":   ("teacher", "teacher",
                  {"ru": ("Еле'на", ""), "es": ("Marta", ""), "ar": ("هُدَى", ""), "ja": ("サクラ", "")}),
    "librarian": ("librarian", "librarian",
                  {"ru": ("О'льга", ""), "es": ("Inés", ""), "ar": ("مَرْيَم", ""), "ja": ("アヤ", "")}),
    "barista":   ("barista", "barista",
                  {"ru": ("Макси'м", ""), "es": ("Elena", ""), "ar": ("رَنَا", ""), "ja": ("リョウ", "")}),
    "hiker":     ("hiker", "hiker",
                  {"ru": ("Алексе'й", ""), "es": ("Tomás", ""), "ar": ("هَادِي", ""), "ja": ("ジュン", "")}),
}


def _q(q, ok, bad=None, re=None, reOk=None):
    d = {"q": q, "ok": ok, "bad": bad or BAD}
    if re:
        d["re"] = re
    if reOk:
        d["reOk"] = reOk
    return d


TOPICS2 = {
    # ---------------------------------------------------------------- the people of the new places
    "newsagent": [_q("ns_read_q", ["news_yes", "news_no"], re={"news_yes": "ns_good", "news_no": "gd_pity"})],
    "newsagent2": [_q("ns_today_q", ["news_game", "news_rain", "news_market"], reOk="ns_thanks")],
    "newsagent3": [_q("ns_buy_q", ["want_paper", "want_magazine"], reOk="ns_enjoy")],
    "pupil": [_q("pu_school_q", ["like_school", "dont_like"], re={"like_school": "great", "dont_like": "gd_pity"})],
    "pupil2": [_q("pu_subject_q", ["subj_math", "subj_art", "subj_music", "subj_history"], reOk="pu_cool")],
    "pupil3": [_q("hw_q", ["hw_yes", "hw_no"], re={"hw_yes": "hw_good", "hw_no": "hw_pity"})],
    "coach": [_q("co_sport_q", ["like_soccer", "like_basketball", "like_tennis", "like_swimming"], reOk="co_good")],
    "coach2": [_q("co_team_q", ["team_yes", "team_no"], re={"team_yes": "co_teamwork", "team_no": "co_join"})],
    "coach3": [_q("co_game_q", ["game_we_won", "game_they_won", "game_not_seen"], reOk="co_next")],
    "teacher": [_q("te_subject_q", ["study_math", "study_history", "study_science", "study_geography"],
                   reOk="te_good")],
    "teacher2": [_q("te_exam_q", ["ready_yes", "ready_no"], re={"ready_yes": "te_luck", "ready_no": "te_practice"})],
    "teacher3": [_q("hw_q", ["hw_yes", "hw_no"], re={"hw_yes": "hw_good", "hw_no": "hw_pity"})],
    "librarian": [_q("li_read_q", ["read_books", "read_stories", "read_news"], reOk="li_nice")],
    "librarian2": [{"s": "li_quiet"},
                   _q("li_borrow_q", ["yes_please", "no_thanks"], bad=["bye", "sorry", "like_bread"],
                      re={"yes_please": "li_here", "no_thanks": "li_asyou"})],
    "librarian3": [_q("li_when_q", ["read_morning", "read_evening"], reOk="very_good")],
    "barista": [_q("ba_order_q", ["want_coffee", "want_tea", "want_juice"], bad=["bye", "sorry", "like_bread"],
                   reOk="ba_coming")],
    "barista2": [_q("ba_sugar_q", ["with_sugar", "without_sugar"], reOk="ba_ok")],
    "barista3": [_q("ba_temp_q", ["hot_please", "cold_please"], reOk="ba_ok")],
    "hiker": [_q("hi_hike_q", ["like_hiking", "dont_like"], re={"like_hiking": "great", "dont_like": "hi_try"})],
    "hiker2": [_q("hi_see_q", ["see_deer", "see_squirrel", "see_bird"], bad=["see_car", "bye", "thanks"],
                  reOk="hi_yes")],
    "hiker3": [_q("weather_q", ["weather_sunny", "weather_cloudy", "weather_rainy"], reOk="very_good")],

    # ---------------------------------------------------------------- small talk for anyone
    "chat_sports": [
        _q("cs_like_q", ["like_soccer", "like_basketball", "like_swimming"], reOk="great"),
        _q("cs_when_q", ["play_morning", "play_evening", "play_weekend"], reOk="very_good"),
    ],
    "chat_work": [
        _q("cw_what_q", ["work_doctor", "work_cook", "work_driver", "work_artist"], reOk="cw_nice"),
        _q("cw_like_q", ["job_like", "job_hard"], re={"job_like": "glad", "job_hard": "cw_hard"}),
    ],
    "chat_news": [
        _q("cn_heard_q", ["news_heard", "news_notheard"], re={"news_heard": "cn_tell", "news_notheard": "cn_nothing"}),
        _q("cn_tomorrow_q", ["tomorrow_sunny", "tomorrow_rain"], reOk="very_good"),
    ],
    "chat_school": [
        _q("pu_subject_q", ["subj_math", "subj_art", "subj_music", "subj_history"], reOk="pu_cool"),
        _q("studied_q", ["studied_yes", "studied_no"], re={"studied_yes": "great", "studied_no": "gd_pity"}),
    ],
    "chat_yesterday": [
        _q("cy_q", ["yday_park", "yday_cook", "yday_read"], reOk="cy_nice"),
        _q("cy2_q", ["slept_well", "slept_badly"], re={"slept_well": "glad", "slept_badly": "gd_pity"}),
    ],
    "chat_tomorrow": [
        _q("ct_q", ["tom_fish", "tom_friends", "tom_work"], reOk="ct_plan"),
        _q("ct2_q", ["eve_cook", "eve_tv", "eve_walk"], reOk="ct_plan"),
    ],
    "chat_family": [
        _q("cf_q", ["fam_big", "fam_small"], reOk="very_good"),
        _q("cf2_q", ["have_brother", "have_sister", "have_neither"], reOk="cf_nice"),
    ],
    "chat_weather": [
        _q("weather_q", ["weather_sunny", "weather_cloudy", "weather_rainy"], reOk="very_good"),
        _q("winter_q", ["winter_cold", "winter_snow"], bad=["summer_hot", "bye", "sorry"], reOk="very_good"),
    ],
    "chat_food": [
        _q("cfd_q", ["bf_bread", "bf_rice", "bf_soup"], reOk="very_good"),
        _q("cfd2_q", ["drink_coffee", "drink_tea", "drink_juice"], reOk="very_good"),
    ],
    "chat_free": [
        _q("cfr_q", ["free_read", "free_walk", "free_music", "free_sport"], reOk="cfr_nice"),
        _q("cfr2_q", ["go_park", "go_lake", "go_forest"], reOk="cfr_nice"),
    ],
}

ZONES2 = {
    "street_school": ("street_school", "where_street"),
    "schoolyard": ("schoolyard", "where_schoolyard"),
    "field": ("field", "where_field"),
    "hallway": ("hallway", "where_hallway"),
    "classroom": ("classroom", "where_classroom"),
    "library": ("library", "where_library"),
    "art_room": ("art_room", "where_art_room"),
    "cafeteria": ("cafeteria", "where_cafeteria"),
    "gym": ("gym", "where_gym"),
    "cafe": ("cafe", "where_cafe"),
    "trail": ("trail", "where_trail"),
    "bridge": ("bridge", "where_bridge"),
    "forest": ("forest", "where_forest"),
    "lake": ("lake", "where_lake"),
    "lookout": ("lookout", "where_lookout"),
}
