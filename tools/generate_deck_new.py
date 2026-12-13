#!/usr/bin/env python3
"""
Lingotopia deck generator for German, Persian (Farsi) and Hindi.

One generator for three languages that share a shape: Wiktionary (through the
Vuizur/Wiktionary-Dictionaries export) lists every inflected form of a headword
on the headword's own line, so the dictionary itself is the lemmatiser. A
surface form found in a frequency list is traced to the headword whose line
lists it, and the headword gets the form's frequency.

How a deck is built
  1. FORM MAP. Every line of the Wiktionary TSV is `head|form|form|...<TAB>html`.
     The forms are normalised (case for German; zero-width joiners, Arabic/Persian
     letter variants and vowel marks for Persian; nukta and joiners for Hindi) and
     indexed: normalised form -> headwords that list it. Latin-script forms on
     Persian and Hindi lines are the transliteration and become the card's `reading`.
  2. FREQUENCY. wordfreq (all three) and OpenSubtitles 2018 (German, Persian; via
     hermitdave/FrequencyWords). A form that several headwords list splits its count
     between them, exact spellings counting double. Per-headword counts are summed;
     each list ranks the headwords; the two log-ranks are averaged (German and
     Persian), or wordfreq alone is used (Hindi).
  3. FILTER. A headword must have a real (not "inflected form of") sense in a content
     part of speech; names, characters, symbols, affixes, abbreviations, vulgar and
     archaic-only entries are dropped; so are German nouns whose gender cannot be found.
  4. GLOSS. The first senses of the chosen part of speech, cleaned and trimmed.
  5. SENTENCES. Tatoeba dev + test splits. A sentence is attached to the headwords
     its words belong to, best (commonest words, medium length) first, at most
     two per card and each sentence on at most three cards. Sentences with English
     personal names or sensitive words are skipped.

Sources (fetched by tools/fetch_sources.sh into tools/sources/<lang>/)
  English Wiktionary (Vuizur export)  CC BY-SA 3.0   headwords, forms, glosses
  german-nouns (gambolputty)          CC BY-SA 4.0   German noun gender
  OpenSubtitles 2018 de/fa            CC BY-SA 4.0   frequency (hermitdave)
  wordfreq                            Apache 2.0     frequency
  Tatoeba dev + test                  CC BY 2.0 FR   example sentences
  Persian WordNet (via NLTK omw)      free to use    Persian tail glosses (see below)

Usage
    python3 tools/generate_deck_new.py --lang de --count 10000 --out assets/decks/german_core.json
"""
import argparse
import collections
import csv
import html
import io
import json
import math
import os
import re
import sys
import unicodedata

SRC = os.environ.get("LINGO_SRC", "tools/sources")
OVERRIDES = os.path.join("tools", "overrides")


def log(msg):
    print(msg, file=sys.stderr, flush=True)


# ---------------------------------------------------------------- normalisation
ZW = dict.fromkeys([0x200C, 0x200D, 0x200E, 0x200F, 0x0640, 0xFEFF], None)
FA_MAP = {ord("ي"): "ی", ord("ك"): "ک", ord("ۀ"): "ه", ord("ة"): "ه", ord("ى"): "ی", ord("أ"): "ا",
          ord("إ"): "ا", ord("ؤ"): "و"}
FA_MARKS = re.compile("[ً-ٰٟۖ-ۭ]")
HI_JOINERS = re.compile("[‌‍]")


def norm_de(s):
    return unicodedata.normalize("NFC", s).lower()


def norm_fa(s):
    s = unicodedata.normalize("NFC", s).translate(ZW)
    s = s.translate(FA_MAP)
    return FA_MARKS.sub("", s)


def norm_hi(s):
    s = unicodedata.normalize("NFD", s)
    s = s.replace("़", "")  # nukta
    s = HI_JOINERS.sub("", s)
    return unicodedata.normalize("NFC", s)


UK_APOS = dict.fromkeys([0x2019, 0x02BC, 0x2018, 0x60, 0xB4], "'")


def norm_uk(s):
    """Ukrainian: lower case, stress marks off, every apostrophe the same one."""
    s = unicodedata.normalize("NFC", s).lower().replace("\u0301", "").translate(UK_APOS)
    return s


def norm_th(s):
    return unicodedata.normalize("NFC", s)


LANGS = {
    "de": dict(name="German", wik="de/de_en.tsv", wf="de", norm=norm_de,
               subs="de/subtitles_de_full.txt", script="latin",
               tatoeba=[("deu", "eng", "de/deu-eng-test.txt"), ("deu", "eng", "de/deu-eng-dev.txt")],
               word=re.compile(r"^[A-Za-zÄÖÜäöüß]+$"), cased=True, voice="de-DE-KatjaNeural", rtl=False, id="de_core"),
    "fa": dict(name="Persian", wik="fa/fa_en.tsv", wf="fa", norm=norm_fa,
               subs="fa/subtitles_fa_full.txt", script="arabic",
               tatoeba=[("eng", "pes", "fa/eng-fas-test.txt"), ("eng", "pes", "fa/eng-fas-dev.txt")],
               word=re.compile(r"^[؀-ۿ‌]+$"), voice="fa-IR-DilaraNeural", rtl=True, exact_only=True, id="fa_core"),
    "hi": dict(name="Hindi", wik="hi/hi_en.tsv", wf="hi", norm=norm_hi,
               subs=None, script="devanagari",
               tatoeba=[("eng", "hin", "hi/eng-hin-test.txt"), ("eng", "hin", "hi/eng-hin-dev.txt")],
               word=re.compile(r"^[ऀ-ॿ]+$"), voice="hi-IN-SwaraNeural", rtl=False, exact_only=True, verb_end="ना", id="hi_core"),
    "uk": dict(name="Ukrainian", wik="uk/uk_en.tsv", wf="uk", norm=norm_uk,
               subs=None, script="cyrillic",
               tatoeba=[("eng", "ukr", "uk/eng-ukr-test.txt"), ("eng", "ukr", "uk/eng-ukr-dev.txt")],
               word=re.compile(r"^[А-Яа-яЄєІіЇїҐґ'’ʼ-]+$"), voice="uk-UA-PolinaNeural", rtl=False,
               exact_only=True, id="uk_core"),
    "th": dict(name="Thai", wik="th/th_en.tsv", wf=None, norm=norm_th,
               subs=None, script="thai", thai=True,
               tatoeba=[("eng", "tha", "th/eng-tha-test.txt")],
               word=re.compile(r"^[ก-๎]+$"), voice="th-TH-PremwadeeNeural", rtl=False,
               exact_only=True, id="th_core"),
}

