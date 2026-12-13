"""16 x 16 pictures of the restaurant dishes: a dozen shapes in different colours.  icons() -> {"i_<dish>": Img}."""
from pix import Img, shade

OUT = "#2b2230"
PLATE, PLATE_D = "#f4f4f8", "#c8ccd6"


def _plate(t):
    t.ellipse(8, 10, 7.5, 4, PLATE)
    t.ellipse(8, 10, 5.5, 2.8, shade(PLATE, 0.93))
    t.hline(2, 13, 12, PLATE_D)


def pile(c, c2):          # pasta, rice, mash
    t = Img(16, 16); _plate(t)
    t.ellipse(8, 8, 5, 3.5, c)
    for (x, y) in ((5, 7), (8, 6), (10, 8), (7, 9)):
        t.px(x, y, shade(c, 1.25))
    t.ellipse(8, 6, 2, 1.5, c2)
    return t.outline(OUT)


def bowl(c, c2):          # soup, curry, stew
    t = Img(16, 16)
    t.ellipse(8, 8, 7, 6, "#e8e8ee")
    t.rect(1, 5, 14, 3, "#e8e8ee")
    t.ellipse(8, 6, 6, 2.5, c)
    t.hline(3, 6, 10, shade(c, 1.2)); t.px(6, 7, c2); t.px(10, 6, c2); t.px(8, 7, c2)
    t.rect(4, 12, 8, 2, "#c8ccd6")
    t.px(6, 2, "#ffffff"); t.px(7, 1, "#ffffff"); t.px(9, 2, "#ffffff")
    return t.outline(OUT)


def meat(c, c2):          # steak, chicken, ribs
    t = Img(16, 16); _plate(t)
    t.ellipse(8, 8, 5.5, 3.5, c)
    t.ellipse(7, 7, 3, 1.8, shade(c, 1.2))
    for x in (5, 8, 11):
        t.line(x, 6, x + 1, 10, c2)
    t.px(11, 7, "#e8e0c0")
    return t.outline(OUT)


def stack(c, c2):         # pancakes, waffles, toast
    t = Img(16, 16); _plate(t)
    for i, y in enumerate((9, 7, 5)):
        t.ellipse(8, y, 5.5, 2.2, c if i % 2 == 0 else shade(c, 0.9))
        t.hline(3, y + 1, 10, shade(c, 0.75))
    t.rect(7, 3, 3, 2, "#f2e6a0"); t.px(8, 2, c2); t.px(10, 4, c2)
    return t.outline(OUT)


