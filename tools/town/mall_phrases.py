"""Hand-written phrases for the mall: where we are, what shop assistants say, and the new verbs' helpers.
Same format as content_phrases2.py."""

MALL_PHRASES = r"""
# where we are
where_mall1 | We are in the mall, on the first floor. | Мы в торго'вом це'нтре, на пе'рвом этаже'. | Estamos en el centro comercial, en la planta baja. | نَحْنُ فِي المَرْكَز التِّجَارِيّ، فِي الطَّابِق الأَرْضِيّ. | ここはモールの一階です。 | ここはモールのいっかいです。
where_mall2 | We are in the mall, on the second floor. | Мы в торго'вом це'нтре, на второ'м этаже'. | Estamos en el centro comercial, en la segunda planta. | نَحْنُ فِي المَرْكَز التِّجَارِيّ، فِي الطَّابِق الثَّانِي. | ここはモールの二階です。 | ここはモールのにかいです。
where_food_court | We are in the food court. | Мы в фуд-ко'рте. | Estamos en la zona de restaurantes. | نَحْنُ فِي مَنْطَقَة المَطَاعِم. | ここはフードコートです。 |
where_arcade | We are in the arcade. | Мы в игрово'м за'ле. | Estamos en la sala de juegos. | نَحْنُ فِي صَالَة الأَلْعَاب. | ここはゲームセンターです。 |
where_shop_clothes | We are in the clothing store. | Мы в магази'не оде'жды. | Estamos en la tienda de ropa. | نَحْنُ فِي مَتْجَر المَلَابِس. | ここは服屋です。 | ここはふくやです。
where_shop_shoes | We are in the shoe store. | Мы в обувно'м магази'не. | Estamos en la zapatería. | نَحْنُ فِي مَتْجَر الأَحْذِيَة. | ここは靴屋です。 | ここはくつやです。
where_shop_electronics | We are in the electronics store. | Мы в магази'не электро'ники. | Estamos en la tienda de electrónica. | نَحْنُ فِي مَتْجَر الإِلِكْتْرُونِيَّات. | ここは電器店です。 | ここはでんきてんです。
where_shop_books | We are in the bookstore. | Мы в кни'жном магази'не. | Estamos en la librería. | نَحْنُ فِي مَتْجَر الكُتُب. | ここは本屋です。 | ここはほんやです。
where_shop_toys | We are in the toy store. | Мы в магази'не игру'шек. | Estamos en la juguetería. | نَحْنُ فِي مَتْجَر الأَلْعَاب. | ここはおもちゃ屋です。 | ここはおもちゃやです。
where_shop_sports | We are in the sports store. | Мы в спорти'вном магази'не. | Estamos en la tienda de deportes. | نَحْنُ فِي مَتْجَر الرِّيَاضَة. | ここはスポーツ店です。 | ここはスポーツてんです。
where_shop_pets | We are in the pet store. | Мы в зоомагази'не. | Estamos en la tienda de mascotas. | نَحْنُ فِي مَتْجَر الحَيَوَانَات الأَلِيفَة. | ここはペットショップです。 |
where_shop_pharmacy | We are in the pharmacy. | Мы в апте'ке. | Estamos en la farmacia. | نَحْنُ فِي الصَّيْدَلِيَّة. | ここは薬局です。 | ここはやっきょくです。
where_shop_jewelry | We are in the jewelry store. | Мы в ювели'рном магази'не. | Estamos en la joyería. | نَحْنُ فِي مَتْجَر المُجَوْهَرَات. | ここは宝石店です。 | ここはほうせきてんです。
where_shop_home | We are in the home store. | Мы в магази'не для до'ма. | Estamos en la tienda de hogar. | نَحْنُ فِي مَتْجَر مُسْتَلْزَمَات المَنْزِل. | ここは雑貨屋です。 | ここはざっかやです。
where_shop_gifts | We are in the gift shop. | Мы в магази'не пода'рков. | Estamos en la tienda de regalos. | نَحْنُ فِي مَتْجَر الهَدَايَا. | ここはギフトショップです。 |
where_shop_accessories | We are in the accessory store. | Мы в магази'не аксессуа'ров. | Estamos en la tienda de accesorios. | نَحْنُ فِي مَتْجَر الإِكْسَسُوَارَات. | ここはアクセサリー店です。 | ここはアクセサリーてんです。
where_shop_pizzeria | We are at the pizzeria. | Мы в пиццери'и. | Estamos en la pizzería. | نَحْنُ فِي مَطْعَم البِيتْزَا. | ここはピザ屋です。 | ここはピザやです。
where_shop_burgers | We are at the burger place. | Мы в бургерно'й. | Estamos en la hamburguesería. | نَحْنُ فِي مَطْعَم البَرْجَر. | ここはハンバーガー店です。 | ここはハンバーガーてんです。
where_shop_tacos | We are at the taco stand. | Мы в та'ко-ба'ре. | Estamos en el puesto de tacos. | نَحْنُ عِنْدَ كُشْك التَّاكُو. | ここはタコス屋です。 | ここはタコスやです。
where_shop_sushi | We are at the sushi bar. | Мы в су'ши-ба'ре. | Estamos en el sushi bar. | نَحْنُ فِي مَطْعَم السُّوشِي. | ここは寿司屋です。 | ここはすしやです。
where_shop_noodles | We are at the noodle house. | Мы в лапши'чной. | Estamos en la casa de fideos. | نَحْنُ فِي مَطْعَم النُّودِلْز. | ここはラーメン屋です。 | ここはラーメンやです。
where_shop_kebab | We are at the kebab house. | Мы в шашлы'чной. | Estamos en el restaurante de kebab. | نَحْنُ فِي مَطْعَم الكَبَاب. | ここはケバブ屋です。 | ここはケバブやです。
where_shop_russian | We are at the Russian restaurant. | Мы в рестора'не ру'сской ку'хни. | Estamos en el restaurante de cocina rusa. | نَحْنُ فِي المَطْعَم الرُّوسِيّ. | ここはロシア料理店です。 | ここはロシアりょうりてんです。
where_shop_sweets | We are at the sweet shop. | Мы в конди'терской. | Estamos en la pastelería. | نَحْنُ فِي مَحَلّ الحَلْوَيَات. | ここはお菓子屋です。 | ここはおかしやです。
# shop assistants
sh_welcome | Welcome! Can I help you? | Добро' пожа'ловать! Вам помо'чь? | ¡Bienvenido! ¿Puedo ayudarte? | أَهْلًا بِك! هَلْ أَسْتَطِيعُ مُسَاعَدَتَك؟ | いらっしゃいませ。何かお探しですか。 | いらっしゃいませ。なにかおさがしですか。
menu_welcome | Welcome! Here is our menu. | Добро' пожа'ловать! Вот на'ше меню'. | ¡Bienvenido! Aquí tiene nuestro menú. | أَهْلًا بِك! هَذِهِ قَائِمَتُنَا. | いらっしゃいませ。メニューをどうぞ。 |
sh_bye | Thank you! Have a nice day! | Спаси'бо! Хоро'шего дня! | ¡Gracias! ¡Que tengas un buen día! | شُكْرًا لَك! يَوْمًا سَعِيدًا! | ありがとうございました。よい一日を！ | ありがとうございました。よいいちにちを！
sh_help_q | What are you looking for? | Что вы и'щете? | ¿Qué estás buscando? | عَمَّا تَبْحَثُ؟ | 何をお探しですか。 | なにをおさがしですか。
sh_good | Of course! Right this way. | Коне'чно! Сюда', пожа'луйста. | ¡Claro! Por aquí, por favor. | بِالطَّبْع! مِنْ هُنَا، تَفَضَّل. | もちろん！こちらへどうぞ。 |
sh_more_q | Would you like anything else? | Что-нибу'дь ещё? | ¿Algo más? | هَلْ تُرِيدُ شَيْئًا آخَر؟ | ほかに何かありますか。 | ほかになにかありますか。
no_more | No, that's all, thank you. | Нет, э'то всё, спаси'бо. | No, eso es todo, gracias. | لَا، هَذَا كُلُّ شَيْء، شُكْرًا. | いいえ、以上です。ありがとう。 | いいえ、いじょうです。ありがとう。
yes_more | Yes, one more thing, please. | Да, ещё одно', пожа'луйста. | Sí, una cosa más, por favor. | نَعَم، شَيْءٌ وَاحِدٌ آخَر مِنْ فَضْلِك. | はい、もう一つお願いします。 | はい、もうひとつおねがいします。
sh_ok | Of course! | Коне'чно! | ¡Por supuesto! | بِالتَّأْكِيد! | かしこまりました！ |
cook_q | What would you like to eat? | Что вы хоти'те пое'сть? | ¿Qué quieres comer? | مَاذَا تُرِيدُ أَنْ تَأْكُل؟ | 何を食べますか。 | なにをたべますか。
cook_drink_q | And something to drink? | А что-нибу'дь попи'ть? | ¿Y algo de beber? | وَمَاذَا عَنِ الشُّرْب؟ | お飲み物はいかがですか。 | おのみものはいかがですか。
eat_item | I am eating {item}. | Я ем {item}. | Estoy comiendo {item}. | أَنَا آكُلُ {item}. | {item}を食べています。 | {item}をたべています。
drink_item | I am drinking {item}. | Я пью {item}. | Estoy bebiendo {item}. | أَنَا أَشْرَبُ {item}. | {item}を飲んでいます。 | {item}をのんでいます。
bought_item | I bought {item}. | Я купи'л{/а} {item}. | Compré {item}. | اشْتَرَيْتُ {item}. | {item}を買いました。 | {item}をかいました。
tryon_ok | It looks great on you! | Вам о'чень идёт! | ¡Te queda muy bien! | يَلِيقُ بِكَ كَثِيرًا! | とてもお似合いです！ | とてもおにあいです！
elevator_say | Going to the other floor. | Е'дем на друго'й эта'ж. | Vamos a la otra planta. | نَذْهَبُ إِلَى الطَّابِق الآخَر. | 別の階に行きます。 | べつのかいにいきます。
mall_closed | The mall is open every day. | Торго'вый центр откры'т ка'ждый день. | El centro comercial abre todos los días. | المَرْكَزُ التِّجَارِيُّ مَفْتُوحٌ كُلَّ يَوْم. | モールは毎日開いています。 | モールはまいにちあいています。
info_hello | Welcome to the mall! The food court is upstairs. | Добро' пожа'ловать в торго'вый центр! Фуд-ко'рт наверху'. | ¡Bienvenido al centro comercial! La zona de restaurantes está arriba. | أَهْلًا بِك فِي المَرْكَز التِّجَارِيّ! مَنْطَقَةُ المَطَاعِمِ فِي الأَعْلَى. | ようこそ！フードコートは上の階です。 | ようこそ！フードコートはうえのかいです。
info_q | What are you looking for in the mall? | Что вы и'щете в торго'вом це'нтре? | ¿Qué buscas en el centro comercial? | عَمَّا تَبْحَثُ فِي المَرْكَز التِّجَارِيّ؟ | モールで何をお探しですか。 | モールでなにをおさがしですか。
look_clothes | I'm looking for clothes. | Я ищу' оде'жду. | Busco ropa. | أَبْحَثُ عَنْ مَلَابِس. | 服を探しています。 | ふくをさがしています。
look_food | I'm looking for something to eat. | Я ищу', где пое'сть. | Busco algo de comer. | أَبْحَثُ عَنْ شَيْءٍ لِلْأَكْل. | 食べるところを探しています。 | たべるところをさがしています。
look_gift | I'm looking for a gift. | Я ищу' пода'рок. | Busco un regalo. | أَبْحَثُ عَنْ هَدِيَّة. | プレゼントを探しています。 | プレゼントをさがしています。
info_clothes | Clothes are on this floor, on the left. | Оде'жда на э'том этаже', слева'. | La ropa está en esta planta, a la izquierda. | المَلَابِسُ فِي هَذَا الطَّابِق، عَلَى اليَسَار. | 服はこの階の左側です。 | ふくはこのかいのひだりがわです。
info_food | The food court is on the second floor. | Фуд-ко'рт на второ'м этаже'. | La zona de restaurantes está en la segunda planta. | مَنْطَقَةُ المَطَاعِمِ فِي الطَّابِق الثَّانِي. | フードコートは二階です。 | フードコートはにかいです。
info_gift | Gifts are on the second floor. | Пода'рки на второ'м этаже'. | Los regalos están en la segunda planta. | الهَدَايَا فِي الطَّابِق الثَّانِي. | プレゼントは二階です。 | プレゼントはにかいです。
need_food | Buy some food first, please. | Снача'ла купи'те что-нибу'дь пое'сть, пожа'луйста. | Primero compra algo de comer, por favor. | اشْتَرِ شَيْئًا لِتَأْكُلَهُ أَوَّلًا مِنْ فَضْلِك. | 先に食べ物を買ってください。 | さきにたべものをかってください。
"""
