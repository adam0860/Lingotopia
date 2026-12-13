#!/usr/bin/env python3
"""Build assets/decks/pashto_core.json.

Pashto has no usable frequency data (wordfreq, OpenSubtitles and kaikki carry
none), so this deck is built differently from the others:

  * headwords, English meanings, parts of speech and the Latin respelling come
    from the LingDocs Pashto Dictionary (via the vbharadvaja/pashtokosha copy of
    its TSV), with English Wiktionary (Vuizur TSV) filling the few words
    LingDocs lacks;
  * the first 1,000 cards follow pushtodictionary.com's "top 1,000" sample
    (CC BY 4.0), a hand-ordered list of everyday words, in its own order;
  * after that, cards are ordered by how common the *English meaning* is
    (wordfreq), nudged by LingDocs' own reliability rating and by the
    machine-translated frequency list in frekwencja/most-common-words-
    multilingual.  This is a concept-frequency order, not a Pashto corpus count;
  * example sentences are the few Tatoeba pairs that exist (about 30 for the
    whole language), cut down to the ones that read cleanly.

Usage:  LINGO_SRC=tools/sources python3 tools/generate_deck_ps.py --out assets/decks/pashto_core.json
"""
import argparse
import collections
import csv
import io
import json
import math
import os
import re
import sys

SRC = os.environ.get("LINGO_SRC", os.path.join(os.path.dirname(__file__), "sources"))
sys.path.insert(0, os.path.dirname(__file__))
from generate_deck_new import VULGAR_RE, TAG_RE, BLOCK_RE  # noqa: E402

LD = os.path.join(SRC, "ps", "pashtokosha", "data", "dictionary.tsv")
TOP = os.path.join(SRC, "ps", "pushto-dictionary-notebooks", "pushto-dictionary-1000-words.csv")
FREQ = os.path.join(SRC, "ps", "most-common-words-multilingual", "data", "wordfrequency.info", "ps.txt")
WIKT = os.path.join(SRC, "ps", "ps_wikt.tsv")
TAT = os.path.join(SRC, "ps", "tat_test.txt")

PS_WORD = re.compile(r"^[؀-ۿݐ-ݿ‌ ]+$")
DIAC = re.compile("[ً-ٰٟۖ-ۭ]")


def norm(s):
    s = s.replace("ي", "ی").replace("ك", "ک").replace("ى", "ی").replace("ۍ", "ۍ")
    s = DIAC.sub("", s)
    return s.strip()


# LingDocs class strings -> (pos code, readable name)
def pos_of(c, head):
    c = (c or "").strip()
    first = c.split("/")[0].strip()
    if first.startswith("n. m"):
        return "n", "masculine noun"
    if first.startswith("n. f"):
        return "n", "feminine noun"
    if first.startswith("v."):
        return "v", "verb"
    if first.startswith("adj"):
        return "adj", "adjective"
    if first.startswith("adv") or first.startswith("loc. adv"):
        return "adv", "adverb"
    if first.startswith("num"):
        return "num", "numeral"
    if first.startswith("pron"):
        return "pron", "pronoun"
    if first.startswith("interj"):
        return "interj", "interjection"
    if first.startswith("conj"):
        return "conj", "conjunction"
    if first.startswith("adpos"):
        return "post", "preposition / postposition"
    if first.startswith("name") or first.startswith("suff") or first.startswith("pref"):
        return None, None
    if head.endswith("ل") and len(head) > 3:
        return "v", "verb"
    return "x", "word"


def clean_gloss(e):
    e = re.sub(r"\s+", " ", e).strip().strip(";,. ")
    # keep it short: at most ~110 chars, cut at a sense boundary
    parts = [p.strip() for p in re.split(r";", e) if p.strip()]
    out = ""
    for p in parts:
        cand = (out + "; " + p) if out else p
        if len(cand) > 110 and out:
            break
        out = cand
    if len(out) > 130:
        out = out[:127].rsplit(",", 1)[0].strip() or out[:127]
    return out


def first_terms(e):
    """Short English meanings of an entry: the first few comma/semicolon items."""
    items = [i.strip() for i in re.split(r"[;,]", e) if i.strip()]
    return items[:3]


def concept_zipf(gloss, pos):
    from wordfreq import zipf_frequency
    best = 0.0
    for item in first_terms(gloss):
        item = re.sub(r"\(.*?\)", "", item).strip()
        item = re.sub(r"^(to|a|an|the) ", "", item)
        ws = [w for w in re.findall(r"[a-z]+", item.lower()) if w not in ("of", "to", "in", "or")]
        if not ws:
            continue
        z = min(zipf_frequency(w, "en") for w in ws) - 0.35 * (len(ws) - 1)
        best = max(best, z)
        if best > 0 and item is not None:
            pass
    return best


