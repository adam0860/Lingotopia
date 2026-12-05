"""Lessons the teacher gives: arithmetic, days of the week, opposites and the body.

Generated rather than typed, because the sentences are the same shape with different numbers and
words.  build(by_id) -> (phrases, topics) in the same shape as build_content uses.
"""
import random

import numwords

LANGS = ["ru", "es", "ar", "ja"]

# hand-written lesson openers and body questions: id -> (en, ru, es, ar, ja, jr)
HAND = {
    "te_l_math": ("Let's practice math!", "Дава'йте попрактику'емся в матема'тике!", "¡Practiquemos matemáticas!",
                  "لِنَتَدَرَّبْ عَلَى الرِّيَاضِيَّات!", "算数の練習をしましょう！", "さんすうのれんしゅうをしましょう！"),
    "te_l_days": ("Let's practice the days of the week!", "Дава'йте повтори'м дни неде'ли!",
                  "¡Practiquemos los días de la semana!", "لِنَتَدَرَّبْ عَلَى أَيَّامِ الأُسْبُوع!",
                  "曜日の練習をしましょう！", "ようびのれんしゅうをしましょう！"),
    "te_l_opp": ("Let's practice opposites!", "Дава'йте попрактику'емся в противополо'жных слова'х!",
                 "¡Practiquemos los contrarios!", "لِنَتَدَرَّبْ عَلَى الأَضْدَاد!",
                 "反対の言葉の練習をしましょう！", "はんたいのことばのれんしゅうをしましょう！"),
    "te_l_body": ("Let's learn about the body!", "Дава'йте поговори'м о те'ле!", "¡Hablemos del cuerpo!",
                  "لِنَتَعَلَّمْ عَنِ الجِسْم!", "体について勉強しましょう！", "からだについてべんきょうしましょう！"),
    "te_l_done": ("Excellent work today!", "Сего'дня вы отли'чно порабо'тали!", "¡Excelente trabajo hoy!",
                  "عَمَلٌ مُمْتَازٌ اليَوْم!", "今日はよくがんばりました！", "きょうはよくがんばりました！"),
    "q_body_see": ("What do we see with?", "Чем мы ви'дим?", "¿Con qué vemos?", "بِمَاذَا نَرَى؟",
                   "何で見ますか。", "なにでみますか。"),
    "a_body_eyes": ("With our eyes.", "Глаза'ми.", "Con los ojos.", "بِالعَيْنَيْن.", "目で見ます。", "めでみます。"),
    "q_body_hear": ("What do we hear with?", "Чем мы слы'шим?", "¿Con qué oímos?", "بِمَاذَا نَسْمَع؟",
                    "何で聞きますか。", "なにできききますか。"),
    "a_body_ears": ("With our ears.", "У'шами.", "Con las orejas.", "بِالأُذُنَيْن.", "耳で聞きます。", "みみでききます。"),
    "q_body_smell": ("What do we smell with?", "Чем мы чу'вствуем за'пахи?", "¿Con qué olemos?", "بِمَاذَا نَشُمّ؟",
                     "何でにおいをかぎますか。", "なにでにおいをかぎますか。"),
    "a_body_nose": ("With our nose.", "Но'сом.", "Con la nariz.", "بِالأَنْف.", "鼻でかぎます。", "はなでかぎます。"),
    "q_body_walk": ("What do we walk with?", "Чем мы хо'дим?", "¿Con qué caminamos?", "بِمَاذَا نَمْشِي؟",
                    "何で歩きますか。", "なにであるきますか。"),
    "a_body_feet": ("With our feet.", "Нога'ми.", "Con los pies.", "بِالقَدَمَيْن.", "足で歩きます。", "あしであるきます。"),
    "q_body_eat": ("What do we eat with?", "Чем мы ку'шаем?", "¿Con qué comemos?", "بِمَاذَا نَأْكُل؟",
                   "何で食べますか。", "なにでたべますか。"),
    "a_body_mouth": ("With our mouth.", "Ртом.", "Con la boca.", "بِالفَم.", "口で食べます。", "くちでたべます。"),
    "q_body_write": ("What do we write with?", "Чем мы пи'шем?", "¿Con qué escribimos?", "بِمَاذَا نَكْتُب؟",
                     "何で書きますか。", "なにでかきますか。"),
    "a_body_hand": ("With our hand.", "Руко'й.", "Con la mano.", "بِاليَد.", "手で書きます。", "てでかきます。"),
}

BODY_QA = [("q_body_see", "a_body_eyes"), ("q_body_hear", "a_body_ears"), ("q_body_smell", "a_body_nose"),
           ("q_body_walk", "a_body_feet"), ("q_body_eat", "a_body_mouth"), ("q_body_write", "a_body_hand")]

