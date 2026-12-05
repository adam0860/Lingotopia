"""Turns content_verbs.py into phrases: every activity in three tenses, plus its place variants."""
import re

import content_verbs as V
import content_words as W

LANGS = ["ru", "es", "ar", "ja"]
PREFIX = {"now": "act", "past": "past", "will": "will"}
GENDER = re.compile(r"\{([^{}/]*)/([^{}/]*)\}")


def _rows(block, n):
    out = {}
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == n, line
        out[f[0]] = f[1:]
    return out


def _strip(s):
    return s.rstrip("。.").rstrip()


def _entry(en, ru, es, ar, ja, jr):
    return {"en": en, "t": {"ru": ru, "es": es, "ar": ar, "ja": ja}, "r": {"ja": jr} if jr and jr != ja else {}}


def build():
    """-> (phrases, acts) where acts maps each askable activity to its place keys."""
    tenses = {"now": _rows(V.ACTS_NOW, 7), "past": _rows(V.ACTS_PAST, 7), "will": _rows(V.ACTS_WILL, 7)}
    ids = list(tenses["now"])
    for t in ("past", "will"):
        assert list(tenses[t]) == ids, "tense tables differ: %s" % t
    phrases, acts = {}, {}

    def ja_tense(tense, text, reading):
        if tense == "will":
            return "これから" + text, "これから" + reading
        return text, reading

    for tense in ("now", "past", "will"):
        for aid, (en, ru, es, ar, ja, jr) in tenses[tense].items():
            if aid.startswith("_"):
                continue
            j, r = ja_tense(tense, ja, jr)
            phrases["%s_%s" % (PREFIX[tense], aid)] = _entry(en, ru, es, ar, j, r)
            acts.setdefault(aid, [])

    def place(act, key, src, en_pp, ru_pp, es_pp, ar_pp, ja_pre, jr_pre):
        for tense in ("now", "past", "will"):
            en, ru, es, ar, ja, jr = tenses[tense][src]
            j, r = ja_tense(tense, ja_pre + ja, jr_pre + jr)
            if tense == "will":
                j, r = "これから" + ja_pre + ja, "これから" + jr_pre + jr
            e = _strip(en) + " " + en_pp + "."
            t = {
                "ru": _strip(ru) + " " + ru_pp + ".",
                "es": _strip(es) + " " + es_pp + ".",
                "ar": _strip(ar) + " " + ar_pp + ".",
            }
            phrases["%s_%s@%s" % (PREFIX[tense], act, key)] = _entry(e, t["ru"], t["es"], t["ar"], j, r)
        acts.setdefault(act, []).append(key)

    for ident, f in _rows(V.PLACES, 8).items():
        act, key = ident.split("@")
        src, en_pp, ru_pp, es_pp, ar_pp, ja_pre, jr_pre = f
        assert src in tenses["now"], ident
        place(act, key, src, en_pp, ru_pp, es_pp, ar_pp, ja_pre, jr_pre)

    # watering a colour of flowers
    for col, (ru, es, ar, ja, jr) in W.FLOWER_NP.items():
        en_pp = "the %s flowers" % col
        place("water", col, "_water", en_pp, ru, es, ar, ja + "に", jr + "に")

    for pid, line in _rows(V.QUESTIONS, 7).items():
        en, ru, es, ar, ja, jr = line
        phrases[pid] = _entry(en, ru, es, ar, ja, jr)
    return phrases, acts


def expand_gender(text, female):
    return GENDER.sub(lambda m: m.group(2) if female else m.group(1), text)
