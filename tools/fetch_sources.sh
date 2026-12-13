#!/usr/bin/env bash
# Download the open datasets the deck generator needs.
#
# These are ~125 MB total, so they are fetched rather than committed. Every
# one is openly licensed; attribution is recorded in each generated deck's
# "sources" field and in README.md.
#
#   Wiktionary bilingual data  CC BY-SA 3.0
#   Tatoeba sentence pairs     CC BY 2.0 FR
#   JMdict (via pip)           CC BY-SA 4.0, EDRDG
#   CC-CEDICT (via hanzipy)    CC BY-SA 4.0
#   Leiden Weibo word counts   (via hanzipy)
#   complete-hsk-vocabulary    MIT
#   OpenSubtitles zh_cn list   hermitdave/FrequencyWords, CC BY-SA 4.0
#   OpenSubtitles ko list      hermitdave/FrequencyWords, CC BY-SA 4.0
#   Wiktionary ko-en           Vuizur export, CC BY-SA 3.0
#   Kengdic                    MPL 2.0 / LGPL 2.0+
#   topik-words (NIKL grades)  CC BY-SA 2.0 KR
#   OpenSubtitles it list      hermitdave/FrequencyWords, CC BY-SA 4.0
#   Wiktionary it-en           Vuizur export, CC BY-SA 3.0
#   OpenSubtitles tl list      hermitdave/FrequencyWords, CC BY-SA 4.0
#   Wiktionary tl-en           Vuizur export, CC BY-SA 3.0
#   OpenSubtitles pt_br list   hermitdave/FrequencyWords, CC BY-SA 4.0
#   Wiktionary pt-en           Vuizur export, CC BY-SA 3.0
#   Wiktionary tr-en           Vuizur export, CC BY-SA 3.0
#   Wiktionary de-en, fa-en, hi-en   Vuizur export, CC BY-SA 3.0
#   OpenSubtitles de, fa lists hermitdave/FrequencyWords, CC BY-SA 4.0
#   german-nouns (noun gender) gambolputty, CC BY-SA 4.0
#   Open Multilingual Wordnet (Persian) + Princeton WordNet 3.0, via NLTK data
#                              Persian WordNet: free to use; WordNet: Princeton licence
#
#   Wiktionary uk-en, th-en    Vuizur export, CC BY-SA 3.0
#   OpenSubtitles sv, nl lists hermitdave/FrequencyWords, CC BY-SA 4.0
#   FreeDict swe-eng, eng-swe, nld-eng, eng-nld   GPL (Debian packages dict-freedict-*)
#   Open Multilingual Wordnet (Swedish, Dutch) + Princeton WordNet 3.0, via NLTK data
#   UniMorph swe, nld          CC BY-SA 3.0
#
# Usage:  bash tools/fetch_sources.sh

set -euo pipefail
DEST="${LINGO_SRC:-$(dirname "$0")/sources}"
mkdir -p "$DEST"

get() {
  local url="$1" out="$2"
  if [ -s "$DEST/$out" ]; then
    echo "  have $out"
  else
    echo "  fetching $out"
    curl -fsSL --retry 3 "$url" -o "$DEST/$out"
  fi
}

VUIZUR="https://raw.githubusercontent.com/Vuizur/Wiktionary-Dictionaries/master"
HELSINKI="https://raw.githubusercontent.com/Helsinki-NLP/Tatoeba-Challenge/master/data/test"

echo "Bilingual dictionaries (Wiktionary)"
get "$VUIZUR/Russian-English%20Wiktionary%20dictionary.tsv" "Russian-English_Wiktionary_dictionary.tsv"
get "$VUIZUR/Spanish-English%20Wiktionary%20dictionary.tsv" "Spanish-English_Wiktionary_dictionary.tsv"

# Noun genders for the Spanish lesson checks (derived from Wiktionary, CC BY-SA)
get "https://raw.githubusercontent.com/doozan/spanish_data/master/es-en.data" "es-en.data"

get "$VUIZUR/Arabic-English%20Wiktionary%20dictionary.tsv" "Arabic-English_Wiktionary_dictionary.tsv"
get "$VUIZUR/Egyptian%20Arabic-English%20Wiktionary%20dictionary.tsv" "Egyptian_Arabic-English_Wiktionary_dictionary.tsv"

