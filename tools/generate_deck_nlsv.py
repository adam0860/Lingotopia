#!/usr/bin/env python3
"""Swedish and Dutch core decks (10,000 words each).

Wiktionary has no machine-readable Swedish or Dutch dictionary in the export this project
uses for its other decks, so the glosses here come from other open sources:

  FreeDict swe-eng, eng-swe, nld-eng, eng-nld   GPL-2.0+ / GPL-3.0 (apt packages dict-freedict-*)
  Open Dutch WordNet (via Open Multilingual WordNet)   CC BY-SA 4.0
  Swedish WordNet / SALDO (via Open Multilingual WordNet)   CC BY 3.0
  Princeton WordNet 3.0 (the English side of the two WordNets)   Princeton licence
  UniMorph swe / nld (inflection tables, used for part of speech)   CC BY-SA 3.0
  wordfreq, OpenSubtitles 2018 (hermitdave/FrequencyWords)   frequency
  Tatoeba   example sentences   CC BY 2.0 FR
  tools/overrides/{sv,nl}.json   glosses, parts of speech and drops written for this project

Where none of the sources has a usable gloss the override file supplies one, written by hand
for this project and not reviewed by a native speaker.

Usage:  LINGO_SRC=tools/sources python3 tools/generate_deck_nlsv.py --lang sv --out assets/decks/swedish_core.json
        add --report-missing FILE to write the words that still need a gloss
"""
import argparse
import collections
import gzip
import io
import json
import math
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate_deck_new as g  # noqa: E402

SRC = g.SRC
log = g.log

LANGS = {
    "sv": dict(one="iåö", name="Swedish", id="sv_core", voice="sv-SE-SofieNeural", wf="sv", simple="sv",
               word=re.compile(r"^[a-zåäöéü]+(-[a-zåäöéü]+)?$"), sub="sv/subtitles_sv_full.txt",
               fd=["freedict-swe-eng"], fd_rev=["freedict-eng-swe"], omw="swe", um="um/swe",
               tatoeba=[("eng", "swe", "sv/eng-swe-test.txt"), ("eng", "swe", "sv/eng-swe-dev.txt")]),
    "nl": dict(one="u", name="Dutch", id="nl_core", voice="nl-NL-ColetteNeural", wf="nl", simple="nl",
               word=re.compile(r"^[a-zéèëïöüáóíúêôç]+(-[a-zéèëïöüáóíúêôç]+)?$"), sub="nl/subtitles_nl_full.txt",
               fd=["freedict-nld-eng"], fd_rev=["freedict-eng-nld"], omw="nld", um="um/nld",
               tatoeba=[("eng", "nld", "nl/eng-nld-test.txt"), ("eng", "nld", "nl/eng-nld-dev.txt")]),
}

POS_KEYS = {"n": "noun", "v": "verb", "a": "adj", "r": "adv"}


# --------------------------------------------------------------------- sources
def b64(s):
    ch = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    n = 0
    for c in s:
        n = n * 64 + ch.index(c)
    return n


def read_dictd(name):
    base = os.path.join(SRC, "freedict", name)
    data = gzip.open(base + ".dict.dz").read()
    for line in io.open(base + ".index", encoding="utf-8"):
        w, o, ln = line.rstrip("\n").split("\t")
        yield w, data[b64(o):b64(o) + b64(ln)].decode("utf-8", "replace")


_EN_OK = {}


def en_ok(tok):
    """FreeDict's Dutch file has run-together glosses ('havegot', 'thatoverthere'); keep only
    words the English frequency data knows."""
    if tok not in _EN_OK:
        from wordfreq import word_frequency
        _EN_OK[tok] = tok in WN_LEMMAS or word_frequency(tok, "en") >= 3e-7
    return _EN_OK[tok]


WN_LEMMAS = set()


