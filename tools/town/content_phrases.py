"""Phrases and conversations of Lingo Town.

    id | English | Russian | Spanish | Arabic | Japanese | Japanese reading

{name} the player, {npc} the speaker's name, {item} a word, {price} an amount of money,
{np} a noun phrase, {list} a shopping list. Russian stress: an apostrophe after the vowel.
"""
from content_words import FLOWER_NP

PHRASES = r"""
# social
hello | Hello! | Здра'вствуйте! | ¡Hola! | مَرْحَبًا! | こんにちは。 |
hi | Hi! | Приве'т! | ¡Hola! | أَهْلًا! | やあ！ |
bye | Goodbye! | До свида'ния! | ¡Adiós! | مَعَ السَّلَامَة! | さようなら。 |
see_you | See you later! | Пока'! | ¡Hasta luego! | إِلَى اللِّقَاء! | またね！ |
thanks | Thank you! | Спаси'бо! | ¡Gracias! | شُكْرًا! | ありがとう。 |
welcome | You're welcome. | Пожа'луйста. | De nada. | عَفْوًا. | どういたしまして。 |
please | Please. | Пожа'луйста. | Por favor. | مِنْ فَضْلِك. | お願いします。 | おねがいします。
sorry | Excuse me. | Извини'те. | Perdón. | المَعْذِرَة. | すみません。 |
yes | Yes. | Да. | Sí. | نَعَم. | はい。 |
no | No. | Нет. | No. | لَا. | いいえ。 |
huh | Hm? I don't understand. | Хм? Я не понима'ю. | ¿Eh? No entiendo. | هَمْ؟ لَا أَفْهَم. | え？わかりません。 |
nice_meet | Nice to meet you. | О'чень прия'тно. | Mucho gusto. | تَشَرَّفْنَا. | はじめまして。 |
nice_meet_too | Nice to meet you too. | Мне то'же о'чень прия'тно. | Igualmente. | وَأَنَا أَيْضًا. | こちらこそ、よろしくお願いします。 | こちらこそ、よろしくおねがいします。
how_are_you | How are you? | Как дела'? | ¿Cómo estás? | كَيْفَ حَالُك؟ | お元気ですか。 | おげんきですか。
fine_thanks | I'm fine, thank you. | Хорошо', спаси'бо. | Estoy bien, gracias. | أَنَا بِخَيْر، شُكْرًا. | 元気です、ありがとう。 | げんきです、ありがとう。
so_so | So-so. | Так себе'. | Más o menos. | لَا بَأْس. | まあまあです。 |
great | Great! | Отли'чно! | ¡Estupendo! | رَائِع! | いいですね！ |
glad | How nice! | Здо'рово! | ¡Qué bien! | جَمِيل! | よかったですね。 |
whats_name | What's your name? | Как вас зову'т? | ¿Cómo te llamas? | مَا اسْمُك؟ | お名前は？ | おなまえは？
my_name_you | My name is {name}. | Меня' зову'т {name}. | Me llamo {name}. | اسْمِي {name}. | {name}です。 |
my_name_npc_you | My name is {npc}. And you? | Меня' зову'т {npc}. А вас? | Me llamo {npc}. ¿Y tú? | اسْمِي {npc}. وَمَا اسْمُك؟ | {npc}です。お名前は？ | {npc}です。おなまえは？
nice_day | What a nice day! | Како'й хоро'ший день! | ¡Qué buen día! | مَا أَجْمَلَ هَذَا اليَوْم! | いい天気ですね。 | いいてんきですね。
good_to_see | How nice to see you! | Как хорошо', что вы зашли'! | ¡Qué bueno verte! | مَا أَجْمَلَ رُؤْيَتَك! | 会えてうれしいです。 | あえてうれしいです。
come_again | Come back soon! | Приходи'те ещё! | ¡Vuelva pronto! | تَعَالَ مَرَّةً أُخْرَى! | また来てくださいね。 | またきてくださいね。
me_too | Me too! | Я то'же! | ¡Yo también! | وَأَنَا أَيْضًا! | 私もです！ | わたしもです！
very_good | Very good! | О'чень хорошо'! | ¡Muy bien! | جَيِّد جِدًّا! | とてもいいです！ |
friends_now | We are friends now! | Тепе'рь мы друзья'! | ¡Ahora somos amigos! | نَحْنُ أَصْدِقَاء الآن! | もう友達ですね！ | もうともだちですね！
gift_prompt | This is for you. | Э'то вам. | Esto es para ti. | هَذَا لَك. | これをどうぞ。 |
gift_thanks | Thank you very much! How kind. | Большо'е спаси'бо! Как ми'ло. | ¡Muchas gracias! Qué amable. | شُكْرًا جَزِيلًا! مَا أَلْطَفَك. | ありがとう！やさしいですね。 |
# quiz
q_doing | What are we doing right now? | Что мы сейча'с де'лаем? | ¿Qué estamos haciendo ahora? | مَاذَا نَفْعَلُ الآن؟ | 今、何をしていますか。 | いま、なにをしていますか。
q_where | Where are we? | Где мы? | ¿Dónde estamos? | أَيْنَ نَحْنُ؟ | ここはどこですか。 |
q_what | What is this? | Что э'то? | ¿Qué es esto? | مَا هَذَا؟ | これは何ですか。 | これはなんですか。
q_color | What color is this? | Како'го э'то цве'та? | ¿De qué color es esto? | مَا لَوْنُ هَذَا؟ | これは何色ですか。 | これはなんいろですか。
q_who | Who is this? | Кто э'то? | ¿Quién es? | مَنْ هَذَا؟ | この人は誰ですか。 | このひとはだれですか。
q_heard | What did you hear? | Что вы услы'шали? | ¿Qué has oído? | مَاذَا سَمِعْت؟ | 何が聞こえましたか。 | なにがきこえましたか。
q_howmuch | How much is this? | Ско'лько э'то сто'ит? | ¿Cuánto cuesta esto? | كَمْ سِعْرُ هَذَا؟ | これはいくらですか。 |
fb_right | Correct! | Пра'вильно! | ¡Correcto! | صَحِيح! | 正解です！ | せいかいです！
fb_wrong | Not quite. | Не совсе'м. | No exactamente. | لَيْسَ تَمَامًا. | おしい！ |
act_walk | We are walking. | Мы идём. | Estamos caminando. | نَحْنُ نَمْشِي. | 歩いています。 | あるいています。
act_cross | We are crossing the street. | Мы перехо'дим у'лицу. | Estamos cruzando la calle. | نَحْنُ نَعْبُرُ الشَّارِع. | 道を渡っています。 | みちをわたっています。
act_stand | We are standing. | Мы стои'м. | Estamos de pie. | نَحْنُ وَاقِفُون. | 立っています。 | たっています。
act_sit | We are sitting. | Мы сиди'м. | Estamos sentados. | نَحْنُ جَالِسُون. | 座っています。 | すわっています。
act_sleep | We are sleeping. | Мы спим. | Estamos durmiendo. | نَحْنُ نَائِمُون. | 寝ています。 | ねています。
act_fish | We are fishing. | Мы лови'м ры'бу. | Estamos pescando. | نَحْنُ نَصْطَادُ السَّمَك. | 魚を釣っています。 | さかなをつっています。
act_sweep | We are sweeping. | Мы подмета'ем. | Estamos barriendo. | نَحْنُ نَكْنُسُ. | 掃いています。 | はいています。
act_water | We are watering the flowers. | Мы полива'ем цветы'. | Estamos regando las flores. | نَحْنُ نَسْقِي الزُّهُور. | 花に水をやっています。 | はなにみずをやっています。
act_shop | We are shopping. | Мы де'лаем поку'пки. | Estamos de compras. | نَحْنُ نَتَسَوَّق. | 買い物をしています。 | かいものをしています。
act_talk | We are talking. | Мы разгова'риваем. | Estamos hablando. | نَحْنُ نَتَحَدَّث. | 話しています。 | はなしています。
act_bike | We are riding a bike. | Мы е'дем на велосипе'де. | Estamos montando en bicicleta. | نَحْنُ نَرْكَبُ الدَّرَّاجَة. | 自転車に乗っています。 | じてんしゃにのっています。
act_pet | We are petting an animal. | Мы гла'дим живо'тное. | Estamos acariciando a un animal. | نَحْنُ نُدَاعِبُ حَيَوَانًا. | 動物をなでています。 | どうぶつをなでています。
where_home | We are at home. | Мы до'ма. | Estamos en casa. | نَحْنُ فِي البَيْت. | ここは家です。 | ここはいえです。
where_kitchen | We are in the kitchen. | Мы на ку'хне. | Estamos en la cocina. | نَحْنُ فِي المَطْبَخ. | ここはキッチンです。 |
where_living_room | We are in the living room. | Мы в гости'ной. | Estamos en la sala. | نَحْنُ فِي غُرْفَة الجُلُوس. | ここはリビングです。 |
where_bedroom | We are in the bedroom. | Мы в спа'льне. | Estamos en el dormitorio. | نَحْنُ فِي غُرْفَة النَّوْم. | ここは寝室です。 | ここはしんしつです。
where_bathroom | We are in the bathroom. | Мы в ва'нной. | Estamos en el baño. | نَحْنُ فِي الحَمَّام. | ここはお風呂です。 | ここはおふろです。
where_study | We are in the study. | Мы в кабине'те. | Estamos en el estudio. | نَحْنُ فِي غُرْفَة المَكْتَب. | ここは書斎です。 | ここはしょさいです。
where_guest_room | We are in the guest room. | Мы в гостево'й ко'мнате. | Estamos en la habitación de invitados. | نَحْنُ فِي غُرْفَة الضُّيُوف. | ここは客間です。 | ここはきゃくまです。
where_front_yard | We are in the front yard. | Мы во дворе' пе'ред до'мом. | Estamos en el jardín delantero. | نَحْنُ فِي الحَدِيقَة الأَمَامِيَّة. | ここは前庭です。 | ここはまえにわです。
where_backyard | We are in the backyard. | Мы на за'днем дворе'. | Estamos en el patio trasero. | نَحْنُ فِي الحَدِيقَة الخَلْفِيَّة. | ここは裏庭です。 | ここはうらにわです。
where_street | We are on the street. | Мы на у'лице. | Estamos en la calle. | نَحْنُ فِي الشَّارِع. | ここは通りです。 | ここはとおりです。
where_store | We are in the store. | Мы в магази'не. | Estamos en la tienda. | نَحْنُ فِي المَتْجَر. | ここはお店です。 | ここはおみせです。
where_park | We are in the park. | Мы в па'рке. | Estamos en el parque. | نَحْنُ فِي الحَدِيقَة العَامَّة. | ここは公園です。 | ここはこうえんです。
# shop
shop_welcome | Welcome! What would you like? | Добро' пожа'ловать! Что вы хоти'те? | ¡Bienvenido! ¿Qué desea? | أَهْلًا وَسَهْلًا! مَاذَا تُرِيد؟ | いらっしゃいませ！何にしますか。 | いらっしゃいませ！なににしますか。
shop_want_this | I'd like this, please. | Я хочу' э'то, пожа'луйста. | Quiero esto, por favor. | أُرِيدُ هَذَا، مِنْ فَضْلِك. | これをください。 |
shop_price | {item}? That's {price}. | {item}? Э'то {price}. | ¿{item}? Cuesta {price}. | {item}؟ السِّعْر {price}. | {item}ですね。{price}です。 |
shop_confirm | Do you want to buy it? | Вы бере'те? | ¿Se lo lleva? | هَلْ تَشْتَرِيه؟ | 買いますか。 | かいますか。
yes_please | Yes, please. | Да, пожа'луйста. | Sí, por favor. | نَعَم، مِنْ فَضْلِك. | はい、お願いします。 | はい、おねがいします。
no_thanks | No, thank you. | Нет, спаси'бо. | No, gracias. | لَا، شُكْرًا. | いいえ、けっこうです。 |
shop_here | Here you are. | Вот, пожа'луйста. | Aquí tiene. | تَفَضَّل. | どうぞ。 |
shop_poor | You don't have enough money. | Вам не хвата'ет де'нег. | No tienes suficiente dinero. | لَيْسَ لَدَيْكَ مَال كَافٍ. | お金が足りません。 | おかねがたりません。
shop_thanks | Thank you! Come again! | Спаси'бо! Приходи'те ещё! | ¡Gracias! ¡Vuelva pronto! | شُكْرًا! تَعَالَ مَرَّةً أُخْرَى! | ありがとうございました。またどうぞ！ |
shop_sell_prompt | What would you like to sell? | Что вы хоти'те прода'ть? | ¿Qué quiere vender? | مَاذَا تُرِيدُ أَنْ تَبِيع؟ | 何を売りますか。 | なにをうりますか。
shop_pay | Here is {price}. | Вот {price}. | Aquí tiene {price}. | تَفَضَّل {price}. | {price}です、どうぞ。 |
shop_nothing | You have nothing to sell. | Вам не'чего прода'ть. | No tienes nada que vender. | لَيْسَ لَدَيْكَ شَيْء لِتَبِيعَه. | 売るものがありません。 | うるものがありません。
already_have | You already have this. | У вас э'то уже' есть. | Ya tienes esto. | لَدَيْكَ هَذَا بِالفِعْل. | もう持っています。 | もうもっています。
need_broom | You need a broom. | Вам нужна' метла'. | Necesitas una escoba. | تَحْتَاجُ إِلَى مِكْنَسَة. | ほうきが必要です。 | ほうきがひつようです。
need_can | You need a watering can. | Вам нужна' ле'йка. | Necesitas una regadera. | تَحْتَاجُ إِلَى مِرَشَّة. | じょうろが必要です。 | じょうろがひつようです。
need_rod | You need a fishing rod. | Вам нужна' у'дочка. | Necesitas una caña de pescar. | تَحْتَاجُ إِلَى صِنَّارَة صَيْد. | 釣り竿が必要です。 | つりざおがひつようです。
# jobs
job_pay | Here is your pay: {price}. | Вот ва'ша зарпла'та: {price}. | Aquí tiene su paga: {price}. | تَفَضَّل أُجْرَتُك: {price}. | お給料です：{price}。 | おきゅうりょうです：{price}。
job_tomorrow | Come back tomorrow for more work. | Приходи'те за'втра, бу'дет ещё рабо'та. | Vuelva mañana, habrá más trabajo. | تَعَالَ غَدًا، سَيَكُونُ هُنَاكَ عَمَل آخَر. | 明日また来てください。仕事があります。 | あしたまたきてください。しごとがあります。
sweep_offer | Please help me sweep the leaves on the street. | Помоги'те мне подмета'ть ли'стья на у'лице, пожа'луйста. | Por favor, ayúdame a barrar las hojas de la calle. | سَاعِدْنِي فِي كَنْسِ أَوْرَاقِ الشَّارِع مِنْ فَضْلِك. | 通りの葉っぱを掃くのを手伝ってください。 | とおりのはっぱをはくのをてつだってください。
sweep_done | All the leaves are gone. Thank you! | Все ли'стья убра'ны. Спаси'бо! | ¡Ya no quedan hojas! Gracias. | اخْتَفَتِ الأَوْرَاق. شُكْرًا! | 葉っぱがなくなりました。ありがとう！ | はっぱがなくなりました。ありがとう！
water_offer | Please water my flowers. | Пожа'луйста, полива'йте мои' цветы'. | Por favor, riega mis flores. | مِنْ فَضْلِك، اسْقِ زُهُورِي. | 花に水をやってください。 | はなにみずをやってください。
water_good | Yes, that's right! Thank you. | Да, пра'вильно! Спаси'бо. | ¡Sí, correcto! Gracias. | نَعَم، صَحِيح! شُكْرًا. | そうです！ありがとう。 |
water_wrong | No, those are not the right flowers. | Нет, э'то не те цветы'. | No, esas no son las flores. | لَا، لَيْسَتْ هَذِهِ الزُّهُور. | いいえ、その花ではありません。 | いいえ、そのはなではありません。
water_done | My flowers are happy now. Thank you! | Мои' цветы' дово'льны. Спаси'бо! | ¡Mis flores están contentas! Gracias. | زُهُورِي سَعِيدَة الآن. شُكْرًا! | 花が元気になりました。ありがとう！ | はながげんきになりました。ありがとう！
fish_wait | Wait... | Подожди'те... | Espera... | اِنْتَظِر... | 待って…… | まって……
fish_bite | Something is biting! | Клюёт! | ¡Algo ha picado! | شَيْء عَلِقَ بِالصِّنَّارَة! | 何かかかった！ | なにかかかった！
fish_caught | You caught: {item}! | Вы пойма'ли: {item}! | ¡Has pescado: {item}! | اصْطَدْتَ: {item}! | {item}を釣りました！ | {item}をつりました！
fish_nothing | Nothing this time. | В э'тот раз ничего'. | Esta vez nada. | لَا شَيْء هَذِهِ المَرَّة. | 今回は何も。 | こんかいはなにも。
order_offer | Can you help at the counter? | Вы мо'жете помо'чь за прила'вком? | ¿Puedes ayudar en el mostrador? | هَلْ تَسْتَطِيعُ المُسَاعَدَةَ عِنْدَ الصُّنْدُوق؟ | カウンターを手伝ってくれますか。 | カウンターをてつだってくれますか。
order_customer | I'd like {list}, please. | Мне, пожа'луйста, {list}. | Quisiera {list}, por favor. | أُرِيدُ {list} مِنْ فَضْلِك. | {list}をください。 |
order_right | Yes, that's it. Thank you! | Да, э'то то, что на'до. Спаси'бо! | Sí, eso es. ¡Gracias! | نَعَم، هَذَا هُوَ. شُكْرًا! | はい、それです。ありがとう！ |
order_wrong | No, that is not what I asked for. | Нет, э'то не то. | No, eso no es lo que pedí. | لَا، لَيْسَ هَذَا مَا طَلَبْت. | いいえ、それではありません。 |
order_tip | Here is a tip for you. | Вот чаевы'е. | Aquí tiene una propina. | هَذِهِ بَقْشِيش لَك. | チップです。 |
builder_offer | Do you want a bigger house? | Хоти'те дом побо'льше? | ¿Quieres una casa más grande? | هَلْ تُرِيدُ بَيْتًا أَكْبَر؟ | もっと大きい家がほしいですか。 | もっとおおきいいえがほしいですか。
builder_cost | It costs {price}. | Э'то сто'ит {price}. | Cuesta {price}. | يُكَلِّفُ {price}. | {price}です。 |
builder_done | Done! Welcome to your new house. | Гото'во! Добро' пожа'ловать в но'вый дом. | ¡Listo! Bienvenido a tu nueva casa. | تَمَّ! أَهْلًا بِكَ فِي بَيْتِكَ الجَدِيد. | できました！新しい家へようこそ。 | できました！あたらしいいえへようこそ。
builder_max | Your house is already the biggest. | Ваш дом уже' са'мый большо'й. | Tu casa ya es la más grande. | بَيْتُكَ هُوَ الأَكْبَر بِالفِعْل. | もう一番大きい家です。 | もういちばんおおきいいえです。
# the rooms: short answers
in_bedroom | In the bedroom. | В спа'льне. | En el dormitorio. | فِي غُرْفَة النَّوْم. | 寝室です。 | しんしつです。
in_kitchen | In the kitchen. | На ку'хне. | En la cocina. | فِي المَطْبَخ. | キッチンです。 |
in_bathroom | In the bathroom. | В ва'нной. | En el baño. | فِي الحَمَّام. | お風呂です。 | おふろです。
in_living_room | In the living room. | В гости'ной. | En la sala. | فِي غُرْفَة الجُلُوس. | リビングです。 |
gm_sleep | Where do we sleep? | Где мы спим? | ¿Dónde dormimos? | أَيْنَ نَنَام؟ | どこで寝ますか。 | どこでねますか。
gm_cook | Where do we cook? | Где мы гото'вим еду'? | ¿Dónde cocinamos? | أَيْنَ نَطْبُخ؟ | どこで料理しますか。 | どこでりょうりしますか。
gm_tv | Where do we watch TV? | Где мы смо'трим телеви'зор? | ¿Dónde vemos la tele? | أَيْنَ نُشَاهِدُ التِّلْفَاز؟ | どこでテレビを見ますか。 | どこでテレビをみますか。
gm_wash | Where do we wash? | Где мы мо'емся? | ¿Dónde nos lavamos? | أَيْنَ نَغْتَسِل؟ | どこで体を洗いますか。 | どこでからだをあらいますか。
gm_hungry | Do you want to eat? | Хо'чешь есть? | ¿Tienes hambre? | هَلْ تُرِيدُ أَنْ تَأْكُل؟ | お腹がすいていますか。 | おなかがすいていますか。
hungry_yes | Yes, I do. | Да, хочу'. | Sí, tengo hambre. | نَعَم، أُرِيد. | はい、お腹がすきました。 | はい、おなかがすきました。
gm_bread | Here, have some bread. | Вот, возьми' хлеб. | Toma, come pan. | تَفَضَّل، خُذْ بَعْضَ الخُبْز. | はい、パンをどうぞ。 |
# gardener
gd_like_q | Do you like flowers? | Вы лю'бите цветы'? | ¿Te gustan las flores? | هَلْ تُحِبُّ الزُّهُور؟ | 花は好きですか。 | はなはすきですか。
like_flowers | Yes, I like flowers. | Да, я люблю' цветы'. | Sí, me gustan las flores. | نَعَم، أُحِبُّ الزُّهُور. | はい、花が好きです。 | はい、はながすきです。
dont_like | No, not much. | Нет, не о'чень. | No, no mucho. | لَا، لَيْسَ كَثِيرًا. | いいえ、あまり好きではありません。 | いいえ、あまりすきではありません。
gd_glad | Me too! Flowers make a garden beautiful. | Я то'же! С цвета'ми сад краси'вее. | ¡Yo también! Las flores embellecen el jardín. | وَأَنَا أَيْضًا! الزُّهُور تُجَمِّلُ الحَدِيقَة. | 私もです！花があると庭がきれいですね。 | わたしもです！はながあるとにわがきれいですね。
gd_pity | Oh, that's a pity. | Жаль. | ¡Qué lástima! | يَا لِلأَسَف! | 残念です。 | ざんねんです。
gd_color_q | What is your favorite color? | Како'й ваш люби'мый цвет? | ¿Cuál es tu color favorito? | مَا لَوْنُكَ المُفَضَّل؟ | 好きな色は何ですか。 | すきないろはなんですか。
nice_color | What a beautiful color! | Како'й краси'вый цвет! | ¡Qué color tan bonito! | مَا أَجْمَلَ هَذَا اللَّوْن! | きれいな色ですね！ | きれいないろですね！
# shopkeeper
sk_food_q | What do you like to eat? | Что вы лю'бите есть? | ¿Qué te gusta comer? | مَاذَا تُحِبُّ أَنْ تَأْكُل؟ | 何を食べるのが好きですか。 | なにをたべるのがすきですか。
like_apples | I like apples. | Я люблю' я'блоки. | Me gustan las manzanas. | أُحِبُّ التُّفَّاح. | りんごが好きです。 | りんごがすきです。
like_bread | I like bread. | Я люблю' хлеб. | Me gusta el pan. | أُحِبُّ الخُبْز. | パンが好きです。 | パンがすきです。
like_cheese | I like cheese. | Я люблю' сыр. | Me gusta el queso. | أُحِبُّ الجُبْن. | チーズが好きです。 | チーズがすきです。
like_cake | I like cake. | Я люблю' торт. | Me gusta el pastel. | أُحِبُّ الكَعْك. | ケーキが好きです。 | ケーキがすきです。
sk_have_all | Good choice! We have everything here. | Хоро'ший вы'бор! У нас есть всё. | ¡Buena elección! Aquí lo tenemos todo. | اخْتِيَار جَيِّد! عِنْدَنَا كُلُّ شَيْء. | いいですね！何でもありますよ。 | いいですね！なんでもありますよ。
sk_pay_q | Do you know how to count in the store? | Вы уме'ете счита'ть? | ¿Sabes contar? | هَلْ تَعْرِفُ كَيْفَ تَعُدّ؟ | 数えられますか。 | かぞえられますか。
count_yes | Yes, I can count a little. | Да, немно'го уме'ю. | Sí, un poco. | نَعَم، قَلِيلًا. | はい、少しできます。 | はい、すこしできます。
count_no | No, I'm still learning. | Нет, я ещё учу'сь. | No, todavía estoy aprendiendo. | لَا، مَا زِلْتُ أَتَعَلَّم. | いいえ、まだ勉強中です。 | いいえ、まだべんきょうちゅうです。
sk_count_ok | Wonderful! Practice with the prices. | Замеча'тельно! Трениру'йтесь на це'нах. | ¡Estupendo! Practica con los precios. | رَائِع! تَدَرَّبْ عَلَى الأَسْعَار. | すばらしい！値段で練習してくださいね。 | すばらしい！ねだんでれんしゅうしてくださいね。
# street cleaner
sc_see_q | What do you see on the street? | Что вы ви'дите на у'лице? | ¿Qué ves en la calle? | مَاذَا تَرَى فِي الشَّارِع؟ | 通りに何が見えますか。 | とおりになにがみえますか。
see_car | I see a car. | Я ви'жу маши'ну. | Veo un coche. | أَرَى سَيَّارَة. | 車が見えます。 | くるまがみえます。
see_tree | I see a tree. | Я ви'жу де'рево. | Veo un árbol. | أَرَى شَجَرَة. | 木が見えます。 | きがみえます。
see_bird | I see a bird. | Я ви'жу пти'цу. | Veo un pájaro. | أَرَى عُصْفُورًا. | 鳥が見えます。 | とりがみえます。
sc_careful | Yes! Be careful of the cars. | Да! Осторо'жно, маши'ны. | ¡Sí! Cuidado con los coches. | نَعَم! احْذَرِ السَّيَّارَات. | そうです！車に気をつけて。 | そうです！くるまにきをつけて。
sc_leaves_q | Are there many leaves today? | Сего'дня мно'го ли'стьев? | ¿Hay muchas hojas hoy? | هَلْ هُنَاكَ أَوْرَاق كَثِيرَة اليَوْم؟ | 今日は葉っぱが多いですか。 | きょうははっぱがおおいですか。
many_leaves | Yes, there are many. | Да, о'чень мно'го. | Sí, hay muchas. | نَعَم، هُنَاكَ الكَثِير. | はい、たくさんあります。 |
few_leaves | No, there are few. | Нет, ма'ло. | No, hay pocas. | لَا، هُنَاكَ القَلِيل. | いいえ、少しです。 | いいえ、すこしです。
sc_leaves_ok | Then let's get to work! | Тогда' за рабо'ту! | ¡Entonces, manos a la obra! | إِذَنْ لِنَبْدَأِ العَمَل! | では、仕事を始めましょう！ | では、しごとをはじめましょう！
# fisherman
fi_like_q | Do you like fishing? | Вы лю'бите лови'ть ры'бу? | ¿Te gusta pescar? | هَلْ تُحِبُّ صَيْدَ السَّمَك؟ | 釣りは好きですか。 | つりはすきですか。
like_fishing | Yes, I like fishing. | Да, я люблю' ры'бную ло'влю. | Sí, me gusta pescar. | نَعَم، أُحِبُّ صَيْدَ السَّمَك. | はい、釣りが好きです。 | はい、つりがすきです。
fi_pond_q | What lives in the pond? | Кто живёт в пруду'? | ¿Qué vive en el estanque? | مَاذَا يَعِيشُ فِي البِرْكَة؟ | 池には何がいますか。 | いけにはなにがいますか。
pond_carp | There is a carp in the pond. | В пруду' есть карп. | Hay una carpa en el estanque. | فِي البِرْكَة شَبُّوط. | 池に鯉がいます。 | いけにこいがいます。
pond_goldfish | There is a goldfish in the pond. | В пруду' есть золота'я ры'бка. | Hay un pez dorado en el estanque. | فِي البِرْكَة سَمَكَة ذَهَبِيَّة. | 池に金魚がいます。 | いけにきんぎょがいます。
pond_car | There is a car in the pond. | В пруду' есть маши'на. | Hay un coche en el estanque. | فِي البِرْكَة سَيَّارَة. | 池に車があります。 | いけにくるまがあります。
fi_laugh | Ha ha! Good one. Yes, fish live there. | Ха-ха! Хоро'шая шу'тка. Да, там живёт ры'ба. | ¡Ja, ja! Buena broma. Sí, ahí viven peces. | هَاهَا! نُكْتَة جَيِّدَة. نَعَم، تَعِيشُ هُنَاكَ الأَسْمَاك. | あはは！いい冗談ですね。魚がいますよ。 | あはは！いいじょうだんですね。さかながいますよ。
fi_right | Yes! Fish live there. | Да! Там живёт ры'ба. | ¡Sí! Allí viven peces. | نَعَم! تَعِيشُ هُنَاكَ الأَسْمَاك. | そうです！魚がいます。 | そうです！さかながいます。
# child
kd_pet_q | Do you have a pet? | У тебя' есть до'машнее живо'тное? | ¿Tienes una mascota? | هَلْ عِنْدَكَ حَيَوَان أَلِيف؟ | ペットはいますか。 |
have_cat | Yes, I have a cat. | Да, у меня' есть ко'шка. | Sí, tengo un gato. | نَعَم، عِنْدِي قِطَّة. | はい、猫がいます。 | はい、ねこがいます。
have_dog | Yes, I have a dog. | Да, у меня' есть соба'ка. | Sí, tengo un perro. | نَعَم، عِنْدِي كَلْب. | はい、犬がいます。 | はい、いぬがいます。
have_none | No, I don't have one. | Нет, у меня' нет. | No, no tengo. | لَا، لَيْسَ عِنْدِي. | いいえ、いません。 |
kd_cool | Cool! I love animals. | Кру'то! Я люблю' живо'тных. | ¡Qué bien! Me encantan los animales. | رَائِع! أُحِبُّ الحَيَوَانَات. | いいなあ！動物が大好きです。 | いいなあ！どうぶつがだいすきです。
kd_animal_q | Which animal do you like? | Каки'х живо'тных ты лю'бишь? | ¿Qué animal te gusta? | أَيُّ حَيَوَانٍ تُحِبّ؟ | どんな動物が好きですか。 | どんなどうぶつがすきですか。
like_dogs | I like dogs. | Я люблю' соба'к. | Me gustan los perros. | أُحِبُّ الكِلَاب. | 犬が好きです。 | いぬがすきです。
like_cats | I like cats. | Я люблю' ко'шек. | Me gustan los gatos. | أُحِبُّ القِطَط. | 猫が好きです。 | ねこがすきです。
like_rabbits | I like rabbits. | Я люблю' кро'ликов. | Me gustan los conejos. | أُحِبُّ الأَرَانِب. | うさぎが好きです。 | うさぎがすきです。
# builder
bd_kitchen_q | What do we put in the kitchen? | Что мы ста'вим на ку'хню? | ¿Qué ponemos en la cocina? | مَاذَا نَضَعُ فِي المَطْبَخ؟ | キッチンには何を置きますか。 | キッチンにはなにをおきますか。
bd_bedroom_q | What do we put in the bedroom? | Что мы ста'вим в спа'льню? | ¿Qué ponemos en el dormitorio? | مَاذَا نَضَعُ فِي غُرْفَة النَّوْم؟ | 寝室には何を置きますか。 | しんしつにはなにをおきますか。
a_fridge | A fridge. | Холоди'льник. | Una nevera. | ثَلَّاجَة. | 冷蔵庫です。 | れいぞうこです。
a_bed | A bed. | Крова'ть. | Una cama. | سَرِير. | ベッドです。 |
a_piano | A piano. | Пиани'но. | Un piano. | بِيَانُو. | ピアノです。 |
a_stove | A stove. | Плита'. | Una estufa. | فُرْن. | コンロです。 |
# adverbs for hints: none
"""

# --- phrases made from templates -------------------------------------------------------------------
WATER_REQ = ("Water the {np}, please.", "Поле'йте, пожа'луйста, {np}.", "Riega {np}, por favor.",
             "اسْقِ {np} مِنْ فَضْلِك.", "{np}に水をやってください。", "{np}にみずをやってください。")

FAV = ("My favorite color is {c}.", "Мой люби'мый цвет — {c}.", "Mi color favorito es el {c}.",
       "لَوْنِي المُفَضَّل هُوَ ال{c}.", "好きな色は{c}です。", "すきないろは{c}です。")
FAV_COLORS = ["red", "blue", "green", "yellow", "white"]

# how a shopping list is joined, per language
ORD_JOIN = {"ru": " и ", "es": " y ", "ar": " وَ", "ja": "と"}
