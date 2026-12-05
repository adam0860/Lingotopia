"""Vocabulary of Lingo Town: one line per concept.

    id | English | Russian | Spanish | Arabic | Japanese | Japanese reading (kana, only when the text has kanji)

Russian: an apostrophe after a vowel marks stress. Spanish nouns carry their article.
Arabic is vocalised. A line starting with '#' sets the group for the lines below it.
"""

WORDS = r"""
# place
house | дом | la casa | البَيْت | 家 | いえ
room | ко'мната | la habitación | الغُرْفَة | 部屋 | へや
living_room | гости'ная | la sala | غُرْفَة الجُلُوس | リビング |
kitchen | ку'хня | la cocina | المَطْبَخ | キッチン |
bedroom | спа'льня | el dormitorio | غُرْفَة النَّوْم | 寝室 | しんしつ
bathroom | ва'нная | el baño | الحَمَّام | お風呂 | おふろ
study | кабине'т | el estudio | غُرْفَة المَكْتَب | 書斎 | しょさい
guest_room | гостева'я комната | la habitación de invitados | غُرْفَة الضُّيُوف | 客間 | きゃくま
front_yard | двор пе'ред до'мом | el jardín delantero | الحَدِيقَة الأَمَامِيَّة | 前庭 | まえにわ
backyard | за'дний двор | el patio trasero | الحَدِيقَة الخَلْفِيَّة | 裏庭 | うらにわ
garden | сад | el jardín | الحَدِيقَة | 庭 | にわ
street | у'лица | la calle | الشَّارِع | 通り | とおり
crosswalk | пешехо'дный перехо'д | el paso de peatones | مَعْبَر المُشَاة | 横断歩道 | おうだんほどう
sidewalk | тротуа'р | la acera | الرَّصِيف | 歩道 | ほどう
store | магази'н | la tienda | المَتْجَر | お店 | おみせ
park | парк | el parque | الحَدِيقَة العَامَّة | 公園 | こうえん
pond | пруд | el estanque | البِرْكَة | 池 | いけ
street_flower | Цвето'чная у'лица | la Calle de las Flores | شَارِع الزُّهُور | 花通り | はなどおり
street_market | Ры'ночная у'лица | la Calle del Mercado | شَارِع السُّوق | 市場通り | いちばどおり
# household
door | дверь | la puerta | البَاب | ドア |
window | окно' | la ventana | النَّافِذَة | 窓 | まど
bed | крова'ть | la cama | السَّرِير | ベッド |
sofa | дива'н | el sofá | الأَرِيكَة | ソファ |
armchair | кре'сло | el sillón | الكُرْسِيّ المُرِيح | 肘掛け椅子 | ひじかけいす
table | стол | la mesa | الطَّاوِلَة | テーブル |
chair | стул | la silla | الكُرْسِيّ | 椅子 | いす
fridge | холоди'льник | la nevera | الثَّلَّاجَة | 冷蔵庫 | れいぞうこ
stove | плита' | la estufa | الفُرْن | コンロ |
sink | ра'ковина | el fregadero | المَغْسَلَة | シンク |
counter | ку'хонный стол | la encimera | سَطْح المَطْبَخ | カウンター |
toilet | туале'т | el inodoro | المِرْحَاض | トイレ |
bathtub | ва'нна | la bañera | حَوْض الاسْتِحْمَام | 浴槽 | よくそう
washbasin | умыва'льник | el lavabo | الحَوْض | 洗面台 | せんめんだい
washing_machine | стира'льная маши'на | la lavadora | الغَسَّالَة | 洗濯機 | せんたくき
tv | телеви'зор | el televisor | التِّلْفَاز | テレビ |
bookshelf | кни'жный шкаф | la estantería | خِزَانَة الكُتُب | 本棚 | ほんだな
lamp | ла'мпа | la lámpara | المِصْبَاح | ランプ |
plant | расте'ние | la planta | النَّبَات | 植物 | しょくぶつ
rug | ковёр | la alfombra | السَّجَّادَة | じゅうたん |
painting | карти'на | el cuadro | اللَّوْحَة | 絵 | え
clock | часы' | el reloj | السَّاعَة | 時計 | とけい
mirror | зе'ркало | el espejo | المِرْآة | 鏡 | かがみ
piano | пиани'но | el piano | البِيَانُو | ピアノ |
desk | пи'сьменный стол | el escritorio | المَكْتَب | 机 | つくえ
fish_tank | аква'риум | el acuario | حَوْض الأَسْمَاك | 水槽 | すいそう
mailbox | почто'вый я'щик | el buzón | صُنْدُوق البَرِيد | ポスト |
fence | забо'р | la valla | السِّيَاج | 柵 | さく
shed | сара'й | el cobertizo | السَّقِيفَة | 物置 | ものおき
doghouse | конура' | la caseta del perro | بَيْت الكَلْب | 犬小屋 | いぬごや
chicken_coop | куря'тник | el gallinero | خُنّ الدَّجَاج | 鶏小屋 | にわとりごや
bench | скамья' | el banco | المَقْعَد | ベンチ |
street_lamp | фона'рь | la farola | عَمُود الإِنَارَة | 街灯 | がいとう
sign | указа'тель | el letrero | اللَّافِتَة | 看板 | かんばん
car | маши'на | el coche | السَّيَّارَة | 車 | くるま
bicycle | велосипе'д | la bicicleta | الدَّرَّاجَة | 自転車 | じてんしゃ
tree | де'рево | el árbol | الشَّجَرَة | 木 | き
pine_tree | ёлка | el pino | الصَّنَوْبَر | 松 | まつ
bush | куст | el arbusto | الشُّجَيْرَة | 茂み | しげみ
flower | цвето'к | la flor | الزَّهْرَة | 花 | はな
rock | ка'мень | la piedra | الحَجَر | 石 | いし
leaves | ли'стья | las hojas | الأَوْرَاق | 葉っぱ | はっぱ
# garden
carrot_plant | морко'вь | las zanahorias | الجَزَر | 人参 | にんじん
tomato_plant | помидо'ры | los tomates | الطَّمَاطِم | トマト |
cabbage | капу'ста | el repollo | المَلْفُوف | キャベツ |
# food
apple | я'блоко | la manzana | التُّفَّاحَة | りんご |
bread | хлеб | el pan | الخُبْز | パン |
milk | молоко' | la leche | الحَلِيب | 牛乳 | ぎゅうにゅう
cheese | сыр | el queso | الجُبْن | チーズ |
egg | яйцо' | el huevo | البَيْضَة | 卵 | たまご
tomato | помидо'р | el tomate | الطَّمَاطِم | トマト |
banana | бана'н | el plátano | المَوْزَة | バナナ |
cake | торт | el pastel | الكَعْكَة | ケーキ |
water | вода' | el agua | المَاء | 水 | みず
orange | апельси'н | la naranja | البُرْتُقَالَة | オレンジ |
carrot | морко'вь | la zanahoria | الجَزَرَة | 人参 | にんじん
# fish
fish | ры'ба | el pez | السَّمَكَة | 魚 | さかな
carp | карп | la carpa | الشَّبُّوط | 鯉 | こい
goldfish | золота'я ры'бка | el pez dorado | السَّمَكَة الذَّهَبِيَّة | 金魚 | きんぎょ
boot | ста'рый сапо'г | la bota vieja | الحِذَاء القَدِيم | 古い長靴 | ふるいながぐつ
# animal
dog | соба'ка | el perro | الكَلْب | 犬 | いぬ
cat | ко'шка | el gato | القِطَّة | 猫 | ねこ
chicken | ку'рица | la gallina | الدَّجَاجَة | 鶏 | にわとり
duck | у'тка | el pato | البَطَّة | アヒル |
bird | пти'ца | el pájaro | العُصْفُور | 鳥 | とり
rabbit | кро'лик | el conejo | الأَرْنَب | うさぎ |
# person
grandma | ба'бушка | la abuela | الجَدَّة | おばあさん |
gardener | садо'вник | el jardinero | البُسْتَانِيّ | 庭師 | にわし
shopkeeper | продавщи'ца | la tendera | البَائِعَة | 店員 | てんいん
street_cleaner | дво'рник | el barrendero | عَامِل النَّظَافَة | 清掃員 | せいそういん
fisherman | рыба'к | el pescador | الصَّيَّاد | 漁師 | りょうし
child | ребёнок | el niño | الطِّفْل | 子ども | こども
builder | строи'тель | el constructor | البَنَّاء | 大工 | だいく
customer | покупа'тель | el cliente | الزَّبُون | お客さん | おきゃくさん
neighbor | сосе'д | el vecino | الجَار | 隣人 | りんじん
friend | друг | el amigo | الصَّدِيق | 友達 | ともだち
person | челове'к | la persona | الشَّخْص | 人 | ひと
# tool
broom | метла' | la escoba | المِكْنَسَة | ほうき |
watering_can | ле'йка | la regadera | المِرَشَّة | じょうろ |
fishing_rod | у'дочка | la caña de pescar | صِنَّارَة الصَّيْد | 釣り竿 | つりざお
bike | велосипе'д | la bicicleta | الدَّرَّاجَة | 自転車 | じてんしゃ
# thing
money | де'ньги | el dinero | المَال | お金 | おかね
price | цена' | el precio | السِّعْر | 値段 | ねだん
gift | пода'рок | el regalo | الهَدِيَّة | プレゼント |
# color
red | кра'сный | rojo | أَحْمَر | 赤 | あか
orange_color | ора'нжевый | naranja | بُرْتُقَالِيّ | オレンジ色 | オレンジいろ
yellow | жёлтый | amarillo | أَصْفَر | 黄色 | きいろ
green | зелёный | verde | أَخْضَر | 緑 | みどり
blue | си'ний | azul | أَزْرَق | 青 | あお
purple | фиоле'товый | morado | بَنَفْسَجِيّ | 紫 | むらさき
pink | ро'зовый | rosa | وَرْدِيّ | ピンク |
white | бе'лый | blanco | أَبْيَض | 白 | しろ
black | чёрный | negro | أَسْوَد | 黒 | くろ
brown | кори'чневый | marrón | بُنِّيّ | 茶色 | ちゃいろ
"""