echo "Sentence pairs (Tatoeba)"
get "$HELSINKI/eng-rus/test.txt" "eng-rus.txt"
get "$HELSINKI/eng-jpn/test.txt" "eng-jpn.txt"
get "https://raw.githubusercontent.com/doozan/spanish_data/master/sentences.tsv" "es_sentences.tsv"
# NOTE: this one is ara-eng, i.e. Arabic is the SOURCE column. The others are
# eng-xx and run the other way round.
get "$HELSINKI/ara-eng/test.txt" "ara-eng.txt"

# ---- Mandarin Chinese -------------------------------------------------------
# Everything lives in sources/zh/. CC-CEDICT and the Leiden word counts are not
# hosted anywhere this script can fetch directly, but the hanzipy package on
# PyPI bundles both, so the sdist is downloaded and the two files are lifted
# out of it.
echo "Mandarin Chinese"
ZH="$DEST/zh"
mkdir -p "$ZH"
if [ -s "$ZH/cedict_ts.u8" ] && [ -s "$ZH/leiden_freq_data.txt" ]; then
  echo "  have cedict_ts.u8, leiden_freq_data.txt"
else
  echo "  fetching hanzipy sdist (CC-CEDICT + Leiden counts)"
  TMP="$(mktemp -d)"
  python3 -m pip download hanzipy==1.0.4 --no-deps --no-binary :all: -d "$TMP" -q
  tar -xzf "$TMP"/hanzipy-1.0.4.tar.gz -C "$TMP"
  cp "$TMP"/hanzipy-1.0.4/hanzipy/data/cedict_ts.u8 "$ZH/cedict_ts.u8"
  cp "$TMP"/hanzipy-1.0.4/hanzipy/data/leiden_freq_data.txt "$ZH/leiden_freq_data.txt"
  rm -rf "$TMP"
fi
get "https://raw.githubusercontent.com/drkameleon/complete-hsk-vocabulary/main/complete.json" "zh/hsk_complete.json"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/zh_cn/zh_cn_50k.txt" "zh/subtitles_zh_cn_50k.txt"
# Tatoeba dev + test splits: ~47k English-Chinese pairs (Mandarin, simplified
# and traditional, plus some Cantonese/Wu that the generator filters out).
get "$HELSINKI/eng-zho/test.txt" "zh/eng-zho-test.txt"
get "${HELSINKI%/test}/dev/eng-zho/dev.txt" "zh/eng-zho-dev.txt"

du -sh "$DEST"

# ---- Korean -----------------------------------------------------------------
# Everything lives in sources/ko/.
echo "Korean"
KO="$DEST/ko"
mkdir -p "$KO"
get "$VUIZUR/Korean-English%20Wiktionary%20dictionary.tsv" "ko/wikt_ko_en.tsv"
get "https://raw.githubusercontent.com/garfieldnate/kengdic/master/kengdic.tsv" "ko/kengdic.tsv"
get "https://raw.githubusercontent.com/LEEYOONGEON85/topik-words/main/words.json" "ko/topik_words.json"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/ko/ko_50k.txt" "ko/subtitles_ko_50k.txt"
# Tatoeba dev + test splits: ~3,600 English-Korean pairs, all that is bundled.
get "$HELSINKI/eng-kor/test.txt" "ko/eng-kor-test.txt"
get "${HELSINKI%/test}/dev/eng-kor/dev.txt" "ko/eng-kor-dev.txt"

# ---- Italian ----------------------------------------------------------------
echo "Italian"
IT="$DEST/it"
mkdir -p "$IT"
get "$VUIZUR/Italian-English%20Wiktionary%20dictionary.tsv" "it/it_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/it/it_50k.txt" "it/subtitles_it_50k.txt"
# Tatoeba dev + test splits: about 480k English-Italian pairs (the dev file is ~33 MB).
get "$HELSINKI/eng-ita/test.txt" "it/eng-ita-test.txt"
get "${HELSINKI%/test}/dev/eng-ita/dev.txt" "it/eng-ita-dev.txt"

