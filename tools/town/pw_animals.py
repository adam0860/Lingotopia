"""Animal words for the zoo, the wildlife park and the farm.

Line:  id | Russian | Russian accusative | Spanish | Arabic | Japanese | reading
The accusative is what "I am feeding ..." needs (animate nouns: the genitive for masculines).  A blank
accusative means "the same as the dictionary form".  Spanish carries the article; the personal "a" is
added when the place sentences are built.  Animals that already exist as words elsewhere (horse, cow, sheep,
pig, frog, butterfly, fish, dog, cat ...) are not repeated here; their accusatives are in EXISTING_ACC.
"""

ANIMAL_TEXT = r"""
lion | лев | льва' | el león | الأَسَد | ライオン |
tiger | тигр | ти'гра | el tigre | النَّمِر | トラ |
leopard | леопа'рд | леопа'рда | el leopardo | النَّمِر المُرَقَّط | ヒョウ |
cheetah | гепа'рд | гепа'рда | el guepardo | الفَهْد | チーター |
elephant | слон | слона' | el elefante | الفِيل | ゾウ |
giraffe | жира'ф | жира'фа | la jirafa | الزَّرَافَة | キリン |
zebra | зе'бра | зе'бру | la cebra | الحِمَار الوَحْشِيّ | シマウマ |
hippo | бегемо'т | бегемо'та | el hipopótamo | فَرَس النَّهْر | カバ |
rhino | носоро'г | носоро'га | el rinoceronte | وَحِيد القَرْن | サイ |
monkey | обезья'на | обезья'ну | el mono | القِرْد | サル |
gorilla | гори'лла | гори'ллу | el gorila | الغُورِيلَّا | ゴリラ |
panda | па'нда | па'нду | el panda | الباندا | パンダ |
polar_bear | бе'лый медве'дь | бе'лого медве'дя | el oso polar | الدُّبّ القُطْبِيّ | シロクマ |
bear | медве'дь | медве'дя | el oso | الدُّبّ | クマ |
bear_cub | медвежо'нок | медвежонка' | el osezno | شِبْل الدُّبّ | 子グマ | こグマ
kangaroo | кенгуру' | | el canguro | الكَنْغَر | カンガルー |
koala | коа'ла | | el koala | الكُوَالَا | コアラ |
camel | верблю'д | верблю'да | el camello | الجَمَل | ラクダ |
llama | ла'ма | ла'му | la llama | اللَّامَا | ラマ |
meerkat | сурика'т | сурика'та | el suricata | السُّورِيكَات | ミーアキャット |
wolf | волк | волка' | el lobo | الذِّئْب | オオカミ |
fox | лиса' | лису' | el zorro | الثَّعْلَب | キツネ |
bison | бизо'н | бизо'на | el bisonte | البِيسُون | バイソン |
antelope | антило'па | антило'пу | el antílope | الظَّبْي | アンテロープ |
otter | вы'дра | вы'дру | la nutria | القُضَاعَة | カワウソ |
red_panda | кра'сная па'нда | кра'сную па'нду | el panda rojo | الباندا الحَمْرَاء | レッサーパンダ |
sloth | лени'вец | лени'вца | el perezoso | الكَسْلَان | ナマケモノ |
moose | лось | ло'ся | el alce | المُوظ | ヘラジカ |
elk | вапити' | | el wapití | الأَيِّل الأَمْرِيكِيّ | ワピチ |
boar | каба'н | каба'на | el jabalí | الخِنْزِير البَرِّيّ | イノシシ |
hare | за'яц | за'йца | la liebre | الأَرْنَب البَرِّيّ | ノウサギ |
badger | барсу'к | барсука' | el tejón | الغَرِير | アナグマ |
beaver | бобр | бобра' | el castor | القُنْدُس | ビーバー |
raccoon | ено'т | ено'та | el mapache | الرَّاكُون | アライグマ |
lynx | рысь | ры'сь | el lince | الوَشَق | オオヤマネコ |
mountain_goat | горный козёл | го'рного козла' | la cabra montesa | تَيْس الجَبَل | シロイワヤギ |
mouse | мышь | мышь | el ratón | الفَأْر | ネズミ |
skunk | ску'нс | ску'нса | la mofeta | الظَّرِبَان | スカンク |
goat | коза' | козу' | la cabra | الماعِز | ヤギ |
donkey | осёл | осла' | el burro | الحِمَار | ロバ |
penguin | пингви'н | пингви'на | el pingüino | البَطْرِيق | ペンギン |
owl | сова' | сову' | el búho | البُومَة | フクロウ |
flamingo | флами'нго | | el flamenco | الفَلَامِينْغُو | フラミンゴ |
ostrich | стра'ус | стра'уса | el avestruz | النَّعَامَة | ダチョウ |
peacock | павли'н | павли'на | el pavo real | الطَّاوُوس | クジャク |
parrot | попуга'й | попуга'я | el loro | البَبَّغَاء | オウム |
eagle | орёл | орла' | el águila | النَّسْر | ワシ |
swan | ле'бедь | ле'бедя | el cisne | التَّمّ | ハクチョウ |
heron | ца'пля | ца'плю | la garza | مَالِك الحَزِين | サギ |
woodpecker | дя'тел | дя'тла | el pájaro carpintero | نَقَّار الخَشَب | キツツキ |
crow | воро'на | воро'ну | el cuervo | الغُرَاب | カラス |
goose | гусь | гуся' | el ganso | الإِوَزَّة | ガチョウ |
turkey | инде'йка | инде'йку | el pavo | الدِّيك الرُّومِيّ | シチメンチョウ |
seagull | ча'йка | ча'йку | la gaviota | النَّوْرَس | カモメ |
rooster | пету'х | петуха' | el gallo | الدِّيك | オンドリ |
crocodile | крокоди'л | крокоди'ла | el cocodrilo | التِّمْسَاح | ワニ |
snake | змея' | змею' | la serpiente | الثُّعْبَان | ヘビ |
python | пито'н | пито'на | la pitón | الأَصَلَة | ニシキヘビ |
turtle | черепа'ха | черепа'ху | la tortuga | السُّلَحْفَاة | カメ |
tortoise | суху'тная черепа'ха | суху'тную черепа'ху | la tortuga terrestre | السُّلَحْفَاة البَرِّيَّة | リクガメ |
lizard | я'щерица | я'щерицу | el lagarto | السَّحْلِيَّة | トカゲ |
seal | тюле'нь | тюле'ня | la foca | الفُقْمَة | アザラシ |
sea_lion | морско'й лев | морско'го льва' | el león marino | أَسَد البَحْر | アシカ |
trout | форе'ль | форе'ль | la trucha | سَمَك التَّرُوت | マス |
shark | а'кула | а'кулу | el tiburón | القِرْش | サメ |
whale | кит | кита' | la ballena | الحُوت | クジラ |
dolphin | дельфи'н | дельфи'на | el delfín | الدُّلْفِين | イルカ |
jellyfish | меду'за | меду'зу | la medusa | قَنْدِيل البَحْر | クラゲ |
octopus | осьмино'г | осьминога' | el pulpo | الأُخْطُبُوط | タコ |
starfish | морска'я звезда' | морску'ю звезду' | la estrella de mar | نَجْمَة البَحْر | ヒトデ |
crab | краб | кра'ба | el cangrejo | السَّرَطَان | カニ |
bee | пчела' | пчелу' | la abeja | النَّحْلَة | ミツバチ |
ladybug | бо'жья коро'вка | бо'жью коро'вку | la mariquita | الدُّعْسُوقَة | テントウムシ |
spider | пау'к | паука' | la araña | العَنْكَبُوت | クモ |
snail | ули'тка | ули'тку | el caracol | الحَلَزُون | カタツムリ |
hedgehog | ёж | ежа' | el erizo | القُنْفُذ | ハリネズミ |
bat | лету'чая мышь | лету'чую мышь | el murciélago | الخُفَّاش | コウモリ |
"""