# ------------------------------------------------------------------- dictionary
BLOCK_RE = re.compile(r"<i>([^<]+)</i>\s*<br>\s*<ol>(.*?)</ol>", re.S)
TAG_RE = re.compile(r"<[^>]+>")
FORM_START = (
    r"plural|singular|nominative|genitive|dative|accusative|instrumental|locative|vocative|ablative|"
    r"oblique|feminine|masculine|neuter|first|second|third|first-person|second-person|"
    r"third-person|1st|2nd|3rd|past|present|gerund|imperative|subjunctive|indicative|"
    r"conditional|future|imperfect|alternative|archaic|obsolete|superlative|comparative|absolute|"
    r"diminutive|augmentative|inflection|ellipsis|eye dialect|nonstandard|misspelling|dated form|"
    r"verb form|participle|form|dialectal|poetic|literary form|truncation|obsolete form|"
    r"rare form|verbal noun|adverbial|impersonal|inflected|short form|long form|contraction|"
    r"colloquial form|informal form|spoken form|perfective|imperfective|causative|agentive|"
    r"strong|weak|mixed|attributive|predicative|negative|negated|dialect|variant|romanization|"
    r"transliteration|honorific|polite|plural of|stem"
)
FORM_RE = re.compile(r"^(\([^)]*\)\s*)*(" + FORM_START + r")\b[^.;]{0,120}?\b(of|form)\b", re.I)
META_RE = re.compile(r"^(nuqtaless|alternative|synonym of|clipping of|abbreviation of|initialism of|"
                     r"used in the expression|used in|romanization of|obsolete spelling|"
                     r"nonstandard spelling|dated spelling|contraction of|acronym of|"
                     r"short for|ellipsis of|eye dialect|misspelling)", re.I)
DEAD_SENSE_RE = re.compile(
    r"^\(?(biblical|chiefly (early|obsolete|archaic|dated|dialectal|poetic|regional|historical)|early new high german|middle high german|archaic|obsolete|dialectal|poetic|regional|rare|dated|historical|misspelling|"
    r"eye dialect|nonstandard|jocular|euphemistic|slang|vulgar|offensive|derogatory|"
    r"austria|switzerland|swiss|bavarian|low german|swabian|colloquial,? dialectal|"
    r"classical persian|old persian|dari|tajik|afghanistan|urdu|punjabi|braj|awadhi|"
    r"bhojpuri|rajasthani|maithili|sanskrit|dialect|russism|surzhyk)\b", re.I)
VULGAR_RE = re.compile(
    r"\b(vulgar|fuck\w*|shit\w*|rape|raped|prostitut\w*|whore|bitch|dick|cock|pussy|"
    r"porn\w*|genitals|masturbat\w*|sexual intercourse|make love|slut\w*|cunt|penis|vagina|"
    r"asshole|bastard|anus|arse|ass\b|pimp|faggot|nigger|retard\w*|incest|semen|sperm|"
    r"testicle\w*|vulva|clitoris|orgasm|erection|bugger|turd|piss\w*|dung)\b", re.I)
BAD_POS = {"name", "character", "symbol", "punct", "proverb", "phrase", "prep_phrase", "abbrev",
           "suffix", "prefix", "affix", "infix", "circumfix", "interfix", "letter", "contraction",
           "initialism", "acronym", "abbreviation", "root", "combining form", "romanization",
           "numeral symbol", "pronunciation spelling"}
POS_OF = {"noun": ("n", "noun"), "adj": ("adj", "adjective"), "verb": ("v", "verb"),
          "adv": ("adv", "adverb"), "pron": ("pron", "pronoun"), "postp": ("post", "postposition"),
          "prep": ("prep", "preposition"), "conj": ("conj", "conjunction"),
          "intj": ("interj", "interjection"), "num": ("num", "numeral"),
          "det": ("det", "determiner"), "article": ("det", "article"), "art": ("det", "article"),
          "particle": ("part", "particle"), "adv/prep": ("adv", "adverb"),
          "classifier": ("clf", "classifier"), "verb phrase": ("v", "verb")}
PAREN = re.compile(r"\(([^()]*)\)")
KEEP_PAREN = re.compile(
    r"^(colloquial|informal|formal|slang|literary|figurative\w*|by extension|idiom\w*|"
    r"intransitive|transitive|reflexive|auxiliary|impersonal|usually.*|especially.*|"
    r"often.*|of .{1,20}|with .{1,20}|used .{1,25}|in .{1,18}|botany|anatomy|zoology|medicine|"
    r"law|computing|music|mathematics|chemistry|physics|biology|linguistics|grammar|business|"
    r"finance|military|religion|sports?|cooking|nautical|geometry|geology|astronomy|"
    r"architecture|chess|plural|singular|masculine|feminine|uncountable|countable|"
    r"followed by .{1,15}|as a .{1,15}|as an .{1,15}|of the .{1,20})\b", re.I)


