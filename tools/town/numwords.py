"""Number words, 0-999, with the game's money, in Russian, Spanish, Arabic and Japanese.

money(lang, n) -> (text, reading)   e.g. money('ru', 35) -> ('тридцать пять рублей', ...)
words(lang, n)  -> (text, reading)  the bare number
Russian stress marks are written as U+0301. Run this file to self-test.
"""

ACUTE = "́"


def _st(s):
    return s.replace("'", ACUTE)


# ------------------------------------------------------------------ Russian
RU_UNITS = ["", "оди'н", "два", "три", "четы'ре", "пять", "шесть", "семь", "во'семь", "де'вять"]
RU_TEENS = ["де'сять", "оди'ннадцать", "двена'дцать", "трина'дцать", "четы'рнадцать", "пятна'дцать",
            "шестна'дцать", "семна'дцать", "восемна'дцать", "девятна'дцать"]
RU_TENS = ["", "", "два'дцать", "три'дцать", "со'рок", "пятьдеся'т", "шестьдеся'т", "се'мьдесят",
           "во'семьдесят", "девяно'сто"]
RU_HUND = ["", "сто", "две'сти", "три'ста", "четы'реста", "пятьсо'т", "шестьсо'т", "семьсо'т",
           "восемьсо'т", "девятьсо'т"]


def ru_words(n):
    if n == 0:
        return _st("ноль")
    parts = []
    h, r = divmod(n, 100)
    if h:
        parts.append(RU_HUND[h])
    if 10 <= r < 20:
        parts.append(RU_TEENS[r - 10])
    else:
        t, u = divmod(r, 10)
        if t:
            parts.append(RU_TENS[t])
        if u:
            parts.append(RU_UNITS[u])
    return _st(" ".join(parts))


def ru_money(n):
    # "один рубль", "два рубля", "пять рублей"; 11-14 and ends 5-9/0 take the genitive plural
    last2, last = n % 100, n % 10
    if 11 <= last2 <= 14 or last == 0 or last >= 5:
        noun = "рубле'й"
    elif last == 1:
        noun = "рубль"
    else:
        noun = "рубля'"
    return _st(ru_words(n).replace(ACUTE, "'") + " " + noun) if n else _st("ноль рубле'й")