def reading_of(f):
    if not f:
        return None
    first = f.split(",")[0].strip().replace("'", "").strip()
    return first or None


def load_ld():
    rows = list(csv.reader(io.open(LD, encoding="utf8"), delimiter="\t"))
    h = rows[0]
    ix = {k: i for i, k in enumerate(h)}
    out = []
    for r in rows[1:]:
        g = lambda k: r[ix[k]] if ix[k] < len(r) else ""
        out.append(dict(p=g("p").strip(), f=g("f"), e=g("e"), r=g("r"), c=g("c")))
    return out


def load_wikt():
    out = []
    for line in io.open(WIKT, encoding="utf8"):
        line = line.rstrip("\n")
        if "\t" not in line:
            continue
        head, rest = line.split("\t", 1)
        forms = head.split("|")
        p = forms[0]
        lat = forms[1] if len(forms) > 1 else ""
        for m in BLOCK_RE.finditer(rest):
            pos = m.group(1).strip()
            senses = [TAG_RE.sub("", s).strip() for s in re.findall(r"<li>(.*?)</li>", m.group(2), re.S)]
            senses = [s for s in senses if s]
            if pos in ("noun", "adj", "verb", "adv", "num", "pron", "intj", "postp", "prep", "conj") and senses:
                out.append(dict(p=p, f=lat, e="; ".join(senses[:3]), r="", c={
                    "noun": "n. m.", "adj": "adj.", "verb": "v. trans.", "adv": "adv.", "num": "num.",
                    "pron": "pron.", "intj": "interj.", "postp": "adpos.", "prep": "adpos.", "conj": "conj."}[pos]))
                break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--count", type=int, default=10000)
    args = ap.parse_args()

    ld = load_ld()
    wk = load_wikt()
    print("LingDocs %d rows, Wiktionary %d entries" % (len(ld), len(wk)), file=sys.stderr)

    top = list(csv.DictReader(io.open(TOP, encoding="utf8")))
    top_rank = {}
    for i, t in enumerate(top):
        top_rank.setdefault(norm(t["pashto"]), i)
    freq_words = [l.strip() for l in io.open(FREQ, encoding="utf8") if l.strip()]
    freq_rank = {}
    for i, w in enumerate(freq_words[1:]):
        freq_rank.setdefault(norm(w), i)

    cands = {}  # norm head -> dict
    seen_gloss = set()
    for row in ld + wk:
        head = row["p"]
        n = norm(head)
        if not n or not PS_WORD.match(n):
            continue
        pos, posname = pos_of(row["c"], n)
        if pos is None:
            continue
        gloss = clean_gloss(row["e"])
        if not gloss or VULGAR_RE.search(gloss) or len(gloss) < 2:
            continue
        if re.match(r"^(variant|alternative|dialect|colloquial form|nuqtaless|plural|obsolete)", gloss, re.I):
            continue
        rating = int(row["r"]) if row["r"].isdigit() else None
        if rating is not None and rating < 2:
            continue
        if n in cands:
            continue
        if not row["c"].strip() and gloss.lower() in seen_gloss:
            continue  # a spelling variant of a word already in
        seen_gloss.add(gloss.lower())
        cands[n] = dict(p=n, pos=pos, posname=posname, gloss=gloss, f=row["f"], r=rating)

    # a few headwords are single letters or particles: drop one-letter words except the pronoun ز
    for k in list(cands):
        if len(k.replace(" ", "")) < 2 and k not in ("ز",):
            del cands[k]

    def key(c):
        n = c["p"]
        if n in top_rank:
            return (0, top_rank[n])
        z = concept_zipf(c["gloss"], c["pos"])
        rt = c["r"] if c["r"] is not None else 2.5
        s = z + 0.35 * (rt - 3)
        if n in freq_rank:
            s += 1.2 + 1.5 * (1 - min(freq_rank[n], 4000) / 4000.0)
        s -= 0.25 * n.count(" ")
        if c["pos"] == "x":
            s -= 0.5
        return (1, -s, n)

    # the top-1,000 list can name words LingDocs spells differently: report them
    miss = [t["pashto"] for t in top if norm(t["pashto"]) not in cands]
    print("top-1000 words not found in the dictionaries: %d (%s)" % (len(miss), " ".join(miss[:20])), file=sys.stderr)
    # let the top-1000 supply a card for words the dictionaries lack
    for t in top:
        n = norm(t["pashto"])
        if n in cands or not PS_WORD.match(n):
            continue
        en = t["english"].replace(" / ", "; ").strip()
        p = t["pos"].lower()
        pos, nm = ("v", "verb") if p.startswith("verb") else ("adj", "adjective") if p.startswith("adj") else \
                  ("n", "noun") if p.startswith("noun") else ("adv", "adverb") if p.startswith("adv") else ("x", "word")
        if n.endswith("ل") and pos == "x":
            pos, nm = "v", "verb"
        cands[n] = dict(p=n, pos=pos, posname=nm, gloss=clean_gloss(en), f="", r=4)

    # for the hand-ordered top 1,000 the curated English meaning beats LingDocs' (which can be
    # garbled for the commonest verbs, e.g. "to make ____ ____")
    for t in top:
        n = norm(t["pashto"])
        c = cands.get(n)
        en = t["english"].replace(" / ", "; ").strip()
        if not c or not en:
            continue
        en = re.sub(r"^To ", "to ", en)
        en = re.sub(r"; To ", "; to ", en)
        en = en[0].lower() + en[1:] if en[:2].istitle() and not en.startswith("I ") else en
        c["gloss"] = clean_gloss(en)
        if n.endswith("ل") and c["pos"] in ("x", "n"):
            c["pos"], c["posname"] = "v", "verb"

    ordered = sorted(cands.values(), key=key)[: args.count]

    cards = []
    for i, c in enumerate(ordered):
        card = {"id": "ps_%05d" % (i + 1), "rank": i + 1, "lemma": c["p"], "pos": c["pos"],
                "posName": c["posname"], "gloss": c["gloss"]}
        rd = reading_of(c["f"])
        if rd:
            card["reading"] = rd
        card["sentences"] = []
        cards.append(card)

    # sentences: Tatoeba's handful, minus the garbled ones
    SKIP = ("Where is the toilet", "very book", "Tom and Mary say", "What are Tom", "What're Tom",
            "Sami was", "Ten years ago", "I'd be lying", "Burj", "I just started", "They told me", "Tom buried",
            "I don't think Tom", "It looks like", "Would you prefer", "In short", "Hello", "I don't think that Tom")
    pool = []
    seen = set()
    for line in io.open(TAT, encoding="utf8"):
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 4:
            continue
        en, ps = parts[2], parts[3].replace("ي", "ی").replace("ك", "ک")
        if any(s in en for s in SKIP) or ps in seen or "  " in ps:
            continue
        seen.add(ps)
        pool.append((ps, en))
    by_lemma = {norm(c["lemma"]): c for c in cards}
    for ps, en in pool:
        toks = [norm(t) for t in re.findall(r"[؀-ۿ‌]+", ps)]
        hits = [by_lemma[t] for t in toks if t in by_lemma]
        if not hits:
            continue
        for c in sorted(hits, key=lambda c: -c["rank"])[:2]:
            if len(c["sentences"]) < 2 and not any(s["text"] == ps for s in c["sentences"]):
                c["sentences"].append({"id": "%s_s%d" % (c["id"], len(c["sentences"]) + 1), "text": ps, "translation": en})
    nsent = sum(len(c["sentences"]) for c in cards)
    with_s = sum(1 for c in cards if c["sentences"])

    deck = {
        "schemaVersion": 2, "id": "ps_core", "name": "Pashto Core", "language": "ps",
        "languageName": "Pashto", "script": "arabic", "targetVoice": "ps-AF-LatifaNeural", "rtl": True,
        "cardCount": len(cards), "sentenceCount": nsent,
        "coverage": {"cardsWithSentences": with_s, "cardsWithoutSentences": len(cards) - with_s},
        "orderingNote": (
            "Dictionary forms (infinitives for verbs). Pashto has no published word-frequency corpus, so the order is "
            "approximate: the first 1,000 cards follow pushtodictionary.com's hand-ordered top-1,000 everyday words; the "
            "rest are ordered by how common their English meaning is, nudged by LingDocs' reliability rating. Cards carry "
            "the LingDocs Latin respelling (aa = long a, U = short unstressed vowel, capital R/N/T/D = retroflex, accent = "
            "stress). Example sentences are very scarce: only a handful of Tatoeba pairs exist for Pashto, so most cards have none. "
            "Nothing here has been reviewed by a native speaker."),
        "sources": {
            "glosses": "LingDocs Pashto Dictionary (via vbharadvaja/pashtokosha) - licence not stated in the copy used; English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0)",
            "ordering": "pushtodictionary.com top-1,000 sample (CC BY 4.0); wordfreq (Apache-2.0); frekwencja/most-common-words-multilingual (machine-translated list)",
            "sentences": "Tatoeba (CC BY 2.0 FR)"},
        "cards": cards,
    }
    with io.open(args.out, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote %s: %d cards, %d with sentences, %d sentences" % (args.out, len(cards), with_s, nsent), file=sys.stderr)


if __name__ == "__main__":
    main()