def load_wikt(path, norm, lang=None):
    """-> (entries, form map).  entries: head -> {blocks:[(pos, [senses])], reading}
    form map: normalised form -> [heads] (heads that list it, the head itself first)."""
    entries, fmap, form_only = {}, collections.defaultdict(list), set()
    latin = re.compile(r"[A-Za-zÀ-ɏḀ-ỿ]")
    for line in io.open(path, encoding="utf-8"):
        head_field, _, body = line.rstrip("\n").partition("\t")
        if not body:
            continue
        parts = head_field.split("|")
        head = parts[0].strip()
        if not head:
            continue
        blocks = []
        for pos, ol in BLOCK_RE.findall(body):
            senses = [html.unescape(TAG_RE.sub("", s)).strip() for s in re.findall(r"<li>(.*?)</li>", ol, flags=re.S)]
            senses = [re.sub(r"\s+", " ", s).strip(" ;,") for s in senses if s.strip()]
            real = [s for s in senses if not FORM_RE.match(s)]
            if real:
                blocks.append((pos.strip().lower(), real))
        if not blocks:
            form_only.add(head)
        entry = entries.setdefault(head, {"blocks": [], "reading": None})
        entry["blocks"] += blocks
        for f in parts:
            f = f.strip()
            if not f or " " in f:
                continue
            if lang == "uk" and "\u0301" in f and norm(f) == norm(head):
                entry.setdefault("stressed", unicodedata.normalize("NFC", f))
            if latin.search(f) and not latin.search(head):
                entry.setdefault("latins", []).append(f)
                if entry["reading"] is None:
                    entry["reading"] = f
                continue
            n = norm(f)
            if head not in fmap[n]:
                fmap[n].append(head)
    # Wiktionary's German verb tables also list the auxiliary (bin, hat, wird ...) and
    # the articles (der, einen, keiner ...) under every verb/noun/adjective that shows
    # a perfect or a declension, which would hand those words' counts to hundreds of
    # unrelated headwords. Give such forms back to their true owners.
    if lang == "de":
        aux = set()
        for a in ("haben", "sein", "werden"):
            aux |= {n for n, hs in fmap.items() if a in hs}
        for n in list(fmap):
            hs = fmap[n]
            if len(hs) > 100:
                fmap[n] = [h for h in hs if len(h) <= 4]
            elif n in aux:
                keep = [h for h in hs if h in ("haben", "sein", "werden") or norm(h) == n]
                if keep:
                    fmap[n] = keep
    if lang == "fa":
        # Verb tables list few single-word forms, but Persian past tenses are regular:
        # past stem (infinitive minus the final ن) + personal endings, with می/نمی/ن prefixes.
        for h, e in entries.items():
            if not (h.endswith("تن") or h.endswith("دن")) or len(h) < 4 or " " in h:
                continue
            if not any(b[0] == "verb" for b in e["blocks"]):
                continue
            st = h[:-1]
            forms = set()
            for pre in ("", "می", "نمی", "ن", "ب"):
                for suf in ("", "م", "ی", "یم", "ید", "ند", "ه"):
                    if pre == "ب" and suf not in ("", "م", "ی", "یم", "ید", "ند"):
                        continue
                    forms.add(pre + st + suf)
            for f in forms:
                n = norm(f)
                if not fmap.get(n):
                    fmap[n] = [h]
                elif h not in fmap[n] and all(x not in entries or not entries[x]["blocks"] for x in fmap[n]):
                    fmap[n].append(h)
    for h in list(entries):  # a head always lists itself
        n = norm(h)
        if " " not in h and h not in fmap[n]:
            fmap[n].insert(0, h)
    return entries, fmap


def clean_sense(s):
    s = html.unescape(s).strip()
    s = re.sub(r"\{\{[^}]*\}\}|\}\}|\{\{", "", s)
    s = re.sub(r"\[[^\]]*\]", "", s).strip()
    s = re.sub(r"^(To|A|An|The) ", lambda m: m.group(1).lower() + " ", s)
    if not s:
        return None

    def rep(m):
        inner = m.group(1).strip()
        return "(" + inner + ")" if KEEP_PAREN.match(inner) and len(inner) <= 30 else ""
    s = PAREN.sub(rep, s)
    s = re.sub(r"\s+", " ", s).strip(" ;,.")
    s = re.sub(r"\s+([;,.:])", r"\1", s)
    return s if s and len(s) >= 2 else None


def trim_senses(senses, max_n=4, max_chars=110):
    uniq = []
    for s in senses:
        k = re.sub(r"[^a-z ]", "", s.lower())
        if any(k == re.sub(r"[^a-z ]", "", u.lower()) or
               (len(k) > 8 and k in re.sub(r"[^a-z ]", "", u.lower())) for u in uniq):
            continue
        uniq.append(s)
    out, used = [], 0
    for s in uniq:
        if len(out) >= max_n:
            break
        add = len(s) + (2 if out else 0)
        if out and used + add > max_chars:
            break
        out.append(s)
        used += add
    return out


def good_blocks(entry):
    """[(pos, senses)] with only usable senses, plain senses before marked ones."""
    out = []
    for pos, raw in entry["blocks"]:
        if pos in BAD_POS:
            continue
        plain = []
        for s in raw:
            if DEAD_SENSE_RE.match(s) or META_RE.match(s) or VULGAR_RE.search(s):
                continue
            c = clean_sense(s)
            if c and not VULGAR_RE.search(c):
                plain.append(c)
        if plain:
            out.append((pos, plain))
    return out


# -------------------------------------------------------------------- frequency
def load_subs(path):
    out = {}
    for line in io.open(path, encoding="utf-8", errors="ignore"):
        w, _, c = line.rstrip("\n").rpartition(" ")
        if w and c.isdigit():
            out[w] = int(c)
    return out


def wordfreq_forms(lang, n):
    from wordfreq import top_n_list, word_frequency
    return {w: word_frequency(w, lang) for w in top_n_list(lang, n)}


def thai_frequency():
    """Thai has no wordfreq list; PyThaiNLP ships counts from the Thai National Corpus (written
    Thai, 100k words) and the Thai Textbook Corpus. -> (tnc, ttc) as {word: count}."""
    from pythainlp.corpus import get_corpus_path
    import pythainlp.corpus as pc
    base = os.path.dirname(pc.__file__)
    out = []
    for fn in ("tnc_freq.txt", "ttc_freq.txt"):
        d = collections.Counter()
        for line in io.open(os.path.join(base, fn), encoding="utf-8"):
            w, _, c = line.rstrip("\n").rpartition("\t")
            if w and c.isdigit():
                d[unicodedata.normalize("NFC", w.strip())] += int(c)
        out.append(dict(d))
    return out


_TH_TOK = {}


def th_tokenizer(words):
    from pythainlp.tokenize import word_tokenize
    from pythainlp.util import Trie
    trie = Trie(words)

    def tok(text):
        return [t for t in word_tokenize(text, custom_dict=trie, engine="newmm", keep_whitespace=False) if t.strip() and not re.match(r"^[\W_]+$", t)]
    return tok