# ---- Tagalog ----------------------------------------------------------------
echo "Tagalog"
TL="$DEST/tl"
mkdir -p "$TL"
get "$VUIZUR/Tagalog-English%20Wiktionary%20dictionary.tsv" "tl/tl_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/tl/tl_full.txt" "tl/subs_tl_full.txt"
# Tatoeba dev + test splits: only ~8,600 English-Tagalog pairs exist, so the
# generator fills the remaining example sentences from tools/overrides/tl_sentences.json.
get "$HELSINKI/eng-tgl/test.txt" "tl/eng-tgl-test.txt"
get "${HELSINKI%/test}/dev/eng-tgl/dev.txt" "tl/eng-tgl-dev.txt"

# ---- Polish -----------------------------------------------------------------
echo "Polish"
PL="$DEST/pl"
mkdir -p "$PL"
get "$VUIZUR/Polish-English%20Wiktionary%20dictionary.tsv" "pl/pl_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/pl/pl_50k.txt" "pl/subtitles_pl_50k.txt"
# Tatoeba dev + test splits: about 36,700 usable English-Polish pairs after filtering.
get "$HELSINKI/eng-pol/test.txt" "pl/eng-pol-test.txt"
get "${HELSINKI%/test}/dev/eng-pol/dev.txt" "pl/eng-pol-dev.txt"
# The Polish generator also needs wordfreq and spaCy:
#   pip install wordfreq spacy && python -m spacy download pl_core_news_sm

# ---- Swahili ----------------------------------------------------------------
echo "Swahili"
SW="$DEST/sw"
mkdir -p "$SW"
get "$VUIZUR/Swahili-English%20Wiktionary%20dictionary.tsv" "sw/sw_en.tsv"
# Swahili has no subtitle frequency list. Word frequency comes from the Masakhane
# news corpus (MasakhaNEWS) and NER sentences (MasakhaNER). Both are CC BY-NC(-ND):
# the generator reads aggregate word counts only and ships no corpus text.
MK="https://raw.githubusercontent.com/masakhane-io"
get "$MK/masakhane-news/main/data/swa/train.tsv" "sw/news_train.tsv"
get "$MK/masakhane-news/main/data/swa/dev.tsv" "sw/news_dev.tsv"
get "$MK/masakhane-news/main/data/swa/test.tsv" "sw/news_test.tsv"
get "$MK/masakhane-ner/main/data/swa/train.txt" "sw/ner_train.txt"
# Tatoeba dev + test splits: only a few hundred English-Swahili pairs exist, so
# nearly all example sentences come from tools/overrides/sw_sentences.json.
get "$HELSINKI/eng-swa/test.txt" "sw/eng-swa-test.txt"
get "${HELSINKI%/test}/dev/eng-swa/dev.txt" "sw/eng-swa-dev.txt"

echo
echo "Done. Sources in $DEST"

# ---- Portuguese (Brazilian) ---------------------------------------------------
echo "Portuguese"
PT="$DEST/pt"
mkdir -p "$PT"
get "$VUIZUR/Portuguese-English%20Wiktionary%20dictionary.tsv" "pt/pt_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/pt_br/pt_br_50k.txt" "pt/subtitles_pt_br_50k.txt"
# Tatoeba dev + test splits: about 140k usable English-Portuguese pairs after filtering
# (sentences with clear European-Portuguese markers are dropped by the generator).
get "$HELSINKI/eng-por/test.txt" "pt/eng-por-test.txt"
get "${HELSINKI%/test}/dev/eng-por/dev.txt" "pt/eng-por-dev.txt"
# The Portuguese generator also needs wordfreq and spaCy:
#   pip install wordfreq spacy && python -m spacy download pt_core_news_sm

# ---- Turkish ------------------------------------------------------------------
echo "Turkish"
TR="$DEST/tr"
mkdir -p "$TR"
get "$VUIZUR/Turkish-English%20Wiktionary%20dictionary.tsv" "tr/tr_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/tr/tr_50k.txt" "tr/subtitles_tr_50k.txt"
# Tatoeba dev + test splits: about 380k usable English-Turkish pairs after filtering (the dev file is ~53 MB).
get "$HELSINKI/eng-tur/test.txt" "tr/eng-tur-test.txt"
get "${HELSINKI%/test}/dev/eng-tur/dev.txt" "tr/eng-tur-dev.txt"
# The Turkish generator needs the Zeyrek analyser (a Zemberek port) and wordfreq:
#   pip install zeyrek wordfreq