def clean_gloss_item(s):
    s = re.sub(r"\s+", " ", s.replace("‐", "-")).strip(" .;,")
    s = re.sub(r"\(.*?\)", "", s).strip()
    if not s or len(s) > 40:
        return None
    toks = re.findall(r"[A-Za-z'\-]+", s)
    if not toks or not all(en_ok(t.lower()) for t in toks):
        return None
    return s


def load_freedict(cfg):
    """-> {headword: [gloss item, ...]}  from X->English, plus English->X turned around."""
    fwd = collections.defaultdict(list)
    for name in cfg["fd"]:
        for w, t in read_dictd(name):
            w = w.lower()
            if " " in w or w.endswith("-") or not cfg["word"].match(w):
                continue
            lines = t.split("\n")[1:]
            for line in lines:
                line = re.sub(r"^\d+\.\s*", "", line.strip())
                if not line:
                    continue
                items = [clean_gloss_item(x) for x in re.split(r"[;,]", line)]
                items = [x for x in items if x]
                if items:
                    fwd[w].append(items)
    rev = collections.defaultdict(list)
    for name in cfg["fd_rev"]:
        for en, t in read_dictd(name):
            en = clean_gloss_item(en.lower())
            if not en:
                continue
            for line in t.split("\n")[1:]:
                line = re.sub(r"^\d+\.\s*", "", line.strip())
                for x in re.split(r"[;,]", line):
                    x = x.strip().lower()
                    if x and " " not in x and cfg["word"].match(x):
                        rev[x].append(en)
    return fwd, rev


def load_wordnet():
    wn = {}
    for fname, p in (("noun", "n"), ("verb", "v"), ("adj", "a"), ("adv", "r")):
        for line in io.open(os.path.join(SRC, "omw", "wordnet", "data." + fname), encoding="utf-8"):
            if line.startswith("  "):
                continue
            t = line.split(" ")
            wc = int(t[3], 16)
            words = [re.sub(r"\(.*\)$", "", t[4 + 2 * i]).replace("_", " ") for i in range(wc)]
            wn[t[0] + "-" + p] = words
            for w in words:
                WN_LEMMAS.add(w.lower())
    return wn


def load_omw(cfg, wn):
    """-> {lemma: [(pos letter, [English lemmas]), ...]}"""
    out = collections.defaultdict(list)
    path = os.path.join(SRC, "omw", cfg["omw"], "wn-data-%s.tab" % cfg["omw"])
    for line in io.open(path, encoding="utf-8"):
        if line.startswith("#"):
            continue
        a = line.rstrip("\n").split("\t")
        if len(a) != 3 or not a[1].endswith("lemma"):
            continue
        w = a[2].strip().lower()
        if " " in w or not cfg["word"].match(w):
            continue
        sid = a[0]
        eng = [x for x in wn.get(sid, []) if x and x[0].islower()]
        if eng:
            out[w].append((sid[-1], eng))
    return out


def load_unimorph(cfg):
    """-> (pos votes per lemma, form -> lemma)"""
    votes = collections.defaultdict(collections.Counter)
    form2lem = collections.defaultdict(set)
    path = os.path.join(SRC, cfg["um"], cfg["omw"])
    if not os.path.exists(path):
        return votes, form2lem
    for line in io.open(path, encoding="utf-8"):
        a = line.rstrip("\n").split("\t")
        if len(a) < 3:
            continue
        lem, form, tag = a[0].lower(), a[1].lower(), a[2]
        pos = tag.split(";")[0]
        votes[lem][{"N": "noun", "V": "verb", "ADJ": "adj"}.get(pos, pos)] += 1
        form2lem[form].add(lem)
    return votes, form2lem


# ------------------------------------------------------------------- frequency
def frequency(cfg):
    import simplemma
    from wordfreq import top_n_list, word_frequency
    lg = cfg["simple"]
    m_wf, m_sub = collections.Counter(), collections.Counter()
    forms_wf = {}
    for w in top_n_list(cfg["wf"], 80000):
        if not cfg["word"].match(w):
            continue
        l = simplemma.lemmatize(w, lang=lg).lower()
        m_wf[l] += word_frequency(w, cfg["wf"])
        forms_wf[w] = l
    sub_forms = {}
    p = os.path.join(SRC, cfg["sub"])
    for line in io.open(p, encoding="utf-8"):
        a = line.split()
        if len(a) != 2:
            continue
        w, c = a[0].lower(), int(a[1])
        if c < 15 or not cfg["word"].match(w):
            continue
        l = simplemma.lemmatize(w, lang=lg).lower()
        m_sub[l] += c
        sub_forms[w] = c
    return m_wf, m_sub, sub_forms