PAIRS = [("big", "small"), ("hot", "cold"), ("old", "new"), ("fast", "slow"), ("tall", "short"),
         ("happy", "sad"), ("clean", "dirty"), ("full", "empty"), ("heavy", "light")]
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]


def _num(n):
    """number n as a dict {lang: text}, plus Japanese reading."""
    t, jr = {}, ""
    for l in LANGS:
        text, reading = numwords.words(l, n)
        t[l] = text
        if l == "ja":
            jr = reading
    return t, jr


def _ph(en, t, jr=""):
    return {"en": en, "t": t, "r": {"ja": jr} if jr and jr != t["ja"] else {}}


def _cap(s):
    return s[:1].upper() + s[1:]


def build(by_id):
    phrases, topics = {}, {}

    for pid, (en, ru, es, ar, ja, jr) in HAND.items():
        phrases[pid] = _ph(en, {"ru": ru, "es": es, "ar": ar, "ja": ja}, jr)

    # ---- numbers as answers
    for n in range(0, 31):
        t, jr = _num(n) if n else ({"ru": "ноль", "es": "cero", "ar": "صِفْر", "ja": "ゼロ"}, "")
        a = {"ru": _cap(t["ru"]) + ".", "es": _cap(t["es"]) + ".", "ar": t["ar"] + ".", "ja": t["ja"] + "。"}
        phrases["ls_n_%d" % n] = _ph("%d." % n, a, (jr + "。") if jr else "")

    def num_phrase(pid, en, tpl, nums):
        """tpl: per-language template with {a} {b}; Japanese reading template in tpl['jr']."""
        t, r = {}, tpl["jr"]
        for l in LANGS:
            s = tpl[l]
            for k, n in nums.items():
                s = s.replace("{%s}" % k, _num(n)[0][l])
            t[l] = s
        for k, n in nums.items():
            r = r.replace("{%s}" % k, _num(n)[1])
        phrases[pid] = _ph(en, t, r)

    OPS = {
        "add": ("How much is {a} plus {b}?",
                {"ru": "Ско'лько бу'дет {a} плюс {b}?", "es": "¿Cuánto es {a} más {b}?",
                 "ar": "كَمْ يُسَاوِي {a} زَائِد {b}؟", "ja": "{a}たす{b}はいくつですか。",
                 "jr": "{a}たす{b}はいくつですか。"}),
        "sub": ("How much is {a} minus {b}?",
                {"ru": "Ско'лько бу'дет {a} ми'нус {b}?", "es": "¿Cuánto es {a} menos {b}?",
                 "ar": "كَمْ يُسَاوِي {a} نَاقِص {b}؟", "ja": "{a}ひく{b}はいくつですか。",
                 "jr": "{a}ひく{b}はいくつですか。"}),
        "mul": ("How much is {a} times {b}?",
                {"ru": "Ско'лько бу'дет {a} умно'жить на {b}?", "es": "¿Cuánto es {a} por {b}?",
                 "ar": "كَمْ يُسَاوِي {a} فِي {b}؟", "ja": "{a}かける{b}はいくつですか。",
                 "jr": "{a}かける{b}はいくつですか。"}),
    }

    def math_topic(name, kind, pairs):
        steps = [{"s": "te_l_math"}]
        rng = random.Random(name)
        for a, b in pairs:
            res = {"add": a + b, "sub": a - b, "mul": a * b}[kind]
            pid = "ls_%s_%d_%d" % (kind, a, b)
            en, tpl = OPS[kind]
            num_phrase(pid, en.replace("{a}", str(a)).replace("{b}", str(b)), tpl, {"a": a, "b": b})
            wrong = [w for w in {res + 1, res - 1, res + 2, res - 2, res + 10, res * 2} if 0 <= w <= 30 and w != res]
            rng.shuffle(wrong)
            steps.append({"q": pid, "ok": ["ls_n_%d" % res], "bad": ["ls_n_%d" % w for w in wrong[:2]],
                          "reOk": "very_good"})
        steps.append({"s": "te_l_done"})
        topics[name] = steps

    math_topic("teacher4", "add", [(2, 3), (4, 3), (5, 2), (6, 3)])
    math_topic("teacher5", "add", [(8, 5), (9, 7), (6, 8), (12, 4)])
    math_topic("teacher6", "sub", [(5, 2), (9, 4), (12, 5), (15, 8)])
    math_topic("teacher7", "mul", [(2, 3), (3, 4), (2, 8), (4, 5)])

    # ---- days of the week
    def day_text(d):
        c = by_id[d]
        t = dict(c["t"])
        t["es"] = t["es"][3:] if t["es"].startswith("el ") else t["es"]
        return t, c["r"].get("ja", "")

    def day_phrase(pid, en, tpl, d, extra=None):
        t, jr = {}, tpl["jr"]
        dt, dr = day_text(d)
        for l in LANGS:
            t[l] = tpl[l].replace("{d}", dt[l])
        jr = jr.replace("{d}", dr or dt["ja"])
        phrases[pid] = _ph(en, t, jr)

    for d in DAYS:
        dt, dr = day_text(d)
        a = {"ru": _cap(dt["ru"]) + ".", "es": _cap(dt["es"]) + ".", "ar": dt["ar"] + ".",
             "ja": dt["ja"] + "です。"}
        phrases["ans_" + d] = _ph(d.capitalize() + ".", a, (dr + "です。") if dr else "")
        day_phrase("ls_tom_" + d, "Today is %s. What day is tomorrow?" % d.capitalize(),
                   {"ru": "Сего'дня — {d}. Како'й день за'втра?", "es": "Hoy es {d}. ¿Qué día es mañana?",
                    "ar": "اليَوْمُ هُوَ {d}. مَا اسْمُ يَوْمِ الغَدِ؟", "ja": "今日は{d}です。明日は何曜日ですか。",
                    "jr": "きょうは{d}です。あしたはなんようびですか。"}, d)
        day_phrase("ls_yes_" + d, "Today is %s. What day was yesterday?" % d.capitalize(),
                   {"ru": "Сего'дня — {d}. Како'й день был вчера'?", "es": "Hoy es {d}. ¿Qué día fue ayer?",
                    "ar": "اليَوْمُ هُوَ {d}. مَا اسْمُ يَوْمِ أَمْسِ؟", "ja": "今日は{d}です。昨日は何曜日でしたか。",
                    "jr": "きょうは{d}です。きのうはなんようびでしたか。"}, d)

    rng = random.Random("days")
    days_steps = [{"s": "te_l_days"}]
    for i in range(4):
        today = rng.choice(DAYS)
        idx = DAYS.index(today)
        if i % 2 == 0:
            right, q = DAYS[(idx + 1) % 7], "ls_tom_" + today
        else:
            right, q = DAYS[(idx - 1) % 7], "ls_yes_" + today
        wrong = [d for d in DAYS if d not in (right, today)]
        rng.shuffle(wrong)
        days_steps.append({"q": q, "ok": ["ans_" + right], "bad": ["ans_" + w for w in wrong[:2]],
                           "reOk": "very_good"})
    days_steps.append({"s": "te_l_done"})
    topics["teacher8"] = days_steps

    # ---- opposites
    opp = {}
    for a, b in PAIRS:
        opp[a], opp[b] = b, a
    for w in opp:
        c = by_id[w]
        t = {l: c["t"][l] for l in LANGS}
        jr_word = c["r"].get("ja", "")
        phrases["opp_q_" + w] = _ph(
            'What is the opposite of "%s"?' % w,
            {"ru": "Как сказа'ть наоборо'т: «%s»?" % t["ru"], "es": "¿Cuál es lo contrario de «%s»?" % t["es"],
             "ar": "مَا عَكْسُ «%s»؟" % t["ar"], "ja": "「%s」の反対は何ですか。" % t["ja"]},
            "「%s」のはんたいはなんですか。" % (jr_word or t["ja"]))
        phrases["ans_" + w] = _ph(
            w + ".",
            {"ru": _cap(t["ru"]) + ".", "es": _cap(t["es"]) + ".", "ar": t["ar"] + ".", "ja": t["ja"] + "です。"},
            ((jr_word or t["ja"]) + "です。"))
    words = list(opp)
    for name, seed in (("teacher9", "opp1"), ("teacher10", "opp2")):
        rng = random.Random(seed)
        pool = words[:]
        rng.shuffle(pool)
        steps = [{"s": "te_l_opp"}]
        used = set()
        for w in pool:
            if w in used or opp[w] in used:
                continue
            used.update([w, opp[w]])
            wrong = [x for x in words if x not in (w, opp[w])]
            rng.shuffle(wrong)
            steps.append({"q": "opp_q_" + w, "ok": ["ans_" + opp[w]], "bad": ["ans_" + x for x in wrong[:2]],
                          "reOk": "very_good"})
            if len(steps) == 5:
                break
        steps.append({"s": "te_l_done"})
        topics[name] = steps

    # ---- body
    rng = random.Random("body")
    steps = [{"s": "te_l_body"}]
    order = BODY_QA[:]
    rng.shuffle(order)
    for q, a in order[:4]:
        wrong = [x[1] for x in BODY_QA if x[1] != a]
        rng.shuffle(wrong)
        steps.append({"q": q, "ok": [a], "bad": wrong[:2], "reOk": "very_good"})
    steps.append({"s": "te_l_done"})
    topics["teacher11"] = steps
    return phrases, topics
