"""What the mall sells: twelve shops and eight food-court restaurants, with every item's word and price.

Item line:   id | Russian | Spanish | Arabic | Japanese | Japanese reading | Russian accusative | price
  - the accusative column is only filled where it differs from the dictionary form ("пи'цца" -> "пи'ццу"),
    because "I'd like ..." and "I am looking for ..." take the object case
  - "=id | price" sells a word that already exists elsewhere in the vocabulary
A "# shop <id> <kind>" line starts a shop and sets the group (kind) of the new words that follow.
"""

SHOP_TEXT = r"""
# shop clothes clothes
t_shirt | футбо'лка | la camiseta | التِّيشِيرْت | ティーシャツ |  | футбо'лку | 14
=shirt | 22
=pants | 30
jeans | джи'нсы | los vaqueros | الجِينْز | ジーンズ | | | 38
=dress | 45
skirt | ю'бка | la falda | التَّنُّورَة | スカート | | ю'бку | 26
jacket | ку'ртка | la chaqueta | السُّتْرَة | ジャケット | | ку'ртку | 55
sweater | сви'тер | el suéter | البُلُوفَر | セーター | | | 34
shorts | шо'рты | los pantalones cortos | الشُّورْت | 半ズボン | はんズボン | | 20
gloves | перча'тки | los guantes | القُفَّازَات | 手袋 | てぶくろ | | 16
=socks | 6
=scarf | 18
=hat | 15
=coat | 70
tie | га'лстук | la corbata | رَبْطَة العُنُق | ネクタイ | | | 17
# shop shoes clothes
sneakers | кроссо'вки | las zapatillas | الحِذَاء الرِّيَاضِيّ | スニーカー | | | 48
boots | боти'нки | las botas | الجَزْمَة | ブーツ | | | 62
sandals | санда'лии | las sandalias | الصَّنْدَل | サンダル | | | 28
high_heels | ту'фли на каблука'х | los zapatos de tacón | الحِذَاء ذُو الكَعْب العَالِي | ハイヒール | | | 58
slippers | та'почки | las zapatillas de casa | الخُفّ | スリッパ | | | 15
=shoes | 40
# shop electronics tech
phone | телефо'н | el teléfono | الهَاتِف | 携帯電話 | けいたいでんわ | | 180
laptop | ноутбу'к | el portátil | الحَاسُوب المَحْمُول | ノートパソコン | | | 320
tablet | планше'т | la tableta | الجِهَاز اللَّوْحِيّ | タブレット | | | 210
headphones | нау'шники | los auriculares | سَمَّاعَات الرَّأْس | ヘッドホン | | | 45
speaker | коло'нка | el altavoz | مُكَبِّر الصَّوْت | スピーカー | | коло'нку | 60
smartwatch | у'мные часы' | el reloj inteligente | السَّاعَة الذَّكِيَّة | スマートウォッチ | | | 150
=camera | 130
game_console | игрова'я приста'вка | la consola | جِهَاز الأَلْعَاب | ゲーム機 | ゲームき | игрову'ю приста'вку | 240
keyboard | клавиату'ра | el teclado | لَوْحَة المَفَاتِيح | キーボード | | клавиату'ру | 35
computer_mouse | компью'терная мышь | el ratón | الفَأْرَة | マウス | | компью'терную мышь | 18
charger | заря'дка | el cargador | الشَّاحِن | 充電器 | じゅうでんき | заря'дку | 12
# shop books book
=book | 14
dictionary | слова'рь | el diccionario | القَامُوس | 辞書 | じしょ | | 22
comic | ко'микс | el cómic | القِصَّة المُصَوَّرَة | 漫画 | まんが | | 8
=magazine | 6
map | ка'рта | el mapa | الخَرِيطَة | 地図 | ちず | ка'рту | 9
calendar | календа'рь | el calendario | التَّقْوِيم | カレンダー | | | 8
postcard | откры'тка | la postal | بِطَاقَة بَرِيدِيَّة | はがき | | откры'тку | 3
=notebook | 4
=pen | 2
=pencil | 1
# shop toys toy
teddy_bear | плю'шевый медве'дь | el osito de peluche | الدُّبّ المُحَشَّى | くまのぬいぐるみ | | плю'шевого медве'дя | 25
doll | ку'кла | la muñeca | الدُّمْيَة | 人形 | にんぎょう | ку'клу | 20
toy_car | игру'шечная маши'на | el coche de juguete | سَيَّارَة لُعْبَة | おもちゃの車 | おもちゃのくるま | игру'шечную маши'ну | 12
puzzle | па'зл | el rompecabezas | لُغْز التَّرْكِيب | パズル | | | 16
kite | возду'шный змей | la cometa | الطَّائِرَة الوَرَقِيَّة | 凧 | たこ | возду'шного зме'я | 11
toy_robot | игру'шечный робо'т | el robot de juguete | رُوبُوت لُعْبَة | ロボットのおもちゃ | | игру'шечного робо'та | 30
blocks | ку'бики | los bloques | المُكَعَّبَات | 積み木 | つみき | | 14
=ball | 7
board_game | насто'льная игра' | el juego de mesa | لُعْبَة الطَّاوِلَة | ボードゲーム | | насто'льную игру' | 28
# shop sports sport
soccer_ball | футбо'льный мяч | el balón de fútbol | كُرَة القَدَم | サッカーボール | | | 20
basketball_ball | баскетбо'льный мяч | el balón de baloncesto | كُرَة السَّلَّة | バスケットボール | | | 22
tennis_racket | тенни'сная раке'тка | la raqueta de tenis | مِضْرَب التِّنِس | テニスラケット | | тенни'сную раке'тку | 45
helmet | шлем | el casco | الخُوذَة | ヘルメット | | | 30
skateboard | скейтбо'рд | el monopatín | لَوْح التَّزَلُّج | スケートボード | | | 52
swimsuit | купа'льник | el traje de baño | ثَوْب السِّبَاحَة | 水着 | みずぎ | | 24
dumbbell | ганте'ль | la pesa | الدَّمْبِل | ダンベル | | | 26
tent | пала'тка | la tienda de campaña | الخَيْمَة | テント | | пала'тку | 85
water_bottle | буты'лка для воды' | la botella de agua | زُجَاجَة المَاء | 水筒 | すいとう | буты'лку для воды' | 9
jump_rope | скака'лка | la comba | حَبْل القَفْز | 縄跳び | なわとび | скака'лку | 5
# shop pets pet
dog_food | корм для соба'к | la comida para perros | طَعَام الكِلَاب | ドッグフード | | | 12
cat_food | корм для коше'к | la comida para gatos | طَعَام القِطَط | キャットフード | | | 11
bone | кость | el hueso | العَظْمَة | 骨 | ほね | | 4
leash | поводо'к | la correa | الرَّسَن | リード | | поводо'к | 10
collar | оше'йник | el collar de perro | الطَّوْق | 首輪 | くびわ | оше'йник | 9
pet_bed | лежа'нка | la cama para mascotas | سَرِير الحَيَوَان الأَلِيف | ペットのベッド | | лежа'нку | 24
bird_cage | кле'тка для пти'цы | la jaula | قَفَص العُصْفُور | 鳥かご | とりかご | кле'тку для пти'цы | 35
fish_food | корм для ры'бок | la comida para peces | طَعَام الأَسْمَاك | 魚のえさ | さかなのえさ | | 5
cat_toy | игру'шка для ко'шки | el juguete para gatos | لُعْبَة القِطَط | 猫のおもちゃ | ねこのおもちゃ | игру'шку для ко'шки | 6
# shop pharmacy care
toothbrush | зубна'я щётка | el cepillo de dientes | فُرْشَاة الأَسْنَان | 歯ブラシ | はブラシ | зубну'ю щётку | 3
toothpaste | зубна'я па'ста | la pasta de dientes | مَعْجُون الأَسْنَان | 歯みがき粉 | はみがきこ | зубну'ю па'сту | 4
soap | мы'ло | el jabón | الصَّابُون | せっけん | | | 3
shampoo | шампу'нь | el champú | الشَّامْبُو | シャンプー | | | 7
towel | полоте'нце | la toalla | المِنْشَفَة | タオル | | | 9
bandage | бинт | la venda | الضِّمَادَة | 包帯 | ほうたい | | 4
sunscreen | солнцеза'щитный крем | la crema solar | وَاقِي الشَّمْس | 日焼け止め | ひやけどめ | | 10
comb | расчёска | el peine | المُشْط | くし | | расчёску | 3
perfume | духи' | el perfume | العِطْر | 香水 | こうすい | | 35
medicine | лека'рство | la medicina | الدَّوَاء | 薬 | くすり | | 15
# shop jewelry jewelry
ring | кольцо' | el anillo | الخَاتَم | 指輪 | ゆびわ | | 90
necklace | ожере'лье | el collar | القِلَادَة | ネックレス | | | 110
earrings | серьги' | los pendientes | الأَقْرَاط | イヤリング | | | 70
bracelet | брасле'т | la pulsera | السِّوَار | ブレスレット | | | 65
watch | нару'чные часы' | el reloj de pulsera | سَاعَة اليَد | 腕時計 | うでどけい | | 120
# shop home home
plate | таре'лка | el plato | الطَّبَق | お皿 | おさら | таре'лку | 5
bowl | ми'ска | el cuenco | الوِعَاء | ボウル | | ми'ску | 5
fork | ви'лка | el tenedor | الشَّوْكَة | フォーク | | ви'лку | 2
knife | нож | el cuchillo | السِّكِّين | ナイフ | | | 3
spoon | ло'жка | la cuchara | المِلْعَقَة | スプーン | | ло'жку | 2
frying_pan | сковорода' | la sartén | المِقْلَاة | フライパン | | сковороду' | 20
pot | кастрю'ля | la olla | القِدْر | 鍋 | なべ | кастрю'лю | 24
pillow | поду'шка | la almohada | الوِسَادَة | 枕 | まくら | поду'шку | 12
blanket | одея'ло | la manta | البَطَّانِيَّة | 毛布 | もうふ | | 28
candle | свеча' | la vela | الشَّمْعَة | ろうそく | | свечу' | 6
vase | ва'за | el jarrón | المِزْهَرِيَّة | 花瓶 | かびん | ва'зу | 16
=cup | 4
# shop gifts gift
=gift | 20
greeting_card | поздрави'тельная откры'тка | la tarjeta de felicitación | بِطَاقَة تَهْنِئَة | グリーティングカード | | поздрави'тельную откры'тку | 4
balloon | возду'шный шар | el globo | البَالُون | 風船 | ふうせん | возду'шный шар | 3
chocolate | шокола'д | el chocolate | الشُّوكُولَاتَة | チョコレート | | | 5
bouquet | буке'т | el ramo de flores | بَاقَة الزُّهُور | 花束 | はなたば | | 18
souvenir | сувени'р | el recuerdo | التَّذْكَار | お土産 | おみやげ | | 10
# shop accessories accessory
handbag | су'мка | el bolso | الحَقِيبَة | ハンドバッグ | | су'мку | 55
wallet | кошелёк | la cartera | المِحْفَظَة | 財布 | さいふ | | 25
umbrella | зонт | el paraguas | المِظَلَّة | 傘 | かさ | | 16
sunglasses | солнцеза'щитные очки' | las gafas de sol | النَّظَّارَة الشَّمْسِيَّة | サングラス | | | 22
glasses | очки' | las gafas | النَّظَّارَة | 眼鏡 | めがね | | 40
=backpack | 35
belt | ремень' | el cinturón | الحِزَام | ベルト | | | 14
# shop pizzeria meal
=pizza | 9
pasta | па'ста | la pasta | المَعْكَرُونَة | パスタ | | па'сту | 8
lasagna | лаза'нья | la lasaña | اللَّازَانْيَا | ラザニア | | лаза'нью | 10
garlic_bread | чесно'чный хлеб | el pan de ajo | خُبْز الثُّوم | ガーリックトースト | | | 4
=salad | 5
tiramisu | тирамису' | el tiramisú | التِّيرَامِيسُو | ティラミス | | | 7
# shop burgers meal
burger | гамбу'ргер | la hamburguesa | البَرْجَر | ハンバーガー | | | 8
fries | карто'фель фри | las patatas fritas | البَطَاطَا المَقْلِيَّة | フライドポテト | | | 4
hot_dog | хот-до'г | el perrito caliente | الهُوت دُوغ | ホットドッグ | | | 6
nuggets | на'ггетсы | los nuggets de pollo | قِطَع الدَّجَاج | チキンナゲット | | | 7
milkshake | моло'чный кокте'йль | el batido | المِيلْك شِيك | ミルクセーキ | | | 6
soda | газиро'вка | el refresco | المَشْرُوب الغَازِيّ | ソーダ | | газиро'вку | 3
# shop tacos meal
taco | та'ко | el taco | التَّاكُو | タコス | | | 6
burrito | бурри'то | el burrito | البُوريتُو | ブリトー | | | 8
nachos | на'чос | los nachos | النَّاتشُوز | ナチョス | | | 6
quesadilla | кесади'лья | la quesadilla | الكِيسَادِيَّا | ケサディーヤ | | кесади'лью | 7
churros | чу'ррос | los churros | التَّشُّرُوس | チュロス | | | 5
# shop sushi meal
sushi | су'ши | el sushi | السُّوشِي | 寿司 | すし | | 12
miso_soup | ми'со-суп | la sopa de miso | شُورْبَة المِيسُو | みそ汁 | みそしる | | 4
tempura | темпу'ра | el tempura | التِّمْبُورَا | 天ぷら | てんぷら | | 9
onigiri | онигири' | el onigiri | الأُونِيجِيرِي | おにぎり | | | 4
green_tea | зелёный чай | el té verde | الشَّاي الأَخْضَر | 緑茶 | りょくちゃ | | 3
# shop noodles meal
ramen | ра'мен | el ramen | الرَّامِين | ラーメン | | | 9
noodles | лапша' | los fideos | النُّودِلْز | めん | | | 7
fried_rice | жа'реный рис | el arroz frito | الأُرْز المَقْلِيّ | チャーハン | | | 7
dumplings | цзяоцзы' | las empanadillas chinas | الدَّمْبْلِنْغ | 餃子 | ぎょうざ | | 8
spring_rolls | спринг-ро'ллы | los rollitos de primavera | لَفَائِف الرَّبِيع | 春巻き | はるまき | | 6
# shop kebab meal
shawarma | шаурма' | el shawarma | الشَّاوِرْمَا | シャワルマ | | шаурму' | 8
falafel | фала'фель | el falafel | الفَلَافِل | ファラフェル | | | 6
hummus | ху'мус | el hummus | الحُمُّص | フムス | | | 5
kebab | шашлы'к | el kebab | الكَبَاب | ケバブ | | | 9
baklava | пахлава' | la baklava | البَقْلَاوَة | バクラヴァ | | пахлаву' | 5
# shop russian meal
borscht | борщ | el borsch | البُورْش | ボルシチ | | | 7
pelmeni | пельме'ни | los pelmeni | البِلْمِينِي | ペリメニ | | | 8
blini | блины' | los blinis | البْلِينِي | ブリヌイ | | | 6
pirozhki | пирожки' | los pirozhki | البِيرُوجْكِي | ピロシキ | | | 5
kvass | квас | el kvas | الكْفَاس | クワス | | | 3
# shop sweets dessert
donut | по'нчик | la rosquilla | الدُّونَات | ドーナツ | | | 4
cookie | пече'нье | la galleta | البِسْكُوِيت | クッキー | | | 3
cupcake | капке'йк | la magdalena | الكَب كَيْك | カップケーキ | | | 5
croissant | круасса'н | el cruasán | الكْرُوَاسَان | クロワッサン | | | 5
smoothie | сму'зи | el batido de frutas | السْمُوثِي | スムージー | | | 6
lemonade | лимона'д | la limonada | عَصِير اللَّيْمُون | レモネード | | | 4
=ice_cream | 4
=coffee | 4
=juice | 4
"""

