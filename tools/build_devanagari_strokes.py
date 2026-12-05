#!/usr/bin/env python3
"""Builds assets/writing/hi_strokes.json and assets/writing/hi_readings.json.

The Hindi (Devanagari) alphabet as centerline strokes on the 1000 x 1000 grid: the vowels, the
33 consonants, three common conjuncts (त्र ज्ञ श्र; क्ष is left out, its loops do not trace cleanly), the seven nukta consonants, the vowel signs
shown on क (का कि की ...), and the digits.

The geometry is traced, not drawn by hand, the same way as the Arabic letters: each glyph is
rendered from Noto Sans Devanagari (SIL Open Font License 1.1), thinned to a one-pixel skeleton and
the skeleton is walked into strokes. What is Devanagari-specific is the headline (shirorekha): the
long bar along the top of nearly every letter is found in the rendered glyph, taken out before the
skeleton is traced, and added back as the LAST stroke, left to right, as a hand draws it. The
letter's body is traced from its left, top first; marks that stand apart (the anusvara dot, the
nukta) come after the body and before the headline.

Needs: Pillow with libraqm (conjuncts need shaping), numpy, scipy, scikit-image, and the font:
    curl -o tools/fonts/NotoSansDevanagari-Regular.ttf \\
      https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/NotoSansDevanagari/hinted/ttf/NotoSansDevanagari-Regular.ttf
(the font is not kept in the repository; only the traced numbers are).

Usage: python3 tools/build_devanagari_strokes.py [--font PATH] [--preview DIR]
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from skimage.morphology import skeletonize

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_arabic_strokes as A  # noqa: E402  (trace, rdp, path_len and friends)

ROOT = Path(__file__).resolve().parent.parent
SIZE = 420
FONT = Path(sys.argv[sys.argv.index("--font") + 1]) if "--font" in sys.argv else ROOT / "tools" / "fonts" / "NotoSansDevanagari-Regular.ttf"

# char: (sound, what the voice says, detail)
VOWELS = [
    ("अ", "a", None, "a short a, as in about"), ("आ", "aa", None, "a long aa, as in father"),
    ("इ", "i", None, "a short i, as in sit"), ("ई", "ee", None, "a long ee, as in see"),
    ("उ", "u", None, "a short u, as in put"), ("ऊ", "oo", None, "a long oo, as in moon"),
    ("ऋ", "ri", None, "ri, used in Sanskrit words such as ऋषि"),
    ("ए", "e", None, "ay, as in say, but pure"), ("ऐ", "ai", None, "like a in cat, run into i"),
    ("ओ", "o", None, "o, as in go, but pure"), ("औ", "au", None, "like o in or, run into u"),
    ("अं", "an", None, "a with a nasal sound (anusvara, the dot)"),
    ("अः", "ah", None, "a followed by a breath, h (visarga, the two dots)"),
]
CONSONANTS = [
    ("क", "ka", "k, with no puff of air"), ("ख", "kha", "k with a strong puff of air"),
    ("ग", "ga", "hard g, as in go"), ("घ", "gha", "g with a strong puff of air"),
    ("ङ", "nga", "ng, as in sing (rare at the start of a word)"),
    ("च", "cha", "ch, as in chair, with little air"), ("छ", "chha", "ch with a strong puff of air"),
    ("ज", "ja", "j, as in jam"), ("झ", "jha", "j with a strong puff of air"),
    ("ञ", "nya", "ny, as in canyon (rare)"),
    ("ट", "ṭa", "retroflex t: the tongue tip curls back"), ("ठ", "ṭha", "retroflex t with a puff of air"),
    ("ड", "ḍa", "retroflex d: the tongue tip curls back"), ("ढ", "ḍha", "retroflex d with a puff of air"),
    ("ण", "ṇa", "retroflex n: the tongue tip curls back"),
    ("त", "ta", "dental t: the tongue touches the teeth"), ("थ", "tha", "dental t with a puff of air"),
    ("द", "da", "dental d: the tongue touches the teeth"), ("ध", "dha", "dental d with a puff of air"),
    ("न", "na", "n"),
    ("प", "pa", "p, with no puff of air"), ("फ", "pha", "p with a strong puff of air"),
    ("ब", "ba", "b"), ("भ", "bha", "b with a strong puff of air"), ("म", "ma", "m"),
    ("य", "ya", "y, as in yes"), ("र", "ra", "a tapped r"), ("ल", "la", "l"), ("व", "va", "v or w"),
    ("श", "sha", "sh, as in ship"), ("ष", "ṣa", "sh, with the tongue curled back (Sanskrit words)"),
    ("स", "sa", "s"), ("ह", "ha", "h"),
]
CONJUNCTS = [
    ("त्र", "tra", "त + र joined"),
    ("ज्ञ", "gya", "ज + ञ joined; said gya in Hindi"), ("श्र", "shra", "श + र joined"),
]
NUKTA = [
    ("क़", "qa", "a k said far back in the throat (the dot is the nukta)"),
    ("ख़", "kha", "like ch in loch (the dot is the nukta)"), ("ग़", "gha", "a gargled g (the dot is the nukta)"),
    ("ज़", "za", "z, as in zoo (the dot is the nukta)"),
    ("ड़", "ṛa", "a flapped r (the dot is the nukta)"), ("ढ़", "ṛha", "a flapped r with a puff of air"),
    ("फ़", "fa", "f, as in fan (the dot is the nukta)"),
]
SIGNS = [  # vowel signs, shown on क
    ("क", "ka", "ka: the consonant alone carries a short a"), ("का", "kaa", "ा: the long aa sign comes after the letter"),
    ("कि", "ki", "ि: the short i sign is written BEFORE the letter but said after it"),
    ("की", "kee", "ी: the long ee sign comes after the letter"),
    ("कु", "ku", "ु: the short u sign goes under the letter"), ("कू", "koo", "ू: the long oo sign goes under the letter"),
    ("के", "ke", "े: the e sign goes over the letter"), ("कै", "kai", "ै: the ai sign goes over the letter"),
    ("को", "ko", "ो: the o sign is the aa bar with the e sign over it"),
    ("कौ", "kau", "ौ: the au sign is the aa bar with the ai sign over it"),
    ("कं", "kan", "ं: the dot (anusvara) nasalises the vowel"), ("कः", "kah", "ः: the two dots (visarga) add a breath"),
    ("कृ", "kri", "ृ: the ri sign goes under the letter"),
]
DIGITS = [("०", "shunya", "शून्य", "0"), ("१", "ek", "एक", "1"), ("२", "do", "दो", "2"), ("३", "teen", "तीन", "3"),
          ("४", "chaar", "चार", "4"), ("५", "paanch", "पाँच", "5"), ("६", "chhah", "छह", "6"),
          ("७", "saat", "सात", "7"), ("८", "aath", "आठ", "8"), ("९", "nau", "नौ", "9")]


DIGITSET = {d[0] for d in DIGITS}


def render(ch, font):
    img = Image.new("L", (SIZE * 3, SIZE * 2), 0)
    ImageDraw.Draw(img).text((SIZE // 2, int(SIZE * 1.3)), ch, font=font, fill=255, anchor="ls",
                             features=["-kern"])
    a = np.array(img) > 128
    ys, xs = np.where(a)
    if len(xs) == 0:
        return None
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def find_headline(a, frac=0.42):
    """The shirorekha: rows where one horizontal run covers most of the glyph's width.
    Returns (row_from, row_to, x0, x1) or None (digits and a few signs have none)."""
    h, w = a.shape
    rows = []
    best = (0, 0)
    for y in range(min(h, int(h * 0.42))):
        row = a[y]
        run = best_run = start = 0
        bs = 0
        for x in range(w):
            if row[x]:
                if run == 0:
                    start = x
                run += 1
                if run > best_run:
                    best_run, bs = run, start
            else:
                run = 0
        if best_run >= frac * w:
            rows.append((y, bs, bs + best_run))
    if not rows:
        return None
    # keep the first contiguous block (an anusvara dot above must not be taken for it)
    block = [rows[0]]
    for r in rows[1:]:
        if r[0] == block[-1][0] + 1:
            block.append(r)
        else:
            break
    if len(block) < 4:
        return None
    return block[0][0], block[-1][0], min(r[1] for r in block), max(r[2] for r in block)


def glyph_strokes(ch, font, headline=True):
    a = render(ch, font)
    if a is None:
        return None, None
    hl = find_headline(a) if headline else None
    body_mask = a.copy()
    if hl:
        y0, y1, hx0, hx1 = hl
        body_mask[y0:y1 + 1, :] = False
    lab, n = ndimage.label(body_mask, structure=np.ones((3, 3)))
    comps = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < 40:
            continue
        comps.append((i, len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
    if not comps:
        return None, None
    big = max(c[1] for c in comps)
    body, dots = [], []
    for c in comps:
        i, area, x0, x1, y0_, y1_ = c
        if (len(comps) > 1 and (x1 - x0) < 60 and (y1_ - y0_) < 60
                and area >= 0.55 * (x1 - x0 + 1) * (y1_ - y0_ + 1)):  # a filled blob, not a curl
            dots.append(((x0 + x1) / 2, (y0_ + y1_) / 2))
        else:
            body.append(c)
    strokes = []
    for c in sorted(body, key=lambda c: c[2]):  # left-most piece first
        i, _, x0, x1, y0_, y1_ = c
        sk = skeletonize(ndimage.gaussian_filter((lab == i).astype(float), 2.0) > 0.5)
        spur = max(9, 0.055 * max(x1 - x0, y1_ - y0_))
        for s in A.trace(sk, min_spur=spur, ltr=True):
            strokes.append(A.rdp(s, 4.0))
    h, w = a.shape
    s = min(700 / max(w, 1), 700 / max(h, 1), 1.9)
    ox, oy = (1000 - w * s) / 2, (1000 - h * s) / 2

    def g(p):
        return (ox + p[0] * s, oy + p[1] * s)

    out = []
    yc = None
    if hl:
        y0, y1, hx0, hx1 = hl
        yc = (y0 + y1) / 2
    for st in strokes:
        if len(st) < 2:
            continue
        pts = list(st)
        if yc is not None:  # a stem that stopped at the headline's lower edge goes up to its centre line
            for k in (0, -1):
                if pts[k][1] <= y1 + 12:
                    pts[k] = (pts[k][0], yc)
        out.append([g(p) for p in pts])
    out = [b for i, b in enumerate(out) if i == 0 or A.path_len(b) > 30]

    def stem(b):  # a near-vertical stroke in the right part of the letter: drawn after the rest of the body
        xs = [p[0] for p in b]
        ys = [p[1] for p in b]
        return (max(ys) - min(ys) > 2.2 * (max(xs) - min(xs) + 1) and min(xs) > 1000 * 0.5 and len(b) <= 3)
    out = [b for b in out if not stem(b)] + [b for b in out if stem(b)]
    for d in sorted(dots, key=lambda p: (p[1] < (h * 0.5) and 0 or 1, p[0])):
        x, y = g(d)
        out.append([(x, y), (x + 8, y + 6)])
    if hl:
        y0, y1, hx0, hx1 = hl
        out.append([g((hx0, yc)), g((hx1, yc))])
    return out, a


def flat(strokes):
    return [[int(round(v)) for p in s for v in p] for s in strokes]


def main():
    preview = Path(sys.argv[sys.argv.index("--preview") + 1]) if "--preview" in sys.argv else None
    if not FONT.exists():
        sys.exit("Font not found: %s (see the docstring for where to get it)" % FONT)
    font = ImageFont.truetype(str(FONT), SIZE, layout_engine=ImageFont.Layout.RAQM)
    chars, readings, shapes = {}, {}, {}
    todo = []
    for ch, snd, say, detail in VOWELS:
        todo.append((ch, snd, say or ch, [detail, "vowel"]))
    for ch, snd, detail in CONSONANTS:
        todo.append((ch, snd, ch, [detail, "consonant"]))
    for ch, snd, detail in CONJUNCTS:
        todo.append((ch, snd, ch, [detail, "conjunct: two consonants written as one"]))
    for ch, snd, detail in NUKTA:
        todo.append((ch, snd, ch, [detail, "consonant with a dot (nukta), used for sounds borrowed from Persian, Arabic and English"]))
    for ch, snd, detail in SIGNS:
        todo.append((ch, snd, ch, [detail, "क with a vowel sign"]))
    for ch, snd, say, num in DIGITS:
        todo.append((ch, snd, say, ["the digit %s" % num, "Devanagari numeral"]))
    for ch, snd, say, detail in todo:
        st, a = glyph_strokes(ch, font, headline=ch not in DIGITSET)
        if st is None:
            print("no glyph", ch)
            continue
        chars[ch] = flat(st)
        shapes[ch] = a
        readings[ch] = {"r": [snd], "says": [say], "say": say, "m": [x for x in detail if x]}
    out = ROOT / "assets" / "writing"
    (out / "hi_strokes.json").write_text(json.dumps(
        {"v": 1, "src": "Traced from Noto Sans Devanagari (SIL OFL 1.1) glyph skeletons; headline last; stroke "
                        "order set by Lingotopia", "chars": chars}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    (out / "hi_readings.json").write_text(json.dumps(
        {"v": 1, "src": "Approximate English sounds for the Devanagari letters", "chars": readings},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("glyphs", len(chars), "KB", (out / "hi_strokes.json").stat().st_size // 1024)

    if preview:
        preview.mkdir(parents=True, exist_ok=True)
        lst = list(chars)
        cell, cols = 200, 10
        rows = (len(lst) + cols - 1) // cols
        img = Image.new("RGB", (cols * cell, rows * cell), "white")
        d = ImageDraw.Draw(img)
        k = (cell - 4) / 1000
        for n, ch in enumerate(lst):
            ox, oy = (n % cols) * cell, (n // cols) * cell
            d.rectangle([ox + 2, oy + 2, ox + cell - 2, oy + cell - 2], outline="#ccc")
            gl = shapes[ch]
            h, w = gl.shape
            sc = min(700 / max(w, 1), 700 / max(h, 1), 1.9)
            gx, gy = (1000 - w * sc) / 2, (1000 - h * sc) / 2
            mask = Image.fromarray((gl * 255).astype("uint8")).resize(
                (max(1, int(w * sc * k)), max(1, int(h * sc * k))))
            img.paste(Image.new("RGB", mask.size, "#dddddd"), (int(ox + 2 + gx * k), int(oy + 2 + gy * k)), mask)
            for i, s in enumerate(chars[ch]):
                pts = [(ox + 2 + s[j] * k, oy + 2 + s[j + 1] * k) for j in range(0, len(s), 2)]
                col = ["#c0392b", "#2471a3", "#1e8449", "#b7950b", "#7d3c98"][i % 5]
                if len(pts) > 1:
                    d.line(pts, fill=col, width=2)
                d.ellipse([pts[0][0] - 4, pts[0][1] - 4, pts[0][0] + 4, pts[0][1] + 4], fill=col)
        img.save(preview / "hi.png")


if __name__ == "__main__":
    main()