# accusatives of the animals that are words elsewhere (for the place sentences)
EXISTING_ACC = {
    "dog": "соба'ку", "cat": "ко'шку", "rabbit": "кро'лика", "chicken": "ку'рицу", "duck": "у'тку", "bird": "пти'цу",
    "deer": "оле'ня", "squirrel": "бе'лку", "horse": "ло'шадь", "cow": "коро'ву", "sheep": "овцу'", "pig": "свинью'",
    "frog": "лягу'шку", "butterfly": "ба'бочку", "fish": "ры'бу",
}

# every animal that has art and a word, with where it lives in the game
# (the order is the order they are placed in the zoo and the park)
ZOO = ["lion", "tiger", "leopard", "cheetah", "elephant", "giraffe", "zebra", "hippo", "rhino", "monkey", "gorilla",
       "panda", "polar_bear", "bear", "kangaroo", "koala", "camel", "llama", "meerkat", "wolf", "red_panda", "sloth",
       "penguin", "flamingo", "ostrich", "peacock", "parrot", "owl", "crocodile", "python", "tortoise", "lizard",
       "seal", "sea_lion", "otter", "bison", "antelope"]
WILD = ["bear", "bear_cub", "moose", "elk", "boar", "hare", "badger", "beaver", "raccoon", "lynx", "mountain_goat",
        "mouse", "skunk", "fox", "wolf", "hedgehog", "bat", "deer", "squirrel", "rabbit", "eagle", "swan", "heron",
        "woodpecker", "crow", "goose", "seagull", "owl", "turtle", "snake", "frog", "butterfly", "bee", "ladybug",
        "spider", "snail", "trout", "otter"]
FARM = ["cow", "pig", "sheep", "horse", "goat", "donkey", "rooster", "turkey", "goose", "chicken", "duck", "dog", "cat"]
SEA = ["shark", "whale", "dolphin", "jellyfish", "octopus", "starfish", "crab", "trout", "turtle", "seal", "sea_lion",
       "fish", "penguin"]
