"""What things cost, what work pays, what can be bought. One source for the game and its checks."""

# id, concept, price, icon sprite
GROCERIES = [
    ("apple", 3, "i_apple"), ("bread", 5, "i_bread"), ("milk", 6, "i_milk"), ("cheese", 9, "i_cheese"),
    ("egg", 4, "i_egg"), ("tomato", 3, "i_tomato"), ("banana", 4, "i_banana"), ("cake", 15, "i_cake"),
    ("water", 2, "i_water"), ("orange", 3, "i_orange"), ("carrot", 2, "i_carrot"),
]
# what a customer may ask for in whole numbers (count nouns); the rest are asked for once
COUNTABLE = ["apple", "orange", "tomato", "banana", "egg", "carrot", "cake"]

TOOLS = [("broom", 60, "i_broom"), ("watering_can", 80, "i_can"), ("fishing_rod", 120, "i_rod"), ("bike", 250, "i_bike")]

# what the fisherman's catches sell for
FISH = [("carp", 12, "i_carp"), ("fish", 18, "i_trout"), ("goldfish", 8, "i_goldfish"), ("boot", 1, "i_boot")]

# furniture: id, concept, price, slot category, sprite, solid?
FURNITURE = [
    ("armchair", 90, "floor", "f_armchair", True),
    ("lamp", 60, "floor", "f_lamp", True),
    ("plant", 40, "floor", "f_plant", True),
    ("tv", 220, "floor", "f_tv", True),
    ("bookshelf", 150, "floor", "f_bookshelf", True),
    ("fish_tank", 180, "floor", "f_tank", True),
    ("rug", 50, "floor", "f_rug", False),
    ("piano", 420, "wide", "f_piano", True),
    ("desk", 160, "wide", "f_desk", True),
    ("sofa", 200, "wide", "f_sofa2", True),
    ("painting", 70, "wall", "f_painting", False),
    ("clock", 55, "wall", "f_clock", False),
    ("mirror", 65, "wall", "f_mirror", False),
]

HOUSE_PRICES = {2: 600, 3: 950}

PAY = {"sweep": 6, "water": 10, "order": 12, "tip": 3, "quiz": 2, "cup": 3, "do": 2}
SELL_BACK = 0.5  # unused groceries are not bought back

def all_prices():
    s = set()
    for t in (GROCERIES, TOOLS, FISH):
        s.update(x[1] for x in t)
    s.update(x[1] for x in FURNITURE)
    s.update(HOUSE_PRICES.values())
    s.update(PAY.values())
    return s

def number_set():
    s = set(range(0, 21)) | set(range(30, 101, 10)) | all_prices()
    # a couple of extras: totals shown on the shop counter and rewards
    s |= {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 25, 36}
    return sorted(s)