def attribute(forms, fmap, norm, cfg, lem, capstat=None, entries_ok=()):
    """Surface-form counts -> headword counts, splitting ambiguous forms."""
    mass = collections.Counter()
    for surf, c in forms.items():
        if not surf or " " in surf:
            continue
        n = norm(surf)
        heads = fmap.get(n)
        if not heads:
            try:
                l = lem(surf)
            except Exception:
                l = None
            heads = fmap.get(norm(l)) if l else None
        if not heads:
            continue
        if cfg.get("cased"):
            caps = [h for h in heads if h[0].isupper()]
            lows = [h for h in heads if not h[0].isupper()]
            if caps and lows:
                cc, ll = capstat[0][n], capstat[1][n]
                pc = (cc + 0.2) / (cc + ll + 1.0) if cc + ll >= 3 else 0.2
            else:
                pc = 1.0 if caps else 0.0
            for group, share in ((caps, pc), (lows, 1.0 - pc)):
                if not group or share <= 0:
                    continue
                w = [3.0 if h == surf else 1.0 for h in group]
                tot = sum(w)
                for h, x in zip(group, w):
                    mass[h] += c * share * x / tot
            continue
        if cfg.get("exact_only"):
            vs = [h for h in heads if h.endswith(("تن", "دن")) and norm(h)[:-1] == n]
            if not vs and cfg.get("verb_end"):
                # Hindi: an inflected participle (दिया, कहा, सकता) that is also a noun: take the verb
                vs = [h for h in heads if h.endswith(cfg["verb_end"]) and norm(h) != n and norm(h)[:-2] != n]
            ex = [h for h in heads if norm(h) == n and h in entries_ok]
            if vs:
                heads = vs  # a past stem (بود, کرد, رفت): the verb, not a homograph noun
            elif ex:
                heads = ex
        w = [2.0 if norm(h) == n else 1.0 for h in heads]
        tot = sum(w)
        for h, x in zip(heads, w):
            mass[h] += c * x / tot
    return mass


def cased_stats(cfg):
    """German only. Counts, per lowercased surface form, how often it is written with a
    capital vs lower case away from the start of a sentence in Tatoeba. German nouns are
    always capitalised, so this tells nouns (Essen) from the verbs/adjectives/function words
    (essen, gut, als) that the lowercase frequency lists merge them with."""
    cap, low = collections.Counter(), collections.Counter()
    for a, b, rel in cfg["tatoeba"]:
        path = os.path.join(SRC, rel)
        if not os.path.exists(path):
            continue
        for line in io.open(path, encoding="utf-8", errors="ignore"):
            row = line.rstrip("\n").split("\t")
            if len(row) < 4:
                continue
            toks = tokens(row[2])
            for i, t in enumerate(toks):
                if i == 0 or not t[0].isalpha():
                    continue
                if t[0].isupper():
                    cap[t.lower()] += 1
                else:
                    low[t] += 1
    return cap, low


def ranks_of(mass):
    return {h: i + 1 for i, (h, _) in enumerate(sorted(mass.items(), key=lambda kv: -kv[1]))}


# -------------------------------------------------------------------- sentences
SENSITIVE_EN = re.compile(
    r"\b(suicid\w*|kill (him|her|my|your)self|rapes?|raped|molest\w*|nazis?|hitler|holocaust|fuck\w*|shit\w*|"
    r"bitch\w*|porn\w*|sex|sexual\w*|terroris\w*|bombs?|massacre\w*|genocide|slaves?|prostitut\w*|whore\w*|"
    r"dick|pussy|asshole|bastard|cunt|murder\w*|pedophil\w*|incest|jihad\w*|isis|blowjob|orgasm|naked|nude|"
    r"condoms?|erection|hooker|stripper|drunk|alcoholic|cocaine|heroin|gay|lesbian|racist|rapist|corpse)\b", re.I)
EN_NAMES = re.compile(
    r"\b(Tom|Tom's|Mary|Mary's|John|Alice|Bob|Jack|Mike|Ken|Jim|Bill|Betty|Tatoeba|Ann|Paul|Susan|Boston|"
    r"Peter|Sam|Tim|Tony|Lisa|Jane|George|Henry|Fred|Dan|Ben|Kate|Sue|Adam|Eva|Anna|Maria|David|Daniel|"
    r"Michael|Robert|James|Linda|Emily|Sarah|Anne|Charlie|Frank|Joe|Max|Nick|Pat|Ray|Tommy|Jimmy|Ali|"
    r"Ahmed|Muhammad|Mohammed|Fatima|Merkel|Trump|Biden|Obama|Putin|Hans|Klaus|Peter|Thomas|Maria|Ravi|"
    r"Raj|Rahul|Amit|Priya|Sita|Ram|Hassan|Reza|Maryam|Hossein|Farid|Mehdi|Sara|Karim)\b")
TOKEN_SPLIT = re.compile(r"[\s\.,;:!?\"“”„‘’'()\[\]{}…।॥،؛؟«»\-—–/]+")


def tokens(text):
    if _TH_TOK.get("f"):
        return _TH_TOK["f"](text)
    return [t for t in TOKEN_SPLIT.split(text) if t]


def load_pool(cfg, lang):
    pool, seen = [], set()
    for a, b, rel in cfg["tatoeba"]:
        path = os.path.join(SRC, rel)
        if not os.path.exists(path):
            log("  missing " + path)
            continue
        for line in io.open(path, encoding="utf-8", errors="ignore"):
            row = line.rstrip("\n").split("\t")
            if len(row) < 4:
                continue
            if row[0] == "eng":
                en, tl = row[2], row[3]
            else:
                tl, en = row[2], row[3]
            tl, en = re.sub(r"\s+", " ", tl).strip(), re.sub(r"\s+", " ", en).strip()
            if not tl or not en or tl in seen:
                continue
            seen.add(tl)
            n = len(tokens(tl))
            if n < 3 or n > 13 or len(tl) > 110:
                continue
            if SENSITIVE_EN.search(en) or EN_NAMES.search(en) or EN_NAMES.search(tl):
                continue
            if "http" in tl or re.search(r"\d", tl):
                continue
            pool.append((tl, en))
    return pool