def swedish_gender(lemma, forms):
    """Definite-form evidence in the subtitle counts: bil -> bilen (en), hus -> huset (ett),
    kaffe -> kaffet (ett), bi -> bin (en).  Words in -a are skipped (flickan, ögat, ...)."""
    if lemma.endswith("a") or len(lemma) < 3:
        return None
    vowel = lemma[-1] in "eiouyåäö"
    en = forms.get(lemma + ("n" if vowel else "en"), 0)
    ett = forms.get(lemma + ("t" if vowel else "et"), 0)
    if en >= 8 * max(ett, 1) and en >= 6:
        return "en"
    if ett >= 8 * max(en, 1) and ett >= 6:
        return "ett"
    return None


DUTCH_DE = ("heid", "ing", "tie", "sie", "teit", "ster", "ette", "ij", "iek", "ade", "age", "aar", "nis")
DUTCH_HET = ("je", "ment", "isme", "ium", "ement")


def dutch_gender(lemma):
    """de/het from reliable endings only (-heid, -ing, -tie are always de; diminutives in -je are het)."""
    if lemma == "ding" or len(lemma) < 5:
        return None
    if lemma.endswith(DUTCH_HET):
        return "het"
    if lemma.endswith(DUTCH_DE) and not lemma.endswith(("aar", "nis", "ij")):
        return "de"
    return None


# ------------------------------------------------------------------------ build
CLOSED = {
    # words that the dictionaries get wrong or leave without a part of speech
}


ADJ_END = {"sv": ("ig", "lig", "isk", "sam", "bar", "full", "lös", "aktig", "ell", "iv", "ant", "ent"),
           "nl": ("ig", "lijk", "isch", "baar", "eel", "ief", "ant", "ent", "loos", "zaam", "achtig", "ieel", "aal", "eus")}
CAPITAL_OK = set("""I January February March April May June July August September October November December
Monday Tuesday Wednesday Thursday Friday Saturday Sunday Dutch German English French Spanish Italian Russian Swedish
Danish Norwegian Finnish Belgian American European Christian Catholic Jewish Muslim Chinese Japanese Turkish Greek
Latin Easter Christmas God Europe Asia Africa America Internet TV""".split())
NOUN_END = ("het", "ing", "tie", "sie", "teit", "ning", "else", "skap", "dom", "ande", "ering")


def guess_pos(lemma, lang, items):
    if items and all(i.startswith("to ") for i in items[:1]):
        return "verb"
    if lemma.endswith(NOUN_END) or lemma.endswith(("heid", "schap", "ment", "isme", "ium")):
        return "noun"
    if lemma.endswith(ADJ_END[lang]):
        return "adj"
    if lang == "nl" and lemma.endswith("en") and len(lemma) > 4 and not lemma.endswith(("ijen", "iën")):
        return "verb"
    return "noun"


def pick_pos(lemma, omw_entries, um_votes, fd_known):
    votes = collections.Counter()
    for p, eng in omw_entries:
        votes[POS_KEYS[p] if p in POS_KEYS else "adj"] += 1
    for p, c in um_votes.get(lemma, {}).items():
        if p in ("noun", "verb", "adj"):
            votes[p] += min(c, 3) * 2
    if not votes:
        return None
    return votes.most_common(1)[0][0]