# "the red flowers" as a noun phrase, plural, in the form that follows a verb ("water the red flowers")
FLOWER_NP = {
    "red": ("кра'сные цветы'", "las flores rojas", "الزُّهُور الحَمْرَاء", "赤い花", "あかいはな"),
    "orange": ("ора'нжевые цветы'", "las flores naranjas", "الزُّهُور البُرْتُقَالِيَّة", "オレンジ色の花", "オレンジいろのはな"),
    "yellow": ("жёлтые цветы'", "las flores amarillas", "الزُّهُور الصَّفْرَاء", "黄色い花", "きいろいはな"),
    "blue": ("си'ние цветы'", "las flores azules", "الزُّهُور الزَّرْقَاء", "青い花", "あおいはな"),
    "purple": ("фиоле'товые цветы'", "las flores moradas", "الزُّهُور البَنَفْسَجِيَّة", "紫の花", "むらさきのはな"),
    "pink": ("ро'зовые цветы'", "las flores rosas", "الزُّهُور الوَرْدِيَّة", "ピンクの花", "ピンクのはな"),
    "white": ("бе'лые цветы'", "las flores blancas", "الزُّهُور البَيْضَاء", "白い花", "しろいはな"),
}

EN_OVERRIDE = {
    "orange_color": "orange (color)", "carrot_plant": "the carrots", "tomato_plant": "the tomatoes",
    "street_flower": "Flower Street", "street_market": "Market Street", "tv": "TV", "boot": "old boot",
    "sign": "street sign", "street_lamp": "street lamp", "chicken_coop": "chicken coop",
    "child": "child", "pine_tree": "pine tree", "living_room": "living room", "guest_room": "guest room",
    "front_yard": "front yard", "fish_tank": "fish tank", "washing_machine": "washing machine",
    "fishing_rod": "fishing rod", "watering_can": "watering can", "street_cleaner": "street cleaner",
    "leaves": "leaves", "cabbage": "cabbage", "counter": "kitchen counter",
    "cafe": "café", "street_school": "School Street", "monday": "Monday", "tuesday": "Tuesday",
    "wednesday": "Wednesday", "thursday": "Thursday", "friday": "Friday", "saturday": "Saturday",
    "sunday": "Sunday", "cafe_table": "café table", "news_stand": "news stand",
}


def parse_words():
    """-> list of dicts {id, kind, en, t:{ru,es,ar,ja}, r: {ja}}"""
    out, kind = [], ""
    from content_words2 import WORDS2
    for line in (WORDS + WORDS2).strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            kind = line[1:].strip()
            continue
        f = [x.strip() for x in line.split("|")]
        assert len(f) == 6, line
        cid, ru, es, ar, ja, jr = f
        en = EN_OVERRIDE.get(cid, cid.replace("_", " "))
        out.append({"id": cid, "kind": kind, "en": en, "t": {"ru": ru, "es": es, "ar": ar, "ja": ja},
                    "r": {"ja": jr} if jr else {}})
    return out