# ------------------------------------------------------------------- readings
FA_CONS = {"ب": "b", "پ": "p", "ت": "t", "ث": "s", "ج": "j", "چ": "c", "ح": "h", "خ": "x", "د": "d",
           "ذ": "z", "ر": "r", "ز": "z", "ژ": "j", "س": "s", "ش": "c", "ص": "s", "ض": "z", "ط": "t",
           "ظ": "z", "غ": "q", "ف": "f", "ق": "q", "ک": "k", "گ": "g", "ل": "l", "م": "m", "ن": "n",
           "ه": "h", "ع": "", "ء": "", "ئ": "", "ؤ": ""}
LATIN_FA = {"š": "c", "č": "c", "ž": "j", "x": "x", "ġ": "q", "ḡ": "q", "ʿ": "", "ʾ": "", "'": "", "’": "", "ʔ": ""}


def fa_skel(word):
    return "".join(FA_CONS.get(ch, "") for ch in norm_fa(word))


def lat_skel(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch) or ch == "\u030c")
    t = unicodedata.normalize("NFC", t)
    out = []
    for ch in t:
        if ch in LATIN_FA:
            out.append(LATIN_FA[ch])
        elif ch in "aeiouyw-":
            continue
        elif ch.isalpha():
            out.append(ch)
    return "".join(out)


def edit1(a, b):
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            return a[i + 1:] == b[i + 1:] or a[i:] == b[i + 1:] or a[i + 1:] == b[i:]
    return True


def persian_reading(head, latins):
    """The Wiktionary lines list transliterations of every inflected form, in no fixed order.
    Pick the one whose consonant skeleton equals the headword's, if there is one."""
    sk = fa_skel(head)
    if not sk or not latins:
        return None
    best = None
    for t in latins:
        if " " in t or "-" in t:
            continue
        k = lat_skel(t)
        if k == sk or (len(sk) >= 5 and edit1(k, sk)):
            if best is None or len(t) < len(best):
                best = t
    return unicodedata.normalize("NFC", best) if best else None