# the shops: id -> (concept of the shop, who works there, floor, sign colour, sign icon)
SHOPS = {
    "clothes": ("clothing_store", "clerk", 1, "#d8527e", "i_shirt"),
    "shoes": ("shoe_store", "clerk", 1, "#8a5a3a", "i_sneakers"),
    "electronics": ("electronics_store", "clerk", 1, "#3f6fd1", "i_phone"),
    "books": ("bookstore", "clerk", 1, "#7a4a9a", "i_book"),
    "toys": ("toy_store", "clerk", 1, "#f2a830", "i_teddy_bear"),
    "sports": ("sports_store", "clerk", 1, "#2f9e6b", "i_soccer_ball"),
    "pets": ("pet_store", "clerk", 1, "#c98f5d", "i_bone"),
    "pharmacy": ("pharmacy", "clerk", 1, "#3aa89a", "i_medicine"),
    "jewelry": ("jewelry_store", "clerk", 2, "#6a4ab0", "i_ring"),
    "home": ("home_store", "clerk", 2, "#5a9ad8", "i_plate"),
    "gifts": ("gift_shop", "clerk", 2, "#e8433f", "i_gift"),
    "accessories": ("accessory_store", "clerk", 2, "#b0702a", "i_handbag"),
    "pizzeria": ("pizzeria", "cook", 2, "#e8433f", "i_pizza"),
    "burgers": ("burger_place", "cook", 2, "#f2a830", "i_burger"),
    "tacos": ("taco_stand", "cook", 2, "#3f9a4a", "i_taco"),
    "sushi": ("sushi_bar", "cook", 2, "#3f6fd1", "i_sushi"),
    "noodles": ("noodle_house", "cook", 2, "#c0392b", "i_ramen"),
    "kebab": ("kebab_house", "cook", 2, "#a0642a", "i_shawarma"),
    "russian": ("russian_kitchen", "cook", 2, "#8e3a3a", "i_borscht"),
    "sweets": ("sweet_shop", "cook", 2, "#f58fb4", "i_donut"),
}
FOOD_SHOPS = ["pizzeria", "burgers", "tacos", "sushi", "noodles", "kebab", "russian", "sweets"]