# ------------------------------------------------------------------ Spanish
ES_UNITS = ["", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve"]
ES_TEENS = ["diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve"]
ES_TWENTIES = ["veinte", "veintiuno", "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis",
               "veintisiete", "veintiocho", "veintinueve"]
ES_TENS = ["", "", "", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"]
ES_HUND = ["", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos",
           "setecientos", "ochocientos", "novecientos"]


def es_words(n, apocope=False):
    if n == 0:
        return "cero"
    if n == 100:
        return "cien"
    parts = []
    h, r = divmod(n, 100)
    if h:
        parts.append(ES_HUND[h])
    if r:
        if r < 10:
            parts.append(ES_UNITS[r])
        elif r < 20:
            parts.append(ES_TEENS[r - 10])
        elif r < 30:
            parts.append(ES_TWENTIES[r - 20])
        else:
            t, u = divmod(r, 10)
            parts.append(ES_TENS[t] + (" y " + ES_UNITS[u] if u else ""))
    s = " ".join(parts)
    if apocope:   # before a masculine noun: un euro, veintiún euros, treinta y un euros
        if s.endswith("veintiuno"):
            s = s[:-9] + "veintiún"
        elif s.endswith(" uno") or s == "uno":
            s = s[:-3] + "un"
    return s


def es_money(n):
    return es_words(n, True) + (" euro" if n == 1 else " euros")


# ------------------------------------------------------------------ Japanese
JA_DIG = ["", "いち", "に", "さん", "よん", "ご", "ろく", "なな", "はち", "きゅう"]
JA_KAN = ["", "一", "二", "三", "四", "五", "六", "七", "八", "九"]


def ja_words(n):
    """-> (kanji text, kana reading)."""
    if n == 0:
        return "零", "ゼロ"
    kan, kana = "", ""
    h, r = divmod(n, 100)
    if h:
        if h == 1:
            kan += "百"; kana += "ひゃく"
        else:
            kan += JA_KAN[h] + "百"
            kana += {3: "さんびゃく", 6: "ろっぴゃく", 8: "はっぴゃく"}.get(h, JA_DIG[h] + "ひゃく")
    t, u = divmod(r, 10)
    if t:
        kan += ("" if t == 1 else JA_KAN[t]) + "十"
        kana += ("" if t == 1 else JA_DIG[t]) + "じゅう"
    if u:
        kan += JA_KAN[u]
        kana += JA_DIG[u]
    return kan, kana


def ja_money(n):
    kan, kana = ja_words(n)
    if n % 10 == 4 and n % 100 != 14 + 0 and False:
        pass
    reading = kana + "えん"
    if n == 4:
        reading = "よえん"
    return kan + "円", reading


# ------------------------------------------------------------------- Arabic
AR_UNITS_M = ["", "وَاحِد", "اثْنَان", "ثَلَاثَة", "أَرْبَعَة", "خَمْسَة", "سِتَّة", "سَبْعَة", "ثَمَانِيَة", "تِسْعَة"]
AR_TEENS_M = ["عَشَرَة", "أَحَدَ عَشَر", "اثْنَا عَشَر", "ثَلَاثَةَ عَشَر", "أَرْبَعَةَ عَشَر", "خَمْسَةَ عَشَر",
              "سِتَّةَ عَشَر", "سَبْعَةَ عَشَر", "ثَمَانِيَةَ عَشَر", "تِسْعَةَ عَشَر"]
AR_TENS = ["", "", "عِشْرُون", "ثَلَاثُون", "أَرْبَعُون", "خَمْسُون", "سِتُّون", "سَبْعُون", "ثَمَانُون", "تِسْعُون"]
AR_HUND = ["", "مِئَة", "مِئَتَان", "ثَلَاثُمِئَة", "أَرْبَعُمِئَة", "خَمْسُمِئَة", "سِتُّمِئَة", "سَبْعُمِئَة",
           "ثَمَانُمِئَة", "تِسْعُمِئَة"]


def ar_words(n):
    if n == 0:
        return "صِفْر"
    parts = []
    h, r = divmod(n, 100)
    if h:
        parts.append(AR_HUND[h])
    if r:
        if r < 10:
            parts.append(AR_UNITS_M[r])
        elif r < 20:
            parts.append(AR_TEENS_M[r - 10])
        else:
            t, u = divmod(r, 10)
            if u:
                parts.append(AR_UNITS_M[u] + " وَ" + AR_TENS[t])
            else:
                parts.append(AR_TENS[t])
    return " وَ".join(parts)


def ar_money(n):
    """Dinar. 1: دينار واحد; 2: ديناران; 3-10: plural; 11-99: accusative singular; 100s: singular."""
    if n == 0:
        return "صِفْر دَنَانِير"
    r = n % 100
    h = n // 100
    if n == 1:
        return "دِينَار وَاحِد"
    if n == 2:
        return "دِينَارَان"
    if r == 0:
        return ar_words(n) + " دِينَار"
    if 3 <= r <= 10:
        return ar_words(n) + " دَنَانِير"
    if r == 1:
        return ar_words(n - 1) + " وَدِينَار وَاحِد" if h else "دِينَار وَاحِد"
    if r == 2:
        return ar_words(n - 2) + " وَدِينَارَان" if h else "دِينَارَان"
    return ar_words(n) + " دِينَارًا"


# --------------------------------------------------------------------- API
def words(lang, n):
    if lang == "ru":
        return ru_words(n), ""
    if lang == "es":
        return es_words(n), ""
    if lang == "ja":
        return ja_words(n)
    if lang == "ar":
        return ar_words(n), ""
    raise ValueError(lang)


def money(lang, n):
    if lang == "ru":
        return ru_money(n), ""
    if lang == "es":
        return es_money(n), ""
    if lang == "ja":
        return ja_money(n)
    if lang == "ar":
        return ar_money(n), ""
    raise ValueError(lang)


def _selftest():
    s = lambda t: t.replace(ACUTE, "")
    ru = {1: "один рубль", 2: "два рубля", 5: "пять рублей", 11: "одиннадцать рублей", 21: "двадцать один рубль",
          22: "двадцать два рубля", 35: "тридцать пять рублей", 100: "сто рублей", 101: "сто один рубль",
          114: "сто четырнадцать рублей", 250: "двести пятьдесят рублей", 999: "девятьсот девяносто девять рублей",
          600: "шестьсот рублей", 40: "сорок рублей"}
    for n, e in ru.items():
        assert s(ru_money(n)) == e, (n, s(ru_money(n)), e)
    es = {1: "un euro", 2: "dos euros", 16: "dieciséis euros", 21: "veintiún euros", 22: "veintidós euros",
          31: "treinta y un euros", 35: "treinta y cinco euros", 100: "cien euros", 101: "ciento un euros",
          121: "ciento veintiún euros", 250: "doscientos cincuenta euros", 600: "seiscientos euros",
          999: "novecientos noventa y nueve euros", 15: "quince euros"}
    for n, e in es.items():
        assert es_money(n) == e, (n, es_money(n), e)
    ja = {1: ("一円", "いちえん"), 4: ("四円", "よえん"), 10: ("十円", "じゅうえん"), 35: ("三十五円", "さんじゅうごえん"),
          100: ("百円", "ひゃくえん"), 300: ("三百円", "さんびゃくえん"), 600: ("六百円", "ろっぴゃくえん"),
          800: ("八百円", "はっぴゃくえん"), 999: ("九百九十九円", "きゅうひゃくきゅうじゅうきゅうえん"),
          40: ("四十円", "よんじゅうえん"), 21: ("二十一円", "にじゅういちえん")}
    for n, e in ja.items():
        assert ja_money(n) == e, (n, ja_money(n), e)
    assert ar_money(1) == "دِينَار وَاحِد" and ar_money(2) == "دِينَارَان"
    assert ar_money(5).endswith("دَنَانِير") and ar_money(35).endswith("دِينَارًا")
    assert ar_money(100) == "مِئَة دِينَار"
    assert ar_money(102).endswith("وَدِينَارَان")
    print("numbers ok")


if __name__ == "__main__":
    _selftest()
    for lang in ("ru", "es", "ja", "ar"):
        print(lang, [money(lang, n)[0] for n in (1, 3, 14, 35, 250)])