def gloss_from_sources(lemma, pos, fwd, rev, omw):
    """English words, best first: those two sources agree on, then FreeDict, then the rest."""
    fd_items = []
    for items in fwd.get(lemma, []):
        for it in items:
            if it.lower() not in [x.lower() for x in fd_items]:
                fd_items.append(it)
    fd_first = [it for items in fwd.get(lemma, []) for it in items[:2]]
    wn_items = []
    for p, eng in omw.get(lemma, []):
        if pos and POS_KEYS.get(p, "adj") != pos:
            continue
        for e in eng[:3]:
            if e not in wn_items:
                wn_items.append(e)
    rev_items = list(dict.fromkeys(rev.get(lemma, [])))
    wnl = {x.lower() for x in wn_items}
    both = [x for x in fd_items + rev_items if x.lower() in wnl]
    out = []
    for lst in (both, fd_first, rev_items, fd_items, wn_items):
        for x in lst:
            if x.lower() not in [y.lower() for y in out]:
                out.append(x)
    common = [x for x in out if en_common(x)]
    return common or out[:1]


_FREQ = {}


def en_common(item):
    """Drop archaic and technical synonyms (tiffin, bairn, mayhap) that WordNet lists."""
    from wordfreq import word_frequency
    words = [w for w in re.findall(r"[a-z'\-]+", item.lower()) if len(w) >= 3]
    if not words:
        return True
    for w in words:
        if w not in _FREQ:
            _FREQ[w] = word_frequency(w, "en")
    return min(_FREQ[w] for w in words) >= 6e-7


def verb_marker(pos, items):
    if pos == "verb":
        return [x if x.startswith("to ") else "to " + x for x in items]
    return items


POS_CODES = {"n": "noun", "v": "verb", "adj": "adj", "adv": "adv", "pron": "pron", "prep": "prep", "conj": "conj",
             "det": "det", "num": "num", "part": "particle", "intj": "intj", "aux": "verb", "art": "article"}