# ---- German, Persian and Hindi ------------------------------------------------
# One generator (tools/generate_deck_new.py) builds all three. Needs: pip install wordfreq
echo "German"
DE="$DEST/de"
mkdir -p "$DE"
get "$VUIZUR/German-English%20Wiktionary%20dictionary.tsv" "de/de_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/de/de_full.txt" "de/subtitles_de_full.txt"
# Noun genders (used so that every German noun card carries its article).
get "https://raw.githubusercontent.com/gambolputty/german-nouns/main/german_nouns/nouns.csv" "de/nouns.csv"
# Tatoeba dev + test splits: German is the SOURCE column (deu-eng), like Arabic above.
get "${HELSINKI}/deu-eng/test.txt" "de/deu-eng-test.txt"
get "${HELSINKI%/test}/dev/deu-eng/dev.txt" "de/deu-eng-dev.txt"

echo "Persian"
FA="$DEST/fa"
mkdir -p "$FA"
get "$VUIZUR/Persian-English%20Wiktionary%20dictionary.tsv" "fa/fa_en.tsv"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/fa/fa_full.txt" "fa/subtitles_fa_full.txt"
get "$HELSINKI/eng-fas/test.txt" "fa/eng-fas-test.txt"
get "${HELSINKI%/test}/dev/eng-fas/dev.txt" "fa/eng-fas-dev.txt"
# The Persian tail (about 2,600 of the last words) takes glosses from the Persian WordNet
# (Open Multilingual Wordnet) joined to the English Princeton WordNet 3.0. Both come from the
# NLTK data packages; the generator wants omw/fas/wn-data-fas.tab and omw/wordnet/data.*
OMW="$DEST/omw"
if [ -s "$OMW/fas/wn-data-fas.tab" ] && [ -s "$OMW/wordnet/data.noun" ]; then
  echo "  have omw/fas, omw/wordnet"
else
  echo "  fetching Persian WordNet and Princeton WordNet (NLTK data)"
  mkdir -p "$OMW"
  NLTK="https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora"
  TMP="$(mktemp -d)"
  curl -fsSL --retry 3 "$NLTK/omw-1.4.zip" -o "$TMP/omw.zip"
  curl -fsSL --retry 3 "$NLTK/wordnet.zip" -o "$TMP/wordnet.zip"
  python3 - "$TMP" "$OMW" <<'PY'
import sys, zipfile, shutil, os
tmp, omw = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(os.path.join(tmp, "omw.zip")) as z:
    z.extractall(tmp)
with zipfile.ZipFile(os.path.join(tmp, "wordnet.zip")) as z:
    z.extractall(tmp)
for src, dst in ((os.path.join(tmp, "omw-1.4", "fas"), os.path.join(omw, "fas")),
                 (os.path.join(tmp, "wordnet"), os.path.join(omw, "wordnet"))):
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)
PY
  rm -rf "$TMP"
fi

echo "Hindi"
HI="$DEST/hi"
mkdir -p "$HI"
get "$VUIZUR/Hindi-English%20Wiktionary%20dictionary.tsv" "hi/hi_en.tsv"
# Hindi frequency comes from wordfreq alone (no subtitle list is used).
get "$HELSINKI/eng-hin/test.txt" "hi/eng-hin-test.txt"
get "${HELSINKI%/test}/dev/eng-hin/dev.txt" "hi/eng-hin-dev.txt"

echo "Ukrainian"
mkdir -p "$DEST/uk"
get "$VUIZUR/Ukrainian-English%20Wiktionary%20dictionary.tsv" "uk/uk_en.tsv"
get "$HELSINKI/eng-ukr/test.txt" "uk/eng-ukr-test.txt"
get "${HELSINKI%/test}/dev/eng-ukr/dev.txt" "uk/eng-ukr-dev.txt"

echo "Thai"
mkdir -p "$DEST/th"
get "$VUIZUR/Thai-English%20Wiktionary%20dictionary.tsv" "th/th_en.tsv"
# Thai frequency comes from PyThaiNLP's bundled corpus counts (pip install pythainlp python-crfsuite).
# Tatoeba has no dev split for Thai, only the test file.
get "$HELSINKI/eng-tha/test.txt" "th/eng-tha-test.txt"

