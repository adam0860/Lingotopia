"""The six restaurants of the Avenue (and the base's mess hall): menus and prices.
Same line format as mall_items.SHOP_TEXT:   id | ru | es | ar | ja | ja reading | Russian accusative | price
"=id | price" sells a word that exists already."""

DINING_TEXT = r"""
# shop trattoria meal
spaghetti | спаге'тти | los espaguetis | السْبَاغِيتِي | スパゲッティ | | | 11
=lasagna | 13
risotto | ризо'тто | el risotto | الرِّيزُوتُو | リゾット | | | 14
ravioli | равио'ли | los raviolis | الرَّافْيُولِي | ラビオリ | | | 12
bruschetta | бруске'тта | la bruschetta | البْرُوسْكِيتَا | ブルスケッタ | | бруске'тту | 7
=garlic_bread | 5
=salad | 6
=tiramisu | 7
gelato | джела'то | el helado italiano | الجِيلَاتِي | ジェラート | | | 5
cappuccino | капучи'но | el capuchino | الكَابُتْشِينُو | カプチーノ | | | 4
# shop steakhouse meal
steak | стейк | el filete | السْتِيك | ステーキ | | | 24
ribs | рёбрышки | las costillas | الأَضْلَاع المَشْوِيَّة | スペアリブ | | | 19
grilled_chicken | ку'рица-гриль | el pollo a la parrilla | الدَّجَاج المَشْوِيّ | グリルチキン | | ку'рицу-гриль | 16
mashed_potatoes | картофе'льное пюре' | el puré de patatas | هَرِيس البَطَاطِس | マッシュポテト | | | 6
baked_potato | запечённая карто'шка | la patata asada | البَطَاطِس المَشْوِيَّة | ベイクドポテト | | запечённую карто'шку | 6
onion_rings | лу'ковые кольца' | los aros de cebolla | حَلَقَات البَصَل | オニオンリング | | | 6
apple_pie | я'блочный пиро'г | la tarta de manzana | فَطِيرَة التُّفَّاح | アップルパイ | | | 7
=lemonade | 4
=coffee | 4
# shop bistro meal
onion_soup | лу'ковый суп | la sopa de cebolla | شُورْبَة البَصَل | オニオンスープ | | | 8
quiche | киш | el quiche | الكِيش | キッシュ | | | 9
crepe | креп | la crepe | الكْرِيب | クレープ | | | 7
ratatouille | ратату'й | el ratatouille | الرَّاتَاتُوي | ラタトゥイユ | | | 12
baguette | баге'т | la baguette | البَاجِيت | バゲット | | | 3
croque_monsieur | крок-мсье' | el croque monsieur | كْرُوك مُوسْيُو | クロックムッシュ | | | 10
creme_brulee | крем-брюле' | la crème brûlée | كْرِيم بْرُولِيه | クレームブリュレ | | | 8
hot_chocolate | горя'чий шокола'д | el chocolate caliente | الشُّوكُولَاتَة السَّاخِنَة | ホットチョコレート | | | 5
=croissant | 4
# shop curry meal
curry | ка'рри | el curry | الكَارِي | カレー | | | 12
naan | нан | el naan | النَّان | ナン | | | 3
samosa | самоса' | la samosa | السَّمُوسَة | サモサ | | | 5
biryani | бирья'ни | el biryani | البِرْيَانِي | ビリヤニ | | | 14
tandoori_chicken | ку'рица танду'ри | el pollo tandoori | دَجَاج التَّنْدُوري | タンドリーチキン | | ку'рицу танду'ри | 15
dal | дал | el dal | الدَّال | ダル | | | 8
lassi | ля'сси | el lassi | اللَّسِّي | ラッシー | | | 4
chai | ма'сала-чай | el té chai | شَاي المَسَالَا | チャイ | | | 3
=rice | 3
# shop seafood meal
grilled_fish | ры'ба на гри'ле | el pescado a la parrilla | السَّمَك المَشْوِيّ | 焼き魚 | やきざかな | ры'бу на гри'ле | 17
shrimp | креве'тки | las gambas | الجَمْبَرِي | エビ | | | 16
lobster | омар | la langosta | جَرَاد البَحْر | ロブスター | | омара' | 30
calamari | кальма'ры | los calamares | الحَبَّار | イカのフライ | イカのフライ | | 11
oysters | у'стрицы | las ostras | المَحَار | カキ | | | 15
fish_and_chips | ры'ба с карто'шкой фри | el pescado con patatas fritas | السَّمَك مَعَ البَطَاطِس المَقْلِيَّة | フィッシュアンドチップス | | ры'бу с карто'шкой фри | 13
clam_chowder | суп с моллю'сками | la sopa de almejas | شُورْبَة المَحَار | クラムチャウダー | | | 9
=water | 1
# shop diner meal
pancakes | панке'йки | los panqueques | البَانْكِيك | パンケーキ | | | 8
waffles | ва'фли | los gofres | الوَافِل | ワッフル | | | 8
omelet | омле'т | la tortilla francesa | الأُومْلِيت | オムレツ | | | 7
scrambled_eggs | яи'чница-болту'нья | los huevos revueltos | البَيْض المُخَفَّق | スクランブルエッグ | | | 6
toast | тост | la tostada | التُّوسْت | トースト | | | 3
cereal | хло'пья | los cereales | رُقَائِق الحُبُوب | シリアル | | | 4
french_toast | гре'нки | las tostadas francesas | التُّوسْت الفَرَنْسِيّ | フレンチトースト | | | 8
hash_browns | карто'фельные оладьи' | los hash browns | كَعْكَة البَطَاطِس | ハッシュドポテト | | | 5
oatmeal | овся'нка | la avena | عَصِيدَة الشُّوفَان | オートミール | | | 5
=juice | 3
=milk | 2
# shop mess meal
=bread | 1
=soup | 3
=rice | 3
=meat | 6
=potato | 3
=apple | 2
=sandwich | 5
=salad | 4
=coffee | 2
=water | 1
=milk | 1
"""

# id -> (concept of the restaurant, colour of its sign, sign icon, first drinks)
DINING = {
    "mess": ("mess_hall", "#6b7a3a", "i_bread", ["want_coffee", "want_milk", "want_water"]),
    "trattoria": ("trattoria", "#3f9a4a", "i_spaghetti", ["want_coffee", "want_juice", "want_water"]),
    "steakhouse": ("steakhouse", "#8a3a2a", "i_steak", ["want_lemonade", "want_coffee", "want_water"]),
    "bistro": ("bistro", "#3f6fd1", "i_baguette", ["want_coffee", "want_tea", "want_juice"]),
    "curry": ("curry_house", "#e08a2a", "i_curry", ["want_tea", "want_juice", "want_water"]),
    "seafood": ("seafood_restaurant", "#2a8ab0", "i_shrimp", ["want_water", "want_lemonade", "want_juice"]),
    "diner": ("diner", "#e8433f", "i_pancakes", ["want_coffee", "want_juice", "want_milk"]),
}