def load_words_tsv(lang, gloss_ov, pos_ov, gender_ov, drop):
    """tools/overrides/<lang>_words*.tsv: one word per line, lemma|pos|gloss  (pos n:en / n:ett / n:de / n:het
    for nouns with a gender; a gloss of - drops the word).  Written for this project."""
    d = g.OVERRIDES
    for fn in sorted(os.listdir(d)):
        if fn.startswith(lang + "_drop") and fn.endswith(".txt"):
            for line in io.open(os.path.join(d, fn), encoding="utf-8"):
                if not line.startswith("#"):
                    drop.update(line.split())
        if not (fn.startswith(lang + "_words") and fn.endswith(".tsv")):
            continue
        for ln, line in enumerate(io.open(os.path.join(d, fn), encoding="utf-8"), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            a = line.split("|", 2)
            if len(a) != 3:
                raise SystemExit("%s:%d: expected lemma|pos|gloss" % (fn, ln))
            lem, pos, gl = a[0].strip(), a[1].strip(), a[2].strip()
            gd = None
            if ":" in pos:
                pos, gd = pos.split(":", 1)
            if gl == "-" or pos == "-":
                drop.add(lem)
                continue
            if pos not in POS_CODES:
                raise SystemExit("%s:%d: unknown pos %r" % (fn, ln, pos))
            gloss_ov[lem] = gl
            pos_ov[lem] = POS_CODES[pos]
            if gd:
                if gd not in ("en", "ett", "de", "het"):
                    raise SystemExit("%s:%d: bad gender %r" % (fn, ln, gd))
                gender_ov[lem] = gd


def build(args):
    cfg = LANGS[args.lang]
    lang = args.lang
    ov = g.load_overrides(lang)
    drop = set(ov.get("drop", []))
    gloss_ov = ov.get("gloss", {})
    pos_ov = ov.get("pos", {})
    gender_ov = dict(ov.get("gender", {}))
    load_words_tsv(lang, gloss_ov, pos_ov, gender_ov, drop)

    log("sources")
    wn = load_wordnet()
    fwd, rev = load_freedict(cfg)
    omw = load_omw(cfg, wn)
    um_votes, um_forms = load_unimorph(cfg)
    log("  freedict %d heads, reverse %d, omw %d, unimorph %d lemmas" % (len(fwd), len(rev), len(omw), len(um_votes)))
    log("frequency")
    m_wf, m_sub, sub_forms = frequency(cfg)
    rs = {w: i + 1 for i, (w, _) in enumerate(m_sub.most_common())}
    rw = {w: i + 1 for i, (w, _) in enumerate(m_wf.most_common())}
    big = max(len(rs), len(rw)) * 2
    known = set(fwd) | set(omw) | set(um_votes) | set(gloss_ov)
    revknown = {w for w in rev}

    cands = []
    for l in set(m_sub) | set(m_wf):
        if l in drop or len(l) < 1:
            continue
        if not cfg["word"].match(l) or (len(l) == 1 and l not in cfg["one"]):
            continue
        if l not in rs and rw.get(l, big) > 30000:
            continue
        score = math.log(rs.get(l, big)) + math.log(rw.get(l, big))
        cands.append((score, l))
    cands.sort()
    log("  %d candidate lemmas" % len(cands))

    cards, missing = [], []
    for ci, (score, l) in enumerate(cands):
        pos = pos_ov.get(l)
        if not pos:
            pos = pick_pos(l, omw.get(l, []), um_votes, l in fwd)
        if l in gloss_ov:
            gl = gloss_ov[l]
        else:
            if l not in known and l not in revknown:
                if ci < args.report_depth:
                    missing.append(l)
                continue
            items = gloss_from_sources(l, pos, fwd, rev, omw)
            if not items:
                if ci < args.report_depth:
                    missing.append(l)
                continue
            if not pos:
                pos = guess_pos(l, lang, items)
            if items[0][:1].isupper() and items[0].split()[0].rstrip(",") not in CAPITAL_OK:
                continue  # a name (Thor, Havana, Britain) rather than a word to learn
            items = verb_marker(pos, items)
            gl = "; ".join(g.trim_senses(items, max_n=4, max_chars=80))
        if not gl or gl == "-" or g.VULGAR_RE.search(gl):
            continue
        if not pos:
            missing.append(l)
            continue
        cards.append({"lemma": l, "pos_key": pos, "gloss": gl})
        if len(cards) >= args.count:
            break

    if args.report_missing:
        with io.open(args.report_missing, "w", encoding="utf-8") as f:
            for l in missing:
                f.write("%s\t%d\n" % (l, rs.get(l, 0)))
        log("  %d words need a gloss -> %s" % (len(missing), args.report_missing))

    for c in cards:
        p, pname = g.POS_OF.get(c["pos_key"], ("x", c["pos_key"]))
        c["pos"], c["posName"] = p, pname
        if c["pos_key"] == "noun":
            gd = gender_ov.get(c["lemma"])
            if gd is None and lang == "sv":
                gd = swedish_gender(c["lemma"], sub_forms)
            if gd is None and lang == "nl":
                gd = dutch_gender(c["lemma"])
            if gd:
                c["posName"] = "noun (%s)" % gd
        del c["pos_key"]

    # sentences
    log("sentences")
    pool = g.load_pool(cfg, lang)
    rank_of = {c["lemma"]: i + 1 for i, c in enumerate(cards)}
    import simplemma
    lg = cfg["simple"]
    lem_cache = {}

    def lem(t):
        t = t.lower()
        if t not in lem_cache:
            cand = {t, simplemma.lemmatize(t, lang=lg).lower()}
            cand |= um_forms.get(t, set())
            lem_cache[t] = [x for x in cand if x in rank_of]
        return lem_cache[t]

    cand_by_head = collections.defaultdict(list)
    for si, (tl, en) in enumerate(pool):
        toks = g.tokens(tl)
        heads, ranks = set(), []
        for t in toks:
            hs = lem(t)
            if not hs:
                ranks.append(args.count * 1.5)
                continue
            best = min(hs, key=lambda h: rank_of[h])
            ranks.append(rank_of[best])
            heads.add(best)
        if not heads:
            continue
        ranks.sort()
        quality = sum(math.log(r + 5) for r in ranks) / len(ranks) + 0.04 * abs(len(toks) - 7)
        for h in heads:
            cand_by_head[h].append((quality, si))
    used = collections.Counter()
    for c in sorted(cards, key=lambda c: -rank_of[c["lemma"]]):
        picks = []
        for q, si in sorted(cand_by_head.get(c["lemma"], [])):
            if used[si] >= 3:
                continue
            picks.append(si)
            if len(picks) == 2:
                break
        for si in picks:
            used[si] += 1
        c["_pick"] = picks
    nsent = 0
    for i, c in enumerate(cards):
        c["id"] = "%s_%05d" % (cfg["id"].split("_")[0], i + 1)
        c["rank"] = i + 1
        sents = []
        for k, si in enumerate(c.pop("_pick", []), 1):
            tl, en = pool[si]
            sents.append({"id": "%s_s%d" % (c["id"], k), "text": tl, "translation": en})
        c["sentences"] = sents
        nsent += len(sents)
    with_s = sum(1 for c in cards if c["sentences"])
    keys = ["id", "rank", "lemma", "pos", "posName", "gloss", "sentences"]
    cards = [{k: c[k] for k in keys} for c in cards]
    deck = {
        "schemaVersion": 2, "id": cfg["id"], "name": cfg["name"] + " Core", "language": lang,
        "languageName": cfg["name"], "script": "latin", "targetVoice": cfg["voice"],
        "cardCount": len(cards), "sentenceCount": nsent,
        "coverage": {"cardsWithSentences": with_s, "cardsWithoutSentences": len(cards) - with_s},
        "orderingNote": ORDERING[lang], "sources": SOURCES[lang], "cards": cards,
    }
    with io.open(args.out, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, separators=(",", ":"))
    log("wrote %s: %d cards, %d with sentences (%.0f%%), %d sentences" % (
        args.out, len(cards), with_s, 100.0 * with_s / max(len(cards), 1), nsent))


COMMON = ("Dictionary forms (infinitives for verbs), ordered by a blend of subtitle and web frequency after "
          "reducing every inflected form to its headword; names, vulgar words and inflected forms removed. ")
ORDERING = {
    "sv": COMMON + "Nouns show en or ett where the subtitle word counts make it clear (from the -en / -et definite forms), so a missing marker means the data did not settle it. "
          "Glosses come from FreeDict, the Swedish WordNet and glosses written for this project; they have not been reviewed by a native speaker, and the glosses of rarer words are the least precise.",
    "nl": COMMON + "Glosses come from FreeDict, Open Dutch WordNet and glosses written for this project; they have not been reviewed by a native speaker, and the glosses of rarer words are the least precise. "
          "Nouns carry de or het only where this project's own word lists give it.",
}
SOURCES = {
    "sv": {"frequency": "OpenSubtitles 2018 sv via hermitdave/FrequencyWords (CC BY-SA 4.0); wordfreq (Apache-2.0)",
           "glosses": "FreeDict swe-eng / eng-swe (GPL); Swedish WordNet / SALDO via Open Multilingual WordNet (CC BY 3.0) with Princeton WordNet 3.0; UniMorph swe (CC BY-SA 3.0); glosses written for this project",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
    "nl": {"frequency": "OpenSubtitles 2018 nl via hermitdave/FrequencyWords (CC BY-SA 4.0); wordfreq (Apache-2.0)",
           "glosses": "FreeDict nld-eng / eng-nld (GPL); Open Dutch WordNet via Open Multilingual WordNet (CC BY-SA 4.0) with Princeton WordNet 3.0; UniMorph nld (CC BY-SA 3.0); glosses written for this project",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=sorted(LANGS))
    ap.add_argument("--count", type=int, default=10000)
    ap.add_argument("--out", required=True)
    ap.add_argument("--report-missing")
    ap.add_argument("--report-depth", type=int, default=12500)
    build(ap.parse_args())


if __name__ == "__main__":
    main()