echo "Swedish and Dutch"
mkdir -p "$DEST/sv" "$DEST/nl" "$DEST/freedict" "$DEST/um"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/sv/sv_full.txt" "sv/subtitles_sv_full.txt"
get "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/nl/nl_full.txt" "nl/subtitles_nl_full.txt"
get "$HELSINKI/eng-swe/test.txt" "sv/eng-swe-test.txt"
get "${HELSINKI%/test}/dev/eng-swe/dev.txt" "sv/eng-swe-dev.txt"
get "$HELSINKI/eng-nld/test.txt" "nl/eng-nld-test.txt"
get "${HELSINKI%/test}/dev/eng-nld/dev.txt" "nl/eng-nld-dev.txt"
# FreeDict comes as Debian packages (dictd format); apt-get download needs no root.
if [ ! -s "$DEST/freedict/freedict-swe-eng.dict.dz" ]; then
  echo "  fetching FreeDict packages"
  TMP="$(mktemp -d)"
  (cd "$TMP" && apt-get download dict-freedict-swe-eng dict-freedict-eng-swe dict-freedict-nld-eng dict-freedict-eng-nld)
  for deb in "$TMP"/*.deb; do dpkg -x "$deb" "$TMP/x"; done
  cp "$TMP"/x/usr/share/dictd/* "$DEST/freedict/"
  rm -rf "$TMP"
else
  echo "  have freedict"
fi
# Swedish and Dutch WordNets plus Princeton WordNet: the same NLTK packages as the Persian tail.
OMW="$DEST/omw"
if [ -s "$OMW/swe/wn-data-swe.tab" ] && [ -s "$OMW/nld/wn-data-nld.tab" ] && [ -s "$OMW/wordnet/data.noun" ]; then
  echo "  have omw/swe, omw/nld"
else
  echo "  fetching Swedish and Dutch WordNet (NLTK data)"
  mkdir -p "$OMW"
  NLTK="https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora"
  TMP="$(mktemp -d)"
  curl -fsSL --retry 3 "$NLTK/omw-1.4.zip" -o "$TMP/omw.zip"
  curl -fsSL --retry 3 "$NLTK/wordnet.zip" -o "$TMP/wordnet.zip"
  python3 - "$TMP" "$OMW" <<'PY'
import sys, zipfile, shutil, os
tmp, omw = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(os.path.join(tmp, "omw.zip")) as z:
    z.extractall(tmp)
with zipfile.ZipFile(os.path.join(tmp, "wordnet.zip")) as z:
    z.extractall(tmp)
for src, dst in ((os.path.join(tmp, "omw-1.4", "swe"), os.path.join(omw, "swe")),
                 (os.path.join(tmp, "omw-1.4", "nld"), os.path.join(omw, "nld")),
                 (os.path.join(tmp, "wordnet"), os.path.join(omw, "wordnet"))):
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)
PY
  rm -rf "$TMP"
fi
# UniMorph inflection tables (used for part of speech only)
for l in swe nld; do
  if [ -s "$DEST/um/$l/$l" ]; then echo "  have um/$l"; else
    rm -rf "$DEST/um/$l"; git clone --depth 1 -q "https://github.com/unimorph/$l" "$DEST/um/$l"; fi
done

# ---- Pashto (tools/generate_deck_ps.py) ----
PS="$DEST/ps"
mkdir -p "$PS"
[ -s "$PS/ps_wikt.tsv" ] || curl -fsSL --retry 3 \
  "https://raw.githubusercontent.com/Vuizur/Wiktionary-Dictionaries/master/Pashto-English%20Wiktionary%20dictionary.tsv" -o "$PS/ps_wikt.tsv"
[ -s "$PS/tat_test.txt" ] || curl -fsSL --retry 3 \
  "https://raw.githubusercontent.com/Helsinki-NLP/Tatoeba-Challenge/master/data/test/eng-pus/test.txt" -o "$PS/tat_test.txt"
for r in vbharadvaja/pashtokosha Aziz0346/pushto-dictionary-notebooks frekwencja/most-common-words-multilingual; do
  d="$PS/$(basename "$r")"
  if [ -d "$d" ]; then echo "  have ps/$(basename "$r")"; else git clone --depth 1 -q "https://github.com/$r" "$d"; fi
done