def slice_(c, c2):        # pie, tart, quiche, cake
    t = Img(16, 16); _plate(t)
    for k in range(8):
        t.hline(3 + k // 2, 4 + k, 10 - k, c)
    t.hline(3, 11, 10, shade(c, 0.75))
    t.hline(4, 6, 8, c2); t.hline(5, 8, 6, c2)
    return t.outline(OUT)


def loaf(c, c2):          # baguette, naan, garlic bread
    t = Img(16, 16)
    t.shadow(8, 13, 6, 1.5)
    t.ellipse(8, 8, 7, 3.2, c)
    for x in (4, 7, 10):
        t.line(x, 5, x + 2, 10, c2)
    t.hline(3, 6, 6, shade(c, 1.3))
    return t.outline(OUT)


def glass(c, c2):         # lassi, juice, lemonade
    t = Img(16, 16)
    t.rect(4, 3, 8, 11, "#dff1fa")
    t.rect(5, 6, 6, 7, c)
    t.hline(5, 6, 6, shade(c, 1.3))
    t.rect(10, 1, 1, 6, c2) if c2 else None
    t.vline(4, 3, 11, "#f4fbff")
    return t.outline(OUT)


def cup(c, c2):           # hot drinks
    t = Img(16, 16)
    t.rect(3, 6, 9, 7, "#f4f4f8"); t.hline(3, 12, 9, PLATE_D)
    t.rect(4, 6, 7, 2, c)
    t.rect(12, 7, 2, 4, "#f4f4f8"); t.px(13, 8, OUT) if False else None
    t.hline(1, 13, 14, "#c8ccd6")
    t.px(6, 3, "#ffffff"); t.px(7, 2, "#ffffff"); t.px(9, 3, "#ffffff")
    if c2:
        t.px(7, 6, c2); t.px(8, 6, c2)
    return t.outline(OUT)


def fishy(c, c2):         # grilled fish
    t = Img(16, 16); _plate(t)
    t.ellipse(7, 8, 5, 2.6, c)
    t.rect(11, 6, 3, 4, c)
    t.vline(5, 6, 4, c2); t.vline(8, 6, 4, c2)
    t.px(4, 7, "#2b2230")
    t.ellipse(13, 11, 1.5, 1, "#f2e060")
    return t.outline(OUT)


def shell(c, c2):         # shrimp, lobster, crab
    t = Img(16, 16); _plate(t)
    for k in range(6):
        t.ellipse(4 + k * 1.6, 7 + (k % 2), 2.3, 2, c)
    t.line(12, 5, 14, 3, c2); t.line(12, 7, 15, 6, c2)
    t.px(3, 6, "#2b2230")
    t.px(5, 10, c2); t.px(8, 11, c2)
    return t.outline(OUT)


def egg(c, c2):           # omelet, eggs
    t = Img(16, 16); _plate(t)
    t.ellipse(8, 8, 5.5, 3, c)
    t.ellipse(7, 7, 2.5, 1.5, c2)
    t.px(11, 9, shade(c, 0.8))
    return t.outline(OUT)


def heap(c, c2):          # fries, rings, hash browns, nuggets
    t = Img(16, 16)
    t.rect(4, 8, 8, 6, c2); t.hline(4, 8, 8, shade(c2, 1.2))
    for (x, y, h) in ((4, 3, 6), (6, 2, 7), (8, 4, 5), (10, 3, 6), (5, 5, 4), (9, 6, 3)):
        t.rect(x, y, 2, h, c)
    return t.outline(OUT)


def dome(c, c2):          # desserts in a dish: tiramisu, brulee, gelato
    t = Img(16, 16)
    t.rect(3, 9, 10, 4, "#e8e8ee"); t.hline(3, 12, 10, PLATE_D)
    t.ellipse(8, 8, 5.5, 4, c)
    t.hline(4, 5, 7, shade(c, 1.25))
    t.px(8, 2, c2); t.px(8, 3, c2)
    t.px(6, 6, c2); t.px(10, 7, c2)
    return t.outline(OUT)


def roll(c, c2):          # crepe, samosa, croque, quiche wedge
    t = Img(16, 16); _plate(t)
    t.ellipse(8, 8, 5.5, 2.8, c)
    t.line(4, 7, 12, 9, c2); t.line(4, 9, 12, 7, c2) if False else None
    t.hline(4, 8, 8, shade(c, 1.2))
    t.px(10, 6, c2); t.px(6, 6, c2)
    return t.outline(OUT)


def tri(c, c2):           # samosa
    t = Img(16, 16); _plate(t)
    for k in range(7):
        t.hline(8 - k, 4 + k, 2 * k + 1, c)
    t.vline(8, 5, 5, c2)
    t.hline(2, 10, 12, shade(c, 0.8))
    return t.outline(OUT)


SHAPES = {"pile": pile, "bowl": bowl, "meat": meat, "stack": stack, "slice": slice_, "loaf": loaf, "glass": glass,
          "cup": cup, "fish": fishy, "shell": shell, "egg": egg, "heap": heap, "dome": dome, "roll": roll, "tri": tri}

# dish -> (shape, colour, accent)
DISHES = {
    "soup": ("bowl", "#d89a3a", "#f2d890"), "rice": ("pile", "#f4f4f0", "#e0d8c0"),
    "meat": ("meat", "#b5612a", "#6a3a1a"), "potato": ("dome", "#c9a060", "#f4ecc0"),
    "sandwich": ("stack", "#e8c880", "#6aa83a"),
    "spaghetti": ("pile", "#f2c860", "#d8483f"), "risotto": ("pile", "#f4e6a0", "#6aa83a"),
    "ravioli": ("pile", "#f4d890", "#d8483f"), "bruschetta": ("loaf", "#d9a860", "#d8483f"),
    "gelato": ("dome", "#f8d8e8", "#8a5a3a"), "cappuccino": ("cup", "#e8d8c0", "#8a5a3a"),
    "steak": ("meat", "#a8503a", "#5a2a1a"), "ribs": ("meat", "#b5612a", "#6a3a1a"),
    "grilled_chicken": ("meat", "#d9a040", "#8a5a1a"), "mashed_potatoes": ("pile", "#f4ecc0", "#f2c230"),
    "baked_potato": ("dome", "#c9a060", "#f4ecc0"), "onion_rings": ("heap", "#e0a840", "#f4f4f8"),
    "apple_pie": ("slice", "#d9a050", "#e8d890"),
    "onion_soup": ("bowl", "#b8782a", "#f2d890"), "quiche": ("slice", "#f2d080", "#6aa83a"),
    "crepe": ("roll", "#f0d8a0", "#d8483f"), "ratatouille": ("pile", "#d8643a", "#6aa83a"),
    "baguette": ("loaf", "#d9a860", "#a8782a"), "croque_monsieur": ("slice", "#e8c070", "#f2e6a0"),
    "creme_brulee": ("dome", "#f0d070", "#a8782a"), "hot_chocolate": ("cup", "#6a3a22", "#f4f4f8"),
    "curry": ("bowl", "#e08a2a", "#6aa83a"), "naan": ("loaf", "#f0d8a0", "#c9a060"),
    "samosa": ("tri", "#d9a040", "#8a5a1a"), "biryani": ("pile", "#f2c860", "#c0392b"),
    "tandoori_chicken": ("meat", "#d8503a", "#8a2a1a"), "dal": ("bowl", "#e8b040", "#8a5a1a"),
    "lassi": ("glass", "#f6ecc0", "#e8433f"), "chai": ("cup", "#c9966a", "#f4f4f8"),
    "grilled_fish": ("fish", "#c9a070", "#8a5a2a"), "shrimp": ("shell", "#f08a6a", "#d8483f"),
    "lobster": ("shell", "#d8483f", "#a02a22"), "calamari": ("heap", "#e8b858", "#f4f4f8"),
    "oysters": ("shell", "#c8ccd6", "#8a929c"), "fish_and_chips": ("fish", "#e8b858", "#f2c230"),
    "clam_chowder": ("bowl", "#f4ecd8", "#c9a060"),
    "pancakes": ("stack", "#e8b060", "#d8483f"), "waffles": ("stack", "#e0a850", "#f2c230"),
    "omelet": ("egg", "#f2d060", "#f6e8a0"), "scrambled_eggs": ("egg", "#f6e070", "#f4f0c0"),
    "toast": ("stack", "#d9a860", "#f2e6a0"), "cereal": ("bowl", "#f4ecd8", "#c9843a"),
    "french_toast": ("stack", "#d8903a", "#e8433f"), "hash_browns": ("heap", "#d9a850", "#8a5a1a"),
    "oatmeal": ("bowl", "#e8d8b8", "#8a5a3a"),
}


def icons():
    return {"i_" + k: SHAPES[v[0]](v[1], v[2]) for k, v in DISHES.items()}


if __name__ == "__main__":
    import preview
    preview.sheet(icons(), cols=12, scale=5).save("/tmp/dishes.png")
    print(len(DISHES))
