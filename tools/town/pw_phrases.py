"""Fixed phrases of the new places.  Format as content_phrases.py:  id | English | ru | es | ar | ja | ja reading
{a/b} = masculine / feminine form.  Russian stress is an apostrophe after the stressed vowel."""

PW_PHRASES = r"""
# where are we
where_avenue | We are on the Avenue. | Мы на проспе'кте. | Estamos en la Avenida. | نَحْنُ فِي الجَادَّة. | 大通りにいます。 | おおどおりにいます。
where_base | We are on the military base. | Мы на вое'нной ба'зе. | Estamos en la base militar. | نَحْنُ فِي القَاعِدَة العَسْكَرِيَّة. | 軍の基地にいます。 | ぐんのきちにいます。
where_barracks | We are in the barracks. | Мы в казарме'. | Estamos en el cuartel. | نَحْنُ فِي الثَّكَنَة. | 兵舎にいます。 | へいしゃにいます。
where_armory | We are in the armory. | Мы в оруже'йной. | Estamos en la armería. | نَحْنُ فِي مُسْتَوْدَع الأَسْلِحَة. | 武器庫にいます。 | ぶきこにいます。
where_mess_hall | We are in the mess hall. | Мы в солда'тской столо'вой. | Estamos en el comedor militar. | نَحْنُ فِي مَطْعَم الجُنُود. | 軍の食堂にいます。 | ぐんのしょくどうにいます。
where_motor_pool | We are at the motor pool. | Мы в автопа'рке. | Estamos en el parque móvil. | نَحْنُ فِي مَوْقِف المَرْكَبَات. | 車両置き場にいます。 | しゃりょうおきばにいます。
where_firing_range | We are at the firing range. | Мы на стрелко'вом тире'. | Estamos en el campo de tiro. | نَحْنُ فِي مَيْدَان الرِّمَايَة. | 射撃場にいます。 | しゃげきじょうにいます。
where_obstacle_course | We are on the obstacle course. | Мы на поло'се препя'тствий. | Estamos en la pista de obstáculos. | نَحْنُ فِي مِضْمَار العَقَبَات. | 障害物コースにいます。 | しょうがいぶつコースにいます。
where_parade_ground | We are on the parade ground. | Мы на пла'цу. | Estamos en la plaza de armas. | نَحْنُ فِي سَاحَة العَرْض. | 練兵場にいます。 | れんぺいじょうにいます。
where_airfield | We are at the airfield. | Мы на аэродро'ме. | Estamos en el aeródromo. | نَحْنُ فِي المَطَار العَسْكَرِيّ. | 飛行場にいます。 | ひこうじょうにいます。
where_zoo | We are at the zoo. | Мы в зоопа'рке. | Estamos en el zoo. | نَحْنُ فِي حَدِيقَة الحَيَوَان. | 動物園にいます。 | どうぶつえんにいます。
where_savanna | We are in the savanna. | Мы в саванне'. | Estamos en la sabana. | نَحْنُ فِي السَّافَانَا. | サバンナにいます。 | サバンナにいます。
where_jungle | We are in the jungle. | Мы в джу'нглях. | Estamos en la selva. | نَحْنُ فِي الغَابَة الاسْتِوَائِيَّة. | ジャングルにいます。 | ジャングルにいます。
where_arctic | We are in the Arctic. | Мы в А'рктике. | Estamos en el Ártico. | نَحْنُ فِي المِنْطَقَة القُطْبِيَّة. | 北極エリアにいます。 | ほっきょくエリアにいます。
where_aviary | We are at the aviary. | Мы в вольере' для пти'ц. | Estamos en el aviario. | نَحْنُ فِي قَفَص الطُّيُور. | 鳥の館にいます。 | とりのやかたにいます。
where_reptile | We are at the reptile house. | Мы в терра'риуме. | Estamos en el terrario. | نَحْنُ فِي بَيْت الزَّوَاحِف. | ハ虫類館にいます。 | はちゅうるいかんにいます。
where_aquarium | We are in the aquarium. | Мы в аква'риуме. | Estamos en el acuario. | نَحْنُ فِي حَوْض الأَسْمَاك. | 水族館にいます。 | すいぞくかんにいます。
where_wild | We are in the nature reserve. | Мы в запове'днике. | Estamos en la reserva natural. | نَحْنُ فِي المَحْمِيَّة الطَّبِيعِيَّة. | 自然保護区にいます。 | しぜんほごくにいます。
where_campsite | We are at the campsite. | Мы в ке'мпинге. | Estamos en el campamento. | نَحْنُ فِي المُخَيَّم. | キャンプ場にいます。 | キャンプじょうにいます。
where_church | We are in the church. | Мы в це'ркви. | Estamos en la iglesia. | نَحْنُ فِي الكَنِيسَة. | 教会にいます。 | きょうかいにいます。
where_row | We are in the restaurant district. | Мы в кварта'ле рестора'нов. | Estamos en la zona de restaurantes. | نَحْنُ فِي حَيّ المَطَاعِم. | レストラン街にいます。 | レストランがいにいます。
where_trattoria | We are in the Italian restaurant. | Мы в италья'нском рестора'не. | Estamos en el restaurante italiano. | نَحْنُ فِي المَطْعَم الإِيطَالِيّ. | イタリアンレストランにいます。 | イタリアンレストランにいます。
where_steakhouse | We are in the steakhouse. | Мы в стейк-ха'усе. | Estamos en la parrillada. | نَحْنُ فِي مَطْعَم الشَّوَاء. | ステーキハウスにいます。 | ステーキハウスにいます。
where_bistro | We are in the bistro. | Мы в бистро'. | Estamos en el bistró. | نَحْنُ فِي البِسْتْرُو. | ビストロにいます。 | ビストロにいます。
where_curry | We are in the Indian restaurant. | Мы в инди'йском рестора'не. | Estamos en el restaurante indio. | نَحْنُ فِي المَطْعَم الهِنْدِيّ. | インド料理店にいます。 | インドりょうりてんにいます。
where_seafood | We are in the seafood restaurant. | Мы в ры'бном рестора'не. | Estamos en el restaurante de mariscos. | نَحْنُ فِي مَطْعَم المَأْكُولَات البَحْرِيَّة. | シーフードレストランにいます。 | シーフードレストランにいます。
where_diner | We are in the diner. | Мы в закусо'чной. | Estamos en la cafetería americana. | نَحْنُ فِي مَطْعَم الإِفْطَار. | ダイナーにいます。 | ダイナーにいます。
# questions the new people ask
q_fav_animal | Which animal do you like? | Како'е живо'тное тебе' нра'вится? | ¿Qué animal te gusta? | أَيُّ حَيَوَان يُعْجِبُك؟ | どの動物が好きですか。 | どのどうぶつがすきですか。
q_see_what | What do you see? | Что ты ви'дишь? | ¿Qué ves? | مَاذَا تَرَى؟ | 何が見えますか。 | なにがみえますか。
q_look_for | What are you looking for? | Что ты ищ'ешь? | ¿Qué buscas? | عَمَّ تَبْحَثُ؟ | 何を探していますか。 | なにをさがしていますか。
q_fav_vehicle | Which vehicle do you like? | Кака'я маши'на тебе' нра'вится? | ¿Qué vehículo te gusta? | أَيُّ مَرْكَبَة تُعْجِبُك؟ | どの乗り物が好きですか。 | どののりものがすきですか。
q_fav_aircraft | Which aircraft do you like? | Како'й самолёт тебе' нра'вится? | ¿Qué aeronave te gusta? | أَيُّ طَائِرَة تُعْجِبُك؟ | どの飛行機が好きですか。 | どのひこうきがすきですか。
q_fav_food | What do you like to eat? | Что ты лю'бишь есть? | ¿Qué te gusta comer? | مَاذَا تُحِبُّ أَنْ تَأْكُل؟ | 何を食べるのが好きですか。 | なにをたべるのがすきですか。
q_fav_dish | What is your favourite dish? | Како'е твоё люби'мое блю'до? | ¿Cuál es tu plato favorito? | مَا هُوَ طَبَقُكَ المُفَضَّل؟ | 好きな料理は何ですか。 | すきなりょうりはなんですか。
q_gear | What do you need for the mission? | Что тебе' нужно' для зада'ния? | ¿Qué necesitas para la misión? | مَاذَا تَحْتَاجُ لِلْمُهِمَّة؟ | 任務に何が必要ですか。 | にんむになにがひつようですか。
# zoo
zk_welcome | Welcome to the zoo! | Добро' пожа'ловать в зоопа'рк! | ¡Bienvenido al zoo! | أَهْلًا بِكَ فِي حَدِيقَة الحَيَوَان! | 動物園へようこそ！ | どうぶつえんへようこそ！
zk_feed_q | What are you doing? | Что ты де'лаешь? | ¿Qué estás haciendo? | مَاذَا {تَفْعَلُ/تَفْعَلِينَ}؟ | 何をしていますか。 | なにをしていますか。
zk_gentle | Please be gentle with the animals. | Пожа'луйста, бу'дьте осторо'жны с живо'тными. | Por favor, sé amable con los animales. | مِنْ فَضْلِك، كُنْ لَطِيفًا مَعَ الحَيَوَانَات. | 動物にはやさしくしてください。 | どうぶつにはやさしくしてください。
zk_big | This one is very big! | Э'тот о'чень большо'й! | ¡Este es muy grande! | هَذَا كَبِير جِدًّا! | これはとても大きいです！ | これはとてもおおきいです！
zk_hungry | The animals are hungry. | Живо'тные голо'дны. | Los animales tienen hambre. | الحَيَوَانَات جَائِعَة. | 動物はおなかがすいています。 | どうぶつはおなかがすいています。
tk_q | Welcome! How many tickets? | Добро' пожа'ловать! Ско'лько биле'тов? | ¡Bienvenido! ¿Cuántas entradas? | أَهْلًا! كَمْ تَذْكِرَة؟ | いらっしゃいませ！何枚ですか。 | いらっしゃいませ！なんまいですか。
tk_one | One ticket, please. | Оди'н биле'т, пожа'луйста. | Una entrada, por favor. | تَذْكِرَة وَاحِدَة، مِنْ فَضْلِك. | チケットを一枚お願いします。 | チケットをいちまいおねがいします。
tk_two | Two tickets, please. | Два биле'та, пожа'луйста. | Dos entradas, por favor. | تَذْكِرَتَانِ، مِنْ فَضْلِك. | チケットを二枚お願いします。 | チケットをにまいおねがいします。
tk_enjoy | Enjoy the zoo! | Прия'тного посеще'ния! | ¡Disfruta del zoo! | اسْتَمْتِعْ بِزِيَارَة الحَدِيقَة! | 動物園を楽しんでください！ | どうぶつえんをたのしんでください！
tk_map | Here is a map of the zoo. | Вот ка'рта зоопа'рка. | Aquí tienes un mapa del zoo. | هَذِهِ خَرِيطَة الحَدِيقَة. | これが動物園の地図です。 | これがどうぶつえんのちずです。
vet_q | The lion has a cold. What do I need? | У льва' на'сморк. Что мне' нужно'? | El león está resfriado. ¿Qué necesito? | الأَسَد مُصَاب بِزُكَام. مَاذَا أَحْتَاج؟ | ライオンが風邪をひきました。何が必要ですか。 | ライオンがかぜをひきました。なにがひつようですか。
vet_medicine | You need medicine. | Вам нужно' лека'рство. | Necesitas medicina. | أَنْتَ تَحْتَاجُ إِلَى دَوَاء. | 薬が必要です。 | くすりがひつようです。
# base
gg_welcome | Good morning! Welcome to the base. | До'брое у'тро! Добро' пожа'ловать на ба'зу. | ¡Buenos días! Bienvenido a la base. | صَبَاحُ الخَيْر! أَهْلًا بِكَ فِي القَاعِدَة. | おはようございます！基地へようこそ。 | おはようございます！きちへようこそ。
gg_halt | Stop! Who goes there? | Стой! Кто идёт? | ¡Alto! ¿Quién va? | قِفْ! مَنْ هُنَاك؟ | 止まれ！誰だ。 | とまれ！だれだ。
gg_friend | A friend. | Свой. | Un amigo. | صَدِيق. | 味方です。 | みかたです。
gg_visitor | I am a visitor. | Я посети'тель. | Soy un visitante. | أَنَا زَائِر. | 見学者です。 | けんがくしゃです。
gg_pass | Good. You may pass. | Хорошо'. Прохо'дите. | Bien. Puede pasar. | حَسَنًا. يُمْكِنُكَ المُرُور. | よし。通ってよいです。 | よし。とおってよいです。
sg_attention | Attention! | Сми'рно! | ¡Firmes! | انْتِبَاه! | 気をつけ！ | きをつけ！
sg_move | Move out! | Вперёд! | ¡En marcha! | إِلَى الأَمَام! | 前へ進め！ | まえへすすめ！
sg_what | Soldier! What are you doing? | Солда'т! Что вы де'лаете? | ¡Soldado! ¿Qué está haciendo? | أَيُّهَا الجُنْدِيّ! مَاذَا تَفْعَل؟ | 兵士！何をしているか。 | へいし！なにをしているか。
sg_good | Good job! | Молоде'ц! | ¡Buen trabajo! | عَمَل جَيِّد! | よくやった！ | よくやった！
sg_report | Report to the officer. | Доложи'те офице'ру. | Preséntese al oficial. | قَدِّمِ التَّقْرِير لِلضَّابِط. | 将校に報告しなさい。 | しょうこうにほうこくしなさい。
ar_welcome | Welcome to the armory. | Добро' пожа'ловать в оруже'йную. | Bienvenido a la armería. | أَهْلًا بِكَ فِي مُسْتَوْدَع الأَسْلِحَة. | 武器庫へようこそ。 | ぶきこへようこそ。
ar_careful | Be careful. These are real. | Осторо'жно. Э'то настоя'щее. | Ten cuidado. Son de verdad. | كُنْ حَذِرًا. هَذِهِ حَقِيقِيَّة. | 気をつけて。本物です。 | きをつけて。ほんものです。
pl_welcome | Welcome to the airfield. | Добро' пожа'ловать на аэродро'м. | Bienvenido al aeródromo. | أَهْلًا بِكَ فِي المَطَار العَسْكَرِيّ. | 飛行場へようこそ。 | ひこうじょうへようこそ。
pl_fly | I fly every day. | Я лета'ю ка'ждый день. | Vuelo todos los días. | أَنَا أُحَلِّقُ كُلَّ يَوْم. | 毎日飛んでいます。 | まいにちとんでいます。
me_welcome | This is the motor pool. | Э'то автопа'рк. | Este es el parque móvil. | هَذَا مَوْقِف المَرْكَبَات. | ここは車両置き場です。 | ここはしゃりょうおきばです。
me_fix | I fix the vehicles. | Я чиню' маши'ны. | Arreglo los vehículos. | أَنَا أُصْلِحُ المَرْكَبَات. | 車両を直しています。 | しゃりょうをなおしています。
of_morning | Good morning, soldier. | До'брое у'тро, солда'т. | Buenos días, soldado. | صَبَاحُ الخَيْر أَيُّهَا الجُنْدِيّ. | おはよう、兵士。 | おはよう、へいし。
of_proud | I am proud of our soldiers. | Я горжу'сь на'шими солда'тами. | Estoy orgulloso de nuestros soldados. | أَنَا فَخُورٌ بِجُنُودِنَا. | 私たちの兵士を誇りに思います。 | わたしたちのへいしをほこりにおもいます。
of_flag | Please raise the flag. | Пожа'луйста, подними'те флаг. | Por favor, izad la bandera. | مِنْ فَضْلِك، ارْفَعِ العَلَم. | 旗を揚げてください。 | はたをあげてください。
ro_over | Radio check. Do you hear me? | Про'верка свя'зи. Вы меня' слы'шите? | Prueba de radio. ¿Me escucha? | اخْتِبَار اللَّاسِلْكِيّ. هَلْ تَسْمَعُنِي؟ | 無線テスト。聞こえますか。 | むせんテスト。きこえますか。
ro_hear | I hear you. | Я вас слы'шу. | Le escucho. | أَنَا أَسْمَعُك. | 聞こえます。 | きこえます。
ro_no | I can not hear you. | Я вас не слы'шу. | No le escucho. | لَا أَسْمَعُك. | 聞こえません。 | きこえません。
rc_tired | Are you tired? | Вы уста'ли? | ¿Está cansado? | هَلْ أَنْتَ مُتْعَب؟ | 疲れましたか。 | つかれましたか。
rc_no_sir | No, sir! | Ни'как нет! | ¡No, señor! | لَا يَا سَيِّدِي! | いいえ、隊長！ | いいえ、たいちょう！
rc_yes_sir | Yes, sir! | Так то'чно! | ¡Sí, señor! | نَعَمْ يَا سَيِّدِي! | はい、隊長！ | はい、たいちょう！
bm_hurt | Does anything hurt? | У вас что'-нибудь боли'т? | ¿Le duele algo? | هَلْ يُؤْلِمُكَ شَيْء؟ | どこか痛いですか。 | どこかいたいですか。
bm_rest | Take a rest. | Отдохни'те. | Descanse un poco. | خُذْ قِسْطًا مِنَ الرَّاحَة. | 少し休んでください。 | すこしやすんでください。
# park
rn_welcome | Welcome to the nature reserve! | Добро' пожа'ловать в запове'дник! | ¡Bienvenido a la reserva natural! | أَهْلًا بِكَ فِي المَحْمِيَّة الطَّبِيعِيَّة! | 自然保護区へようこそ！ | しぜんほごくへようこそ！
rn_quiet | Please be quiet. The animals are shy. | Пожа'луйста, ти'ше. Живо'тные пугли'вые. | Por favor, silencio. Los animales son tímidos. | مِنْ فَضْلِك، هُدُوء. الحَيَوَانَات خَجُولَة. | 静かにしてください。動物は恥ずかしがりです。 | しずかにしてください。どうぶつははずかしがりです。
rn_trail | Stay on the trail. | Остава'йтесь на тропе'. | Quédate en el sendero. | ابْقَ عَلَى المَسَار. | 山道から出ないでください。 | やまみちからでないでください。
rn_swim | The lake is great for swimming. | В о'зере здо'рово пла'вать. | El lago es ideal para nadar. | البُحَيْرَة رَائِعَة لِلسِّبَاحَة. | 湖は泳ぐのにぴったりです。 | みずうみはおよぐのにぴったりです。
cp_welcome | Hello! Do you like camping? | Приве'т! Тебе' нра'вится кемпи'нг? | ¡Hola! ¿Te gusta acampar? | مَرْحَبًا! هَلْ تُحِبُّ التَّخْيِيم؟ | こんにちは！キャンプは好きですか。 | こんにちは！キャンプはすきですか。
cp_fire | Let's make a campfire! | Дава'й разведём костёр! | ¡Hagamos una hoguera! | هَيَّا نُشْعِلُ نَار المُخَيَّم! | たき火をしましょう！ | たきびをしましょう！
cp_cold | It is cold at night. | Но'чью хо'лодно. | Por la noche hace frío. | الجَوّ بَارِد فِي اللَّيْل. | 夜は寒いです。 | よるはさむいです。
# church
pr_welcome | Welcome to our church. | Добро' пожа'ловать в на'шу це'рковь. | Bienvenido a nuestra iglesia. | أَهْلًا بِكَ فِي كَنِيسَتِنَا. | 私たちの教会へようこそ。 | わたしたちのきょうかいへようこそ。
pr_quiet | It is quiet and peaceful here. | Здесь ти'хо и споко'йно. | Aquí hay calma y paz. | الهُدُوء وَالسَّلَام هُنَا. | ここは静かで平和です。 | ここはしずかでへいわです。
pr_candle_q | Would you like to light a candle? | Хоти'те заже'чь свечу'? | ¿Quiere encender una vela? | هَلْ تُرِيدُ أَنْ تُشْعِلَ شَمْعَة؟ | ろうそくをともしますか。 | ろうそくをともしますか。
pr_candle_ok | Thank you. May it bring peace. | Спаси'бо. Пусть она' принесёт мир. | Gracias. Que traiga paz. | شُكْرًا. لِتَجْلِبَ السَّلَام. | ありがとう。平和をもたらしますように。 | ありがとう。へいわをもたらしますように。
pr_sing_q | Would you like to hear the organ? | Хоти'те послу'шать о'рган? | ¿Quiere escuchar el órgano? | هَلْ تُرِيدُ أَنْ تَسْتَمِعَ إِلَى الأُرْغُن؟ | オルガンを聞きますか。 | オルガンをききますか。
pr_bless | Peace be with you. | Мир вам. | La paz sea contigo. | السَّلَامُ عَلَيْك. | あなたに平和がありますように。 | あなたにへいわがありますように。
og_play | I play every Sunday. | Я игра'ю ка'ждое воскресе'нье. | Toco todos los domingos. | أَعْزِفُ كُلَّ يَوْمِ أَحَد. | 毎週日曜日に弾いています。 | まいしゅうにちようびにひいています。
og_music_q | Do you like music? | Ты лю'бишь му'зыку? | ¿Te gusta la música? | هَلْ تُحِبُّ المُوسِيقَى؟ | 音楽は好きですか。 | おんがくはすきですか。
pa_pray | I came here to pray. | Я пришёл{/ла'} сюда' помоли'ться. | Vine aquí a rezar. | جِئْتُ إِلَى هُنَا لِلصَّلَاة. | 祈りに来ました。 | いのりにきました。
pa_bell | The bell is beautiful. | Ко'локол прекра'сный. | La campana es hermosa. | الجَرَس جَمِيل. | 鐘は美しいです。 | かねはうつくしいです。
# restaurants
ch_welcome | Welcome to my kitchen! | Добро' пожа'ловать на мою' ку'хню! | ¡Bienvenido a mi cocina! | أَهْلًا بِكَ فِي مَطْبَخِي! | 私の厨房へようこそ！ | わたしのちゅうぼうへようこそ！
ch_fresh | Everything is fresh today. | Сего'дня всё све'жее. | Hoy todo está fresco. | كُلُّ شَيْءٍ طَازَج اليَوْم. | 今日はすべて新鮮です。 | きょうはすべてしんせんです。
ch_hot | Careful, it is hot! | Осторо'жно, го'рячо! | ¡Cuidado, está caliente! | حَذَارِ، إِنَّهُ سَاخِن! | 気をつけて、熱いですよ！ | きをつけて、あついですよ！
wt_table | Please take a seat. | Пожа'луйста, сади'тесь. | Por favor, siéntese. | تَفَضَّلْ بِالجُلُوس. | どうぞお座りください。 | どうぞおすわりください。
wt_bill | Here is your bill. | Вот ваш счёт. | Aquí tiene la cuenta. | تَفَضَّلْ حِسَابُك. | お会計です。 | おかいけいです。
wt_enjoy | Enjoy your meal! | Прия'тного аппети'та! | ¡Buen provecho! | بِالهَنَاء وَالشِّفَاء! | ごゆっくりどうぞ！ | ごゆっくりどうぞ！
wt_ready | Are you ready to order? | Вы гото'вы сде'лать зака'з? | ¿Está listo para pedir? | هَلْ أَنْتَ جَاهِزٌ لِلطَّلَب؟ | ご注文はお決まりですか。 | ごちゅうもんはおきまりですか。
need_food_here | First order something, then eat at a table. | Снача'ла закажи'те что'-нибудь, пото'м е'шьте за сто'ликом. | Primero pida algo y luego coma en una mesa. | اطْلُبْ شَيْئًا أَوَّلًا ثُمَّ كُلْ عَلَى الطَّاوِلَة. | まず注文して、テーブルで食べてください。 | まずちゅうもんして、テーブルでたべてください。
# short replies
like_it_here | I like it here. | Мне здесь нра'вится. | Me gusta estar aquí. | يُعْجِبُنِي المَكَان هُنَا. | ここが好きです。 | ここがすきです。
"""