def edit_dist(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def thai_skel(t):
    """Consonants of a romanization, with the Paiboon and Royal Thai spellings of the same sound
    folded together (g/k, dt/t, bp/p, j/ch ...)."""
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    for a, b in (("bp", "p"), ("dt", "t"), ("ph", "p"), ("th", "t"), ("kh", "k"), ("ch", "j"), ("ng", "N"),
                 ("g", "k"), ("c", "j"), ("v", "w")):
        t = t.replace(a, b)
    return "".join(ch for ch in t if ch.isalpha() and ch not in "aeiouyw\u0254\u025b\u0289\u0259\u026f\u0268h")


def thai_reading(head, latins):
    """A Wiktionary Thai line lists the romanizations of the headword and of the classifiers and
    related words on the same line, in no fixed order. Keep the one that has the headword's number
    of syllables and whose consonants are closest to a rough romanization (Royal Thai) of the word."""
    if not latins:
        return None
    from pythainlp.tokenize import syllable_tokenize
    from pythainlp.transliterate import romanize
    try:
        n = len(syllable_tokenize(head, engine="dict"))
        rough = thai_skel(romanize(head, engine="royin"))
    except Exception:
        return None
    cands = [t for t in dict.fromkeys(latins) if " " not in t]
    best = None
    for t in cands:
        gap = abs(t.count("-") + 1 - n)
        d = edit_dist(thai_skel(t), rough)
        # one candidate on the line is almost certainly the headword's own; several need to match well
        ok = ((gap == 0 and d <= max(2, len(rough) // 2)) or (gap == 1 and d <= max(1, len(rough) // 4))) if len(cands) == 1 else (gap == 0 and d <= max(1, len(rough) // 3))
        if ok and (best is None or (gap, d) < best[0]):
            best = ((gap, d), t)
    return unicodedata.normalize("NFC", best[1]) if best else None


DEV_CONS = {"क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ṅ", "च": "ch", "छ": "chh", "ज": "j", "झ": "jh",
            "ञ": "ñ", "ट": "ṭ", "ठ": "ṭh", "ड": "ḍ", "ढ": "ḍh", "ण": "ṇ", "त": "t", "थ": "th", "द": "d",
            "ध": "dh", "न": "n", "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r",
            "ल": "l", "व": "v", "श": "ś", "ष": "ṣ", "स": "s", "ह": "h", "क़": "q", "ख़": "kh", "ग़": "ġ",
            "ज़": "z", "ड़": "ṛ", "ढ़": "ṛh", "फ़": "f", "ळ": "ḷ"}
NUKTA = {"क": "q", "ख": "kh", "ग": "ġ", "ज": "z", "ड": "ṛ", "ढ": "ṛh", "फ": "f"}
DEV_VOW = {"अ": "a", "आ": "ā", "इ": "i", "ई": "ī", "उ": "u", "ऊ": "ū", "ऋ": "ri", "ए": "e", "ऐ": "ai",
           "ओ": "o", "औ": "au", "ऑ": "o", "ऍ": "e"}
DEV_MATRA = {"ा": "ā", "ि": "i", "ी": "ī", "ु": "u", "ू": "ū", "ृ": "ri", "े": "e", "ै": "ai", "ो": "o",
             "ौ": "au", "ॉ": "o", "ॅ": "e"}


def hindi_romanize(word):
    """Devanagari -> Latin with schwa deletion (word-final, and medial in VC-C(V) position)."""
    w = unicodedata.normalize("NFC", word)
    units = []  # each: [consonants, vowel or None(inherent), nasal]
    i = 0
    while i < len(w):
        ch = w[i]
        if ch in DEV_VOW:
            units.append(["", DEV_VOW[ch], False])
            i += 1
        elif ch in DEV_CONS:
            cons = DEV_CONS[ch]
            i += 1
            if i < len(w) and w[i] == "\u093c":
                cons = NUKTA.get(ch, cons)
                i += 1
            while i < len(w) and w[i] == "\u094d" and i + 1 < len(w) and w[i + 1] in DEV_CONS:
                c2 = DEV_CONS[w[i + 1]]
                i += 2
                if i < len(w) and w[i] == "\u093c":
                    c2 = NUKTA.get(w[i - 1], c2)
                    i += 1
                cons += c2
            vowel = None
            if i < len(w) and w[i] == "\u094d":  # trailing virama: bare consonant
                vowel = ""
                i += 1
            elif i < len(w) and w[i] in DEV_MATRA:
                vowel = DEV_MATRA[w[i]]
                i += 1
            units.append([cons, vowel, False])
        elif ch in ("ं", "ँ"):
            if units:
                units[-1][2] = True
            i += 1
        elif ch == "ः":
            units.append(["h", "", False])
            i += 1
        elif ch in ("\u093c", "\u200c", "\u200d"):
            i += 1
        else:
            return None
    n = len(units)
    out = []
    kept_prev = False
    for k, (cons, vowel, nasal) in enumerate(units):
        if vowel is None:  # inherent a
            last = k == n - 1
            nxt = units[k + 1] if k + 1 < n else None
            nxt_explicit = nxt is not None and nxt[1] not in (None, "") or (nxt is not None and nxt[0] == "")
            if last and k > 0:
                vowel = ""
            elif k > 0 and kept_prev and nxt_explicit and not nasal and not units[k - 1][2]:
                vowel = ""
            else:
                vowel = "a"
        kept_prev = vowel != ""
        out.append(cons + vowel + ("n" if nasal else ""))
    txt = "".join(out)
    txt = txt.replace("ṅ", "n").replace("ñ", "n")
    return txt



# ----------------------------------------------------------- Persian WordNet tail
OMW_FAS = os.path.join("omw", "fas", "wn-data-fas.tab")
WN_DIR = os.path.join("omw", "wordnet")
CLITIC = ("م", "ت", "ش", "مان", "تان", "شان")


def english_wordnet():
    wn = {}
    for fname, p in (("noun", "n"), ("verb", "v"), ("adj", "a"), ("adv", "r")):
        for line in io.open(os.path.join(SRC, WN_DIR, "data." + fname), encoding="utf-8"):
            if line.startswith("  "):
                continue
            t = line.split(" ")
            wc = int(t[3], 16)
            words = [re.sub(r"\(.*\)$", "", t[4 + 2 * i]).replace("_", " ") for i in range(wc)]
            wn[t[0] + "-" + p] = words
    return wn


def omw_tail(cards, entries, fmap, norm, sub, wf, drop, need):
    """Persian words that occur in the frequency lists but have no usable Wiktionary entry,
    glossed from Persian WordNet (automatically built; free to use). Only words that map to
    exactly one synset are taken (ambiguous ones are the unreliable ones), words with
    pronoun clitics are skipped, and glosses are the synset's English lemmas."""
    wn = english_wordnet()
    fas = collections.defaultdict(list)
    for line in io.open(os.path.join(SRC, OMW_FAS), encoding="utf-8"):
        if line.startswith("#"):
            continue
        a = line.rstrip("\n").split("\t")
        if len(a) == 3 and a[1] == "lemma" and " " not in a[2].strip():
            fas[norm(a[2])].append(a[0])
    have = {norm(c["lemma"]) for c in cards}
    m_sub, m_wf = collections.Counter(), collections.Counter()
    for sname, c in (sub or {}).items():
        m_sub[norm(sname)] += c
    for sname, c in wf.items():
        m_wf[norm(sname)] += c
    cand = []
    for n, ids in fas.items():
        if n in have or fmap.get(n) or n in drop or len(n) < 3 or len(ids) > 3:
            continue
        if len(ids) > 1:
            first = set(w.lower() for w in wn.get(ids[0], []))
            if any(i[-1] != ids[0][-1] or not (first & set(w.lower() for w in wn.get(i, []))) for i in ids[1:]):
                continue
        if n not in m_sub and n not in m_wf:
            continue
        if not re.match(r"^[\u0600-\u06FF]+$", n):
            continue
        clit = False
        for suf in CLITIC:
            if n.endswith(suf) and len(n) - len(suf) >= 2:
                stem = n[: -len(suf)]
                if stem in fas or fmap.get(stem) or stem in m_sub:
                    clit = True
        if clit:
            continue
        words = [w for sid in ids for w in wn.get(sid, []) if w and w[0].islower() and VULGAR_RE.search(w) is None]
        words = list(dict.fromkeys(words))
        if not words:
            continue
        cand.append((n, ids[0], words))
    rs = {w: i + 1 for i, (w, _) in enumerate(m_sub.most_common())}
    rw = {w: i + 1 for i, (w, _) in enumerate(m_wf.most_common())}
    big = max(len(rs), len(rw), 1) * 2
    cand.sort(key=lambda t: (math.log(rs.get(t[0], big)) + math.log(rw.get(t[0], big)), t[0]))
    names = {"n": ("n", "noun"), "v": ("v", "verb"), "a": ("adj", "adjective"), "r": ("adv", "adverb")}
    out = []
    for n, sid, words in cand:
        gloss = "; ".join(trim_senses(words, max_n=4, max_chars=70))
        p, pname = names[sid[-1]]
        out.append({"lemma": n, "pos": p, "posName": pname, "gloss": gloss})
        if len(out) >= need:
            break
    return out



def dict_tail(entries, have, cfg, drop, need, lang):
    """Wiktionary headwords with a real gloss that no frequency list attests. They are genuine
    dictionary words but have no frequency evidence, so they follow all counted words, shortest
    first (short words are, on the whole, commoner ones)."""
    skip = re.compile(r"^(an? (kind|type|species|variety|name|epithet|form|title|class)\b|name of|epithet of|"
                      r"patronymic|female given|male given|given name|surname|alternative|urdu|the \w+ (language|people)|"
                      r"\w+ (person|man|woman)$)", re.I)
    out = []
    for h, e in entries.items():
        if h in have or h in drop or " " in h or len(h) < 2:
            continue
        if not cfg["word"].match(h.replace("\u200c", "")):
            continue
        blocks = good_blocks(e)
        if not blocks:
            continue
        pos, senses = blocks[0]
        senses = [x for x in senses if not skip.match(x)]
        if not senses:
            continue
        p, pname = POS_OF.get(pos, ("x", pos))
        gloss = "; ".join(trim_senses(senses))
        if not gloss or VULGAR_RE.search(gloss):
            continue
        out.append({"lemma": h, "pos": p, "posName": pname, "gloss": gloss})
    out.sort(key=lambda c: (len(c["lemma"]), c["lemma"]))
    return out[:need]


# ------------------------------------------------------------------------ build
def load_overrides(lang):
    p = os.path.join(OVERRIDES, lang + ".json")
    if os.path.exists(p):
        return json.load(io.open(p, encoding="utf-8"))
    return {}


def german_genders():
    out = {}
    path = os.path.join(SRC, "de", "nouns.csv")
    for row in csv.DictReader(io.open(path, encoding="utf-8")):
        gs = [row[k] for k in ("genus", "genus 1", "genus 2", "genus 3", "genus 4") if row.get(k)]
        gs = [g for g in dict.fromkeys(gs) if g in ("m", "f", "n")]
        if gs and row["lemma"] not in out:
            out[row["lemma"]] = gs
    return out


ART = {"m": "der", "f": "die", "n": "das"}
GEN = {"m": "masculine", "f": "feminine", "n": "neuter"}


def build(args):
    lang = args.lang
    cfg = LANGS[lang]
    norm = cfg["norm"]
    ov = load_overrides(lang)
    drop = set(ov.get("drop", []))
    gloss_ov = ov.get("gloss", {})
    pos_ov = ov.get("pos", {})

    log("reading Wiktionary")
    entries, fmap = load_wikt(os.path.join(SRC, cfg["wik"]), norm, lang)
    log("  %d headwords, %d distinct forms" % (len(entries), len(fmap)))

    if cfg.get("thai"):
        from pythainlp.corpus import thai_words
        _TH_TOK["f"] = th_tokenizer(set(thai_words()) | {h for h in entries if " " not in h})
    try:
        import simplemma
        lem = lambda w: simplemma.lemmatize(w, lang=lang)
    except Exception:
        lem = lambda w: None

    log("frequency")
    thai_lists = None
    if cfg.get("thai"):
        thai_lists = thai_frequency()
        wf = thai_lists[0]
    else:
        wf = wordfreq_forms(cfg["wf"], 200000)
    capstat = cased_stats(cfg) if cfg.get("cased") else None
    ok = {h for h, e in entries.items() if good_blocks(e)}
    m_wf = attribute(wf, fmap, norm, cfg, lem, capstat, ok)
    masses = [(m_wf, 0.5 if cfg["subs"] else 1.0)]
    if thai_lists:
        masses = [(m_wf, 0.6), (attribute(thai_lists[1], fmap, norm, cfg, lem, capstat, ok), 0.4)]
    sub = None
    if cfg["subs"]:
        sub = load_subs(os.path.join(SRC, cfg["subs"]))
        m_sub = attribute(sub, fmap, norm, cfg, lem, capstat, ok)
        masses.append((m_sub, 0.5))
    rks = [(ranks_of(m), w, max(len(m), 1)) for m, w in masses]

    genders = german_genders() if lang == "de" else {}

    cands = {}
    for head in set().union(*[set(m) for m, _ in masses]):
        if head in drop or head in cands:
            continue
        if not cfg["word"].match(head.replace("‌", "")) and not (lang == "de" and "-" in head):
            continue
        entry = entries.get(head)
        if not entry:
            continue
        blocks = good_blocks(entry)
        if not blocks:
            continue
        # part of speech: for German a noun must have a known gender
        pos, senses = None, None
        if not (lang == "de" and head[0].isupper()):
            func = ({"pron", "prep", "conj", "adv", "intj", "det", "num", "particle", "postp", "article", "art"}
                    if lang == "de" else {"pron", "prep", "conj"})
            blocks = sorted(blocks, key=lambda b: -(len(b[1]) + (3 if b[0] in func else 0)))
        for p, s in blocks:
            if p == "noun" and lang == "de":
                if head in genders:
                    pos, senses = p, s
                    break
                continue
            pos, senses = p, s
            break
        if pos is None:
            continue
        if lang == "de":
            if pos != "noun" and head[0].isupper():
                continue  # a capitalised non-noun is a sentence-initial form or a name
            if pos == "noun" and len(head) < 3 and head not in ("Au",):
                continue
        sc = 0.0
        for r, w, cap in rks:
            sc += w * math.log(r.get(head, cap * 2))
        cands[head] = (sc, pos, senses)

    ordered = sorted(cands.items(), key=lambda kv: (kv[1][0], kv[0]))
    log("  %d candidate lemmas" % len(ordered))

    cards = []
    for head, (sc, pos, senses) in ordered:
        gloss = gloss_ov.get(head) or "; ".join(trim_senses(senses))
        if not gloss or VULGAR_RE.search(gloss):
            continue
        pos = pos_ov.get(head, pos)
        p, pname = POS_OF.get(pos, ("x", pos))
        card = {"lemma": head, "pos": p, "posName": pname, "gloss": gloss}
        if lang == "de" and pos == "noun":
            gs = genders[head]
            card["posName"] = "/".join(GEN[g] for g in gs) + " noun (" + "/".join(ART[g] for g in gs) + ")"
        cards.append(card)
        if len(cards) >= args.count:
            break
    log("  %d cards from Wiktionary" % len(cards))
    if lang in ("fa", "hi", "th", "uk") and len(cards) < args.count and not args.no_tail:
        have = {c["lemma"] for c in cards}
        dt = dict_tail(entries, have, cfg, drop, args.count - len(cards), lang)
        cards += dt
        log("  + %d unattested Wiktionary words -> %d cards" % (len(dt), len(cards)))
    if lang == "fa" and len(cards) < args.count:
        tail = omw_tail(cards, entries, fmap, norm, sub, wf, drop, args.count - len(cards))
        for card in tail:
            fmap[norm(card["lemma"])] = [card["lemma"]]
        cards += tail
        log("  + %d from Persian WordNet -> %d cards" % (len(tail), len(cards)))

    for card in cards:
        rd = None
        if lang == "fa":
            rd = persian_reading(card["lemma"], entries.get(card["lemma"], {}).get("latins", []))
        elif lang == "hi":
            rd = hindi_romanize(card["lemma"])
        elif lang == "th":
            rd = thai_reading(card["lemma"], entries.get(card["lemma"], {}).get("latins", []))
        elif lang == "uk":
            st = entries.get(card["lemma"], {}).get("stressed")
            if st and norm(st) == norm(card["lemma"]):
                card["stressed"] = st
        if rd:
            card["reading"] = rd

    # sentences
    log("sentences")
    pool = load_pool(cfg, lang)
    rank_of = {c["lemma"]: i + 1 for i, c in enumerate(cards)}
    head_cards = collections.defaultdict(list)
    for c in cards:
        head_cards[c["lemma"]].append(c)
    cand_by_head = collections.defaultdict(list)
    for si, (tl, en) in enumerate(pool):
        toks = tokens(tl)
        heads, ranks = set(), []
        for t in toks:
            hs = fmap.get(norm(t)) or []
            hs = [h for h in hs if h in rank_of]
            if not hs:
                ranks.append(args.count * 1.5)
                continue
            best = min(hs, key=lambda h: rank_of[h])
            ranks.append(rank_of[best])
            if len(hs) == 1 or norm(best) == norm(t):
                heads.add(best)
        if not heads:
            continue
        ranks.sort()
        quality = sum(math.log(r + 5) for r in ranks) / len(ranks) + 0.04 * abs(len(toks) - 7)
        for h in heads:
            cand_by_head[h].append((quality, si))
    used = collections.Counter()
    nsent = 0
    for c in sorted(cards, key=lambda c: -rank_of[c["lemma"]]):  # rare words choose first
        lst = sorted(cand_by_head.get(c["lemma"], []))
        picks = []
        for q, si in lst:
            if used[si] >= 3:
                continue
            picks.append(si)
            if len(picks) == 2:
                break
        for si in picks:
            used[si] += 1
        c["_pick"] = picks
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
    ordered_keys = ["id", "rank", "lemma", "pos", "posName", "gloss", "reading", "stressed", "sentences"]
    cards = [{k: c[k] for k in ordered_keys if k in c} for c in cards]
    deck = {
        "schemaVersion": 2, "id": cfg["id"], "name": cfg["name"] + " Core", "language": lang,
        "languageName": cfg["name"], "script": cfg["script"], "targetVoice": cfg["voice"],
        "rtl": cfg["rtl"], "cardCount": len(cards), "sentenceCount": nsent,
        "coverage": {"cardsWithSentences": with_s, "cardsWithoutSentences": len(cards) - with_s},
        "orderingNote": ORDERING[lang],
        "sources": SOURCES[lang],
        "cards": cards,
    }
    if not cfg["rtl"]:
        del deck["rtl"]
    with io.open(args.out, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, separators=(",", ":"))
    log("wrote %s: %d cards, %d with sentences (%.0f%%), %d sentences" % (
        args.out, len(cards), with_s, 100.0 * with_s / max(len(cards), 1), nsent))


ORDERING = {
    "de": "Dictionary forms (infinitives for verbs, nominative singular for nouns, capitalised as in German); nouns show their gender and article. Ordered by a blend of subtitle and web frequency; every inflected form is traced to its headword through Wiktionary's own form lists; names, vulgar words and inflected forms removed.",
    "fa": "Dictionary forms (infinitives for verbs). Ordered by a blend of subtitle and web frequency; every inflected form is traced to its headword through Wiktionary's own form lists; names, vulgar words and inflected forms removed. Cards carry the Wiktionary transliteration where it has one. Wiktionary lists about 6,500 Persian words that occur in the frequency data; the remaining cards (the tail of the deck) come from Persian WordNet, are less reliable, and are ordered by frequency among themselves.",
    "uk": "Dictionary forms (infinitives for verbs, nominative singular for nouns), with the stress marked on the headword where Wiktionary gives it. Ordered by web and subtitle frequency (wordfreq); every inflected form is traced to its headword through Wiktionary's own form lists; names, vulgar words, Russianisms and inflected forms removed.",
    "th": "Dictionary words as Wiktionary spells them. Ordered by frequency in the Thai National Corpus (written Thai, so formal and news vocabulary rank a little higher than in speech) blended with the Thai Textbook Corpus; names, vulgar words and affixes removed. Cards carry the Wiktionary romanization with tone marks. Thai has no spaces, so example sentences are split into words with PyThaiNLP to find which words they teach.",
    "hi": "Dictionary forms (the -ना infinitive for verbs, direct singular for nouns). Ordered by web frequency (wordfreq); every inflected form is traced to its headword through Wiktionary's own form lists; names, vulgar words and inflected forms removed. Cards carry a Latin transliteration generated from the Devanagari spelling (schwa deletion applied; approximate).",
}
SOURCES = {
    "de": {"frequency": "OpenSubtitles 2018 de via hermitdave/FrequencyWords (CC BY-SA 4.0); wordfreq (Apache-2.0)",
           "glosses": "English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0)",
           "gender": "german-nouns by gambolputty, derived from Wiktionary (CC BY-SA 4.0)",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
    "fa": {"frequency": "OpenSubtitles 2018 fa via hermitdave/FrequencyWords (CC BY-SA 4.0); wordfreq (Apache-2.0)",
           "glosses": "English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0); the last cards (after the Wiktionary-attested words) are glossed from Persian WordNet (free to use) and Princeton WordNet 3.0",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
    "uk": {"frequency": "wordfreq (Apache-2.0)",
           "glosses": "English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0)",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
    "th": {"frequency": "Thai National Corpus and Thai Textbook Corpus word counts, bundled in PyThaiNLP (CC0 / Apache-2.0)",
           "glosses": "English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0)",
           "sentences": "Tatoeba (CC BY 2.0 FR); word splitting by PyThaiNLP (Apache-2.0)"},
    "hi": {"frequency": "wordfreq (Apache-2.0)",
           "glosses": "English Wiktionary via Vuizur/Wiktionary-Dictionaries (CC BY-SA 3.0)",
           "sentences": "Tatoeba (CC BY 2.0 FR)"},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=sorted(LANGS))
    ap.add_argument("--count", type=int, default=10000)
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-tail", action="store_true", help="stop at the words the frequency data attests")
    build(ap.parse_args())


if __name__ == "__main__":
    main()
