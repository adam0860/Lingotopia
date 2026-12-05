"""Phrases of the second wave: places, conversations, café.  Same format as content_phrases.py.

    id | English | Russian | Spanish | Arabic | Japanese | Japanese reading

{masc/fem} marks a form that depends on the player's gender (Russian past tense, Spanish and Arabic
nouns and adjectives).
"""

PHRASES2 = r"""
# where we are
where_schoolyard | We are in the schoolyard. | Мы на шко'льном дворе'. | Estamos en el patio de la escuela. | نَحْنُ فِي سَاحَة المَدْرَسَة. | ここは校庭です。 | ここはこうていです。
where_field | We are on the field. | Мы на по'ле. | Estamos en el campo. | نَحْنُ فِي المَلْعَب. | ここは運動場です。 | ここはうんどうじょうです。
where_hallway | We are in the hallway. | Мы в коридо'ре. | Estamos en el pasillo. | نَحْنُ فِي الرِّوَاق. | ここは廊下です。 | ここはろうかです。
where_classroom | We are in the classroom. | Мы в кла'ссе. | Estamos en el aula. | نَحْنُ فِي الفَصْل. | ここは教室です。 | ここはきょうしつです。
where_library | We are in the library. | Мы в библиоте'ке. | Estamos en la biblioteca. | نَحْنُ فِي المَكْتَبَة. | ここは図書館です。 | ここはとしょかんです。
where_art_room | We are in the art room. | Мы в кабине'те иску'сств. | Estamos en el aula de arte. | نَحْنُ فِي غُرْفَة الفَنّ. | ここは美術室です。 | ここはびじゅつしつです。
where_cafeteria | We are in the cafeteria. | Мы в столо'вой. | Estamos en el comedor. | نَحْنُ فِي المَطْعَم المَدْرَسِيّ. | ここは食堂です。 | ここはしょくどうです。
where_gym | We are in the gym. | Мы в спортза'ле. | Estamos en el gimnasio. | نَحْنُ فِي الصَّالَة الرِّيَاضِيَّة. | ここは体育館です。 | ここはたいいくかんです。
where_cafe | We are in the café. | Мы в кафе'. | Estamos en la cafetería. | نَحْنُ فِي المَقْهَى. | ここはカフェです。 |
where_trail | We are on the trail. | Мы на тропе'. | Estamos en el sendero. | نَحْنُ عَلَى المَسَار. | ここは山道です。 | ここはやまみちです。
where_bridge | We are on the bridge. | Мы на мосту'. | Estamos en el puente. | نَحْنُ عَلَى الجِسْر. | ここは橋の上です。 | ここははしのうえです。
where_forest | We are in the forest. | Мы в лесу'. | Estamos en el bosque. | نَحْنُ فِي الغَابَة. | ここは森の中です。 | ここはもりのなかです。
where_lake | We are at the lake. | Мы у о'зера. | Estamos junto al lago. | نَحْنُ عِنْدَ البُحَيْرَة. | ここは湖です。 | ここはみずうみです。
where_lookout | We are at the lookout. | Мы на смотрово'й площа'дке. | Estamos en el mirador. | نَحْنُ عِنْدَ نُقْطَة المُرَاقَبَة. | ここは展望台です。 | ここはてんぼうだいです。
# the café
need_order | Order something first, please. | Снача'ла закажи'те что-нибу'дь, пожа'луйста. | Primero pide algo, por favor. | اطْلُبْ شَيْئًا أَوَّلًا مِنْ فَضْلِك. | 先に注文してください。 | さきにちゅうもんしてください。
order_done | Here is your coffee. Enjoy! | Вот ваш ко'фе. Прия'тного! | Aquí tienes tu café. ¡Que aproveche! | تَفَضَّل قَهْوَتَك. بِالهَنَاءِ! | コーヒーをどうぞ。 |
no_money | You don't have enough money. | У вас не хвата'ет де'нег. | No tienes suficiente dinero. | لَيْسَ مَعَك مَالٌ كَافٍ. | お金が足りません。 | おかねがたりません。
already_picked | There are no berries left today. | Сего'дня я'год бо'льше нет. | Hoy ya no quedan bayas. | لَا تُوجَدُ تُوتٌ آخَر اليَوْم. | 今日はもうベリーがありません。 | きょうはもうベリーがありません。
berries_got | You picked some berries! | Вы собра'ли не'сколько я'год! | ¡Has recogido unas bayas! | قَطَفْتَ بَعْضَ التُّوت! | ベリーをつみました！ |
ba_order_q | What would you like to drink? | Что вы бу'дете пить? | ¿Qué quieres tomar? | مَاذَا تُرِيدُ أَنْ تَشْرَب؟ | 何を飲みますか。 | なにをのみますか。
want_coffee | I'd like a coffee, please. | Ко'фе, пожа'луйста. | Un café, por favor. | قَهْوَة، مِنْ فَضْلِك. | コーヒーをお願いします。 | コーヒーをおねがいします。
want_tea | I'd like a tea, please. | Чай, пожа'луйста. | Un té, por favor. | شَاي، مِنْ فَضْلِك. | お茶をお願いします。 | おちゃをおねがいします。
want_juice | I'd like a juice, please. | Сок, пожа'луйста. | Un jugo, por favor. | عَصِير، مِنْ فَضْلِك. | ジュースをお願いします。 | ジュースをおねがいします。
ba_coming | Coming right up! | Сейча'с бу'дет! | ¡Enseguida! | حَالًا! | すぐお持ちします！ | すぐおもちします！
ba_sugar_q | With sugar or without sugar? | С са'харом и'ли без са'хара? | ¿Con azúcar o sin azúcar? | بِسُكَّر أَمْ بِدُونِ سُكَّر؟ | 砂糖は入れますか。 | さとうはいれますか。
with_sugar | With sugar, please. | С са'харом, пожа'луйста. | Con azúcar, por favor. | بِسُكَّر، مِنْ فَضْلِك. | 砂糖を入れてください。 | さとうをいれてください。
without_sugar | Without sugar, please. | Без са'хара, пожа'луйста. | Sin azúcar, por favor. | بِدُونِ سُكَّر، مِنْ فَضْلِك. | 砂糖はいりません。 | さとうはいりません。
ba_temp_q | Hot or cold? | Горя'чий и'ли холо'дный? | ¿Caliente o frío? | سَاخِن أَمْ بَارِد؟ | 温かいのと冷たいの、どちらですか。 | あたたかいのとつめたいの、どちらですか。
hot_please | Hot, please. | Горя'чий, пожа'луйста. | Caliente, por favor. | سَاخِن، مِنْ فَضْلِك. | 温かいのをお願いします。 | あたたかいのをおねがいします。
cold_please | Cold, please. | Холо'дный, пожа'луйста. | Frío, por favor. | بَارِد، مِنْ فَضْلِك. | 冷たいのをお願いします。 | つめたいのをおねがいします。
ba_ok | All right, got it! | Хорошо', поня'тно! | ¡Muy bien, entendido! | حَسَنًا، فَهِمْت! | かしこまりました！ |
# news stand
ns_read_q | Do you read the news? | Вы чита'ете но'вости? | ¿Lees las noticias? | هَلْ تَقْرَأُ الأَخْبَار؟ | ニュースを読みますか。 | ニュースをよみますか。
news_yes | Yes, I read the news every morning. | Да, я чита'ю но'вости ка'ждое у'тро. | Sí, leo las noticias cada mañana. | نَعَم، أَقْرَأُ الأَخْبَارَ كُلَّ صَبَاح. | はい、毎朝ニュースを読みます。 | はい、まいあさニュースをよみます。
news_no | No, I don't read the news. | Нет, я не чита'ю но'вости. | No, no leo las noticias. | لَا، لَا أَقْرَأُ الأَخْبَار. | いいえ、ニュースは読みません。 | いいえ、ニュースはよみません。
ns_good | Good! It's important to know what is happening. | Хорошо'! Ва'жно знать, что происхо'дит. | ¡Bien! Es importante saber lo que pasa. | جَيِّد! مِنَ المُهِمِّ أَنْ تَعْرِفَ مَا يَحْدُث. | いいですね！何が起きているか知ることは大切です。 | いいですね！なにがおきているかしることはたいせつです。
ns_today_q | What is in the news today? | Что сего'дня в но'востях? | ¿Qué hay en las noticias hoy? | مَاذَا فِي الأَخْبَارِ اليَوْم؟ | 今日のニュースは何ですか。 | きょうのニュースはなんですか。
news_game | Our team won the game. | На'ша кома'нда вы'играла матч. | Nuestro equipo ganó el partido. | فَازَ فَرِيقُنَا فِي المُبَارَاة. | うちのチームが試合に勝ちました。 | うちのチームがしあいにかちました。
news_rain | It will rain tomorrow. | За'втра бу'дет дождь. | Mañana va a llover. | سَتُمْطِرُ غَدًا. | 明日は雨が降ります。 | あしたはあめがふります。
news_market | There is a new market. | Откры'ли но'вый ры'нок. | Hay un mercado nuevo. | هُنَاكَ سُوقٌ جَدِيد. | 新しい市場ができました。 | あたらしいいちばができました。
ns_thanks | Interesting! Thank you for telling me. | Интере'сно! Спаси'бо, что рассказа'ли. | ¡Interesante! Gracias por contármelo. | مُثِير لِلِاهْتِمَام! شُكْرًا لِأَنَّكَ أَخْبَرْتَنِي. | おもしろいですね！教えてくれてありがとう。 | おもしろいですね！おしえてくれてありがとう。
ns_buy_q | Would you like a newspaper or a magazine? | Вам газе'ту и'ли журна'л? | ¿Quieres un periódico o una revista? | هَلْ تُرِيدُ جَرِيدَةً أَمْ مَجَلَّة؟ | 新聞と雑誌、どちらがいいですか。 | しんぶんとざっし、どちらがいいですか。
want_paper | A newspaper, please. | Газе'ту, пожа'луйста. | Un periódico, por favor. | جَرِيدَة، مِنْ فَضْلِك. | 新聞をお願いします。 | しんぶんをおねがいします。
want_magazine | A magazine, please. | Журна'л, пожа'луйста. | Una revista, por favor. | مَجَلَّة، مِنْ فَضْلِك. | 雑誌をお願いします。 | ざっしをおねがいします。
ns_enjoy | Here you go. Enjoy reading! | Вот, пожа'луйста. Прия'тного чте'ния! | Aquí tienes. ¡Disfruta de la lectura! | تَفَضَّل. قِرَاءَةً مُمْتِعَة! | どうぞ。楽しく読んでくださいね！ | どうぞ。たのしくよんでくださいね！
# pupil, teacher, school
pu_school_q | Do you like school? | Тебе' нра'вится шко'ла? | ¿Te gusta la escuela? | هَلْ تُحِبُّ المَدْرَسَة؟ | 学校は好きですか。 | がっこうはすきですか。
like_school | Yes, I like school. | Да, мне нра'вится шко'ла. | Sí, me gusta la escuela. | نَعَم، أُحِبُّ المَدْرَسَة. | はい、学校が好きです。 | はい、がっこうがすきです。
pu_subject_q | What is your favorite subject? | Како'й твой люби'мый предме'т? | ¿Cuál es tu materia favorita? | مَا مَادَّتُكَ المُفَضَّلَة؟ | 好きな教科は何ですか。 | すきなきょうかはなんですか。
subj_math | My favorite subject is math. | Мой люби'мый предме'т — матема'тика. | Mi materia favorita son las matemáticas. | مَادَّتِي المُفَضَّلَة هِيَ الرِّيَاضِيَّات. | 好きな教科は算数です。 | すきなきょうかはさんすうです。
subj_art | My favorite subject is art. | Мой люби'мый предме'т — иску'сство. | Mi materia favorita es el arte. | مَادَّتِي المُفَضَّلَة هِيَ الفَنّ. | 好きな教科は美術です。 | すきなきょうかはびじゅつです。
subj_music | My favorite subject is music. | Мой люби'мый предме'т — му'зыка. | Mi materia favorita es la música. | مَادَّتِي المُفَضَّلَة هِيَ المُوسِيقَى. | 好きな教科は音楽です。 | すきなきょうかはおんがくです。
subj_history | My favorite subject is history. | Мой люби'мый предме'т — исто'рия. | Mi materia favorita es la historia. | مَادَّتِي المُفَضَّلَة هِيَ التَّارِيخ. | 好きな教科は歴史です。 | すきなきょうかはれきしです。
pu_cool | Cool! Mine is science. | Кру'то! А мой — нау'ка. | ¡Genial! La mía es la ciencia. | رَائِع! أَمَّا مَادَّتِي فَهِيَ العُلُوم. | いいですね！私は理科が好きです。 | いいですね！わたしはりかがすきです。
hw_q | Did you do your homework? | Ты сде'лал{/а} дома'шнее зада'ние? | ¿Hiciste la tarea? | هَلْ أَنْجَزْتَ وَاجِبَك؟ | 宿題をしましたか。 | しゅくだいをしましたか。
hw_yes | Yes, I did my homework. | Да, я сде'лал{/а} дома'шнее зада'ние. | Sí, hice la tarea. | نَعَم، أَنْجَزْتُ وَاجِبِي. | はい、宿題をしました。 | はい、しゅくだいをしました。
hw_no | No, I haven't done it yet. | Нет, я ещё не сде'лал{/а}. | No, todavía no la he hecho. | لَا، لَمْ أُنْجِزْهُ بَعْد. | いいえ、まだしていません。 |
hw_good | Well done! | Молодцы'! | ¡Bien hecho! | أَحْسَنْت! | よくできました！ |
hw_pity | Oh no! Do it soon. | Ой! Сде'лай его' ско'ро. | ¡Ay, no! Hazla pronto. | يَا لَلْأَسَف! أَنْجِزْهُ قَرِيبًا. | あらら！早くやりましょう。 | あらら！はやくやりましょう。
te_subject_q | What are we studying today? | Что мы сего'дня изуча'ем? | ¿Qué estudiamos hoy? | مَاذَا نَدْرُسُ اليَوْم؟ | 今日は何を勉強しますか。 | きょうはなにをべんきょうしますか。
study_math | We are studying math. | Мы изуча'ем матема'тику. | Estudiamos matemáticas. | نَدْرُسُ الرِّيَاضِيَّات. | 算数を勉強します。 | さんすうをべんきょうします。
study_history | We are studying history. | Мы изуча'ем исто'рию. | Estudiamos historia. | نَدْرُسُ التَّارِيخ. | 歴史を勉強します。 | れきしをべんきょうします。
study_science | We are studying science. | Мы изуча'ем нау'ку. | Estudiamos ciencias. | نَدْرُسُ العُلُوم. | 理科を勉強します。 | りかをべんきょうします。
study_geography | We are studying geography. | Мы изуча'ем геогра'фию. | Estudiamos geografía. | نَدْرُسُ الجُغْرَافِيَا. | 地理を勉強します。 | ちりをべんきょうします。
te_good | Correct! Open your notebooks. | Пра'вильно! Откро'йте тетра'ди. | ¡Correcto! Abran sus cuadernos. | صَحِيح! افْتَحُوا دَفَاتِرَكُم. | そのとおり！ノートを開いてください。 | そのとおり！ノートをひらいてください。
te_exam_q | Are you ready for the exam? | Вы гото'вы к экза'мену? | ¿Estás listo para el examen? | هَلْ أَنْتَ مُسْتَعِدٌّ لِلِامْتِحَان؟ | 試験の準備はできましたか。 | しけんのじゅんびはできましたか。
ready_yes | Yes, I'm ready. | Да, я гото'в{/а}. | Sí, estoy list{o/a}. | نَعَم، أَنَا {مُسْتَعِد/مُسْتَعِدَّة}. | はい、準備できました。 | はい、じゅんびできました。
ready_no | No, I need more practice. | Нет, мне ну'жно ещё поучи'ться. | No, necesito practicar más. | لَا، أَحْتَاجُ إِلَى مَزِيدٍ مِنَ التَّدْرِيب. | いいえ、もっと練習が必要です。 | いいえ、もっとれんしゅうがひつようです。
te_luck | Good luck! | Уда'чи! | ¡Buena suerte! | بِالتَّوْفِيق! | がんばってください！ |
te_practice | Then practice more! | Тогда' занима'йтесь бо'льше! | ¡Entonces practica más! | إِذَنْ تَدَرَّبْ أَكْثَر! | では、もっと練習しましょう！ | では、もっとれんしゅうしましょう！
studied_q | Did you study today? | Ты сего'дня занима'л{ся/ась}? | ¿Estudiaste hoy? | هَلْ دَرَسْتَ اليَوْم؟ | 今日は勉強しましたか。 | きょうはべんきょうしましたか。
studied_yes | Yes, I studied today. | Да, я сего'дня занима'л{ся/ась}. | Sí, hoy estudié. | نَعَم، دَرَسْتُ اليَوْم. | はい、今日は勉強しました。 | はい、きょうはべんきょうしました。
studied_no | Not yet. | Ещё нет. | Todavía no. | لَيْسَ بَعْد. | まだです。 |
# librarian
li_read_q | What do you like to read? | Что вы лю'бите чита'ть? | ¿Qué te gusta leer? | مَاذَا تُحِبُّ أَنْ تَقْرَأ؟ | 何を読むのが好きですか。 | なにをよむのがすきですか。
read_books | I like to read books. | Я люблю' чита'ть кни'ги. | Me gusta leer libros. | أُحِبُّ قِرَاءَةَ الكُتُب. | 本を読むのが好きです。 | ほんをよむのがすきです。
read_stories | I like to read stories. | Я люблю' чита'ть расска'зы. | Me gusta leer cuentos. | أُحِبُّ قِرَاءَةَ القِصَص. | お話を読むのが好きです。 | おはなしをよむのがすきです。
read_news | I like to read the news. | Я люблю' чита'ть но'вости. | Me gusta leer las noticias. | أُحِبُّ قِرَاءَةَ الأَخْبَار. | ニュースを読むのが好きです。 | ニュースをよむのがすきです。
li_nice | Wonderful! Reading is very important. | Чуде'сно! Чте'ние о'чень ва'жно. | ¡Maravilloso! Leer es muy importante. | رَائِع! القِرَاءَةُ مُهِمَّةٌ جِدًّا. | すばらしい！読書はとても大切です。 | すばらしい！どくしょはとてもたいせつです。
li_quiet | Shh! Please be quiet in the library. | Тс-с! Пожа'луйста, ти'ше в библиоте'ке. | ¡Chis! Silencio en la biblioteca, por favor. | هُدُوءًا! مِنْ فَضْلِكَ فِي المَكْتَبَة. | しーっ！図書館では静かにしてください。 | しーっ！としょかんではしずかにしてください。
li_borrow_q | Would you like to borrow a book? | Хоти'те взять кни'гу? | ¿Quieres llevarte un libro? | هَلْ تُرِيدُ أَنْ تَسْتَعِيرَ كِتَابًا؟ | 本を借りますか。 | ほんをかりますか。
li_here | Here is a good book for you. | Вот хоро'шая кни'га для вас. | Aquí tienes un buen libro. | هَذَا كِتَابٌ جَيِّدٌ لَك. | いい本がありますよ。 | いいほんがありますよ。
li_asyou | As you like. Come again! | Как хоти'те. Приходи'те ещё! | Como quieras. ¡Vuelve pronto! | كَمَا تُرِيد. تَعَالَ مَرَّةً أُخْرَى! | わかりました。また来てくださいね。 | わかりました。またきてくださいね。
li_when_q | When do you read? | Когда' вы чита'ете? | ¿Cuándo lees? | مَتَى تَقْرَأ؟ | いつ読みますか。 | いつよみますか。
read_morning | I read in the morning. | Я чита'ю у'тром. | Leo por la mañana. | أَقْرَأُ فِي الصَّبَاح. | 朝に読みます。 | あさによみます。
read_evening | I read in the evening. | Я чита'ю ве'чером. | Leo por la tarde. | أَقْرَأُ فِي المَسَاء. | 夜に読みます。 | よるによみます。
# coach and sports
co_sport_q | What sport do you like? | Каки'м спо'ртом вы лю'бите занима'ться? | ¿Qué deporte te gusta? | أَيَّ رِيَاضَةٍ تُحِبّ؟ | どんなスポーツが好きですか。 | どんなスポーツがすきですか。
like_soccer | I like soccer. | Я люблю' футбо'л. | Me gusta el fútbol. | أُحِبُّ كُرَةَ القَدَم. | サッカーが好きです。 | サッカーがすきです。
like_basketball | I like basketball. | Я люблю' баскетбо'л. | Me gusta el baloncesto. | أُحِبُّ كُرَةَ السَّلَّة. | バスケットボールが好きです。 | バスケットボールがすきです。
like_tennis | I like tennis. | Я люблю' те'ннис. | Me gusta el tenis. | أُحِبُّ التِّنِس. | テニスが好きです。 | テニスがすきです。
like_swimming | I like swimming. | Я люблю' пла'вание. | Me gusta la natación. | أُحِبُّ السِّبَاحَة. | 水泳が好きです。 | すいえいがすきです。
co_good | Great! Sport is good for you. | Отли'чно! Спорт — э'то поле'зно. | ¡Estupendo! El deporte es bueno para ti. | رَائِع! الرِّيَاضَةُ مُفِيدَةٌ لَك. | いいですね！スポーツは体にいいですよ。 | いいですね！スポーツはからだにいいですよ。
co_team_q | Do you play on a team? | Вы игра'ете в кома'нде? | ¿Juegas en un equipo? | هَلْ تَلْعَبُ فِي فَرِيق؟ | チームに入っていますか。 | チームにはいっていますか。
team_yes | Yes, I play on a team. | Да, я игра'ю в кома'нде. | Sí, juego en un equipo. | نَعَم، أَلْعَبُ فِي فَرِيق. | はい、チームに入っています。 | はい、チームにはいっています。
team_no | No, I play alone. | Нет, я игра'ю оди'н. | No, juego solo. | لَا، أَلْعَبُ وَحْدِي. | いいえ、一人でします。 | いいえ、ひとりでします。
co_teamwork | Excellent! Teamwork is important. | Превосхо'дно! Рабо'та в кома'нде — э'то ва'жно. | ¡Excelente! El trabajo en equipo es importante. | مُمْتَاز! العَمَلُ الجَمَاعِيُّ مُهِمّ. | すばらしい！チームワークは大切です。 | すばらしい！チームワークはたいせつです。
co_join | Come and play with us sometime! | Приходи'те как-нибу'дь игра'ть с на'ми! | ¡Ven a jugar con nosotros algún día! | تَعَالَ وَالْعَبْ مَعَنَا يَوْمًا مَا! | 今度いっしょにやりましょう！ | こんどいっしょにやりましょう！
co_game_q | Who won the game yesterday? | Кто вчера' вы'играл в ма'тче? | ¿Quién ganó el partido ayer? | مَنْ فَازَ فِي المُبَارَاةِ أَمْسِ؟ | 昨日の試合はどちらが勝ちましたか。 | きのうのしあいはどちらがかちましたか。
game_we_won | We won! | Мы вы'играли! | ¡Ganamos! | فُزْنَا! | 勝ちました！ | かちました！
game_they_won | They won. | Вы'играли они'. | Ganaron ellos. | فَازُوا هُمْ. | 相手が勝ちました。 | あいてがかちました。
game_not_seen | I didn't watch it. | Я не смотре'л{/а}. | No lo vi. | لَمْ أُشَاهِدْهَا. | 見ていません。 | みていません。
co_next | I see. There is always the next game! | Поня'тно. Всегда' есть сле'дующий матч! | Ya veo. ¡Siempre hay otro partido! | فَهِمْت. دَائِمًا تُوجَدُ مُبَارَاةٌ أُخْرَى! | そうですか。また次の試合がありますよ！ | そうですか。またつぎのしあいがありますよ！
cs_like_q | Do you like sports? | Вы лю'бите спорт? | ¿Te gusta el deporte? | هَلْ تُحِبُّ الرِّيَاضَة؟ | スポーツは好きですか。 | スポーツはすきですか。
cs_when_q | When do you play sports? | Когда' вы занима'етесь спо'ртом? | ¿Cuándo haces deporte? | مَتَى تُمَارِسُ الرِّيَاضَة؟ | いつスポーツをしますか。 |
play_morning | I play in the morning. | Я занима'юсь спо'ртом у'тром. | Hago deporte por la mañana. | أُمَارِسُ الرِّيَاضَةَ فِي الصَّبَاح. | 朝にします。 | あさにします。
play_evening | I play in the evening. | Я занима'юсь спо'ртом ве'чером. | Hago deporte por la tarde. | أُمَارِسُ الرِّيَاضَةَ فِي المَسَاء. | 夜にします。 | よるにします。
play_weekend | I play on the weekend. | Я занима'юсь спо'ртом в выходны'е. | Hago deporte el fin de semana. | أُمَارِسُ الرِّيَاضَةَ فِي عُطْلَةِ الأُسْبُوع. | 週末にします。 | しゅうまつにします。
# hiker
hi_hike_q | Do you like hiking? | Вы лю'бите похо'ды? | ¿Te gusta hacer senderismo? | هَلْ تُحِبُّ التَّنَزُّه فِي الجِبَال؟ | ハイキングは好きですか。 | ハイキングはすきですか。
like_hiking | Yes, I like hiking. | Да, я люблю' похо'ды. | Sí, me gusta el senderismo. | نَعَم، أُحِبُّ التَّنَزُّه. | はい、ハイキングが好きです。 | はい、ハイキングがすきです。
hi_try | Try it! The forest is beautiful. | Попро'буйте! В лесу' о'чень краси'во. | ¡Pruébalo! El bosque es precioso. | جَرِّبْ! الغَابَةُ جَمِيلَة. | ぜひやってみて！森はきれいですよ。 | ぜひやってみて！もりはきれいですよ。
hi_see_q | What do you see in the forest? | Что вы ви'дите в лесу'? | ¿Qué ves en el bosque? | مَاذَا تَرَى فِي الغَابَة؟ | 森に何が見えますか。 | もりになにがみえますか。
see_deer | I see a deer. | Я ви'жу оле'ня. | Veo un ciervo. | أَرَى غَزَالًا. | 鹿が見えます。 | しかがみえます。
see_squirrel | I see a squirrel. | Я ви'жу бе'лку. | Veo una ardilla. | أَرَى سِنْجَابًا. | リスが見えます。 | リスがみえます。
hi_yes | Yes! Be quiet, don't scare them. | Да! Ти'ше, не спугни'те их. | ¡Sí! Silencio, no los asustes. | نَعَم! اهْدَأْ، لَا تُخِفْهُم. | そうです！静かに、驚かさないで。 | そうです！しずかに、おどろかさないで。
weather_q | How is the weather today? | Кака'я сего'дня пого'да? | ¿Qué tiempo hace hoy? | كَيْفَ الطَّقْسُ اليَوْم؟ | 今日の天気はどうですか。 | きょうのてんきはどうですか。
weather_sunny | It's sunny today. | Сего'дня со'лнечно. | Hoy hace sol. | الجَوُّ مُشْمِسٌ اليَوْم. | 今日は晴れです。 | きょうははれです。
weather_cloudy | It's cloudy today. | Сего'дня о'блачно. | Hoy está nublado. | الجَوُّ غَائِمٌ اليَوْم. | 今日はくもりです。 | きょうはくもりです。
weather_rainy | It's rainy today. | Сего'дня дождли'во. | Hoy llueve. | الجَوُّ مُمْطِرٌ اليَوْم. | 今日は雨です。 | きょうはあめです。
winter_q | What is the weather like in winter? | Кака'я пого'да зимо'й? | ¿Qué tiempo hace en invierno? | كَيْفَ الطَّقْسُ فِي الشِّتَاء؟ | 冬の天気はどうですか。 | ふゆのてんきはどうですか。
winter_cold | In winter it is cold. | Зимо'й хо'лодно. | En invierno hace frío. | فِي الشِّتَاءِ يَكُونُ الجَوُّ بَارِدًا. | 冬は寒いです。 | ふゆはさむいです。
winter_snow | In winter it snows. | Зимо'й идёт снег. | En invierno nieva. | فِي الشِّتَاءِ يَتَسَاقَطُ الثَّلْج. | 冬は雪が降ります。 | ふゆはゆきがふります。
summer_hot | In summer it is hot. | Ле'том жа'рко. | En verano hace calor. | فِي الصَّيْفِ يَكُونُ الجَوُّ حَارًّا. | 夏は暑いです。 | なつはあついです。
tomorrow_sunny | Tomorrow it will be sunny. | За'втра бу'дет со'лнечно. | Mañana hará sol. | سَيَكُونُ الجَوُّ مُشْمِسًا غَدًا. | 明日は晴れます。 | あしたははれます。
tomorrow_rain | Tomorrow it will rain. | За'втра бу'дет дождь. | Mañana lloverá. | سَتُمْطِرُ غَدًا. | 明日は雨が降ります。 | あしたはあめがふります。
# small talk: work
cw_what_q | What do you do for work? | Кем вы рабо'таете? | ¿En qué trabajas? | مَاذَا تَعْمَلُ؟ | お仕事は何ですか。 | おしごとはなんですか。
work_doctor | I am a doctor. | Я врач. | Soy médic{o/a}. | أَنَا {طَبِيب/طَبِيبَة}. | 医者です。 | いしゃです。
work_cook | I am a cook. | Я по'вар. | Soy cociner{o/a}. | أَنَا {طَبَّاخ/طَبَّاخَة}. | 料理人です。 | りょうりにんです。
work_driver | I am a driver. | Я води'тель. | Soy conductor{/a}. | أَنَا {سَائِق/سَائِقَة}. | 運転手です。 | うんてんしゅです。
work_artist | I am an artist. | Я худо'жни{к/ца}. | Soy artista. | أَنَا {فَنَّان/فَنَّانَة}. | 芸術家です。 | げいじゅつかです。
cw_nice | Interesting! That is a good job. | Интере'сно! Хоро'шая рабо'та. | ¡Interesante! Es un buen trabajo. | مُثِير لِلِاهْتِمَام! عَمَلٌ جَيِّد. | おもしろいですね！いいお仕事ですね。 | おもしろいですね！いいおしごとですね。
cw_like_q | Do you like your job? | Вам нра'вится ва'ша рабо'та? | ¿Te gusta tu trabajo? | هَلْ يُعْجِبُكَ عَمَلُك؟ | お仕事は好きですか。 | おしごとはすきですか。
job_like | Yes, I like my job. | Да, мне нра'вится моя' рабо'та. | Sí, me gusta mi trabajo. | نَعَم، يُعْجِبُنِي عَمَلِي. | はい、仕事が好きです。 | はい、しごとがすきです。
job_hard | It is hard, but good. | Э'то тру'дно, но хорошо'. | Es difícil, pero bueno. | صَعْبٌ وَلَكِنَّهُ جَيِّد. | 大変ですが、いい仕事です。 | たいへんですが、いいしごとです。
cw_hard | I understand. Good work is always hard. | Понима'ю. Хоро'шая рабо'та всегда' тру'дная. | Lo entiendo. El buen trabajo siempre es difícil. | أَفْهَمُ. العَمَلُ الجَيِّدُ صَعْبٌ دَائِمًا. | わかります。いい仕事はいつも大変です。 | わかります。いいしごとはいつもたいへんです。
# small talk: news
cn_heard_q | Did you hear the news today? | Вы слы'шали сего'дня но'вости? | ¿Has oído las noticias hoy? | هَلْ سَمِعْتَ الأَخْبَارَ اليَوْم؟ | 今日のニュースを聞きましたか。 | きょうのニュースをききましたか。
news_heard | Yes, I read it this morning. | Да, я прочита'л{/а} сего'дня у'тром. | Sí, lo leí esta mañana. | نَعَم، قَرَأْتُهَا هَذَا الصَّبَاح. | はい、今朝読みました。 | はい、けさよみました。
news_notheard | No, I didn't hear anything. | Нет, я ничего' не слы'шал{/а}. | No, no he oído nada. | لَا، لَمْ أَسْمَعْ شَيْئًا. | いいえ、何も聞いていません。 | いいえ、なにもきいていません。
cn_tell | Good! Tell me what you read. | Хорошо'! Расскажи'те, что вы прочита'ли. | ¡Bien! Cuéntame lo que leíste. | جَيِّد! أَخْبِرْنِي بِمَا قَرَأْت. | いいですね！何を読んだか教えてください。 | いいですね！なにをよんだかおしえてください。
cn_nothing | Don't worry. Nothing important happened. | Не беспоко'йтесь. Ничего' ва'жного не случи'лось. | No te preocupes. No pasó nada importante. | لَا تَقْلَق. لَمْ يَحْدُثْ شَيْءٌ مُهِمّ. | 心配ありません。大きなことは何もありませんでした。 | しんぱいありません。おおきなことはなにもありませんでした。
cn_tomorrow_q | What will the weather be like tomorrow? | Кака'я за'втра бу'дет пого'да? | ¿Qué tiempo hará mañana? | كَيْفَ سَيَكُونُ الطَّقْسُ غَدًا؟ | 明日の天気はどうですか。 | あしたのてんきはどうですか。
# small talk: yesterday and tomorrow
cy_q | What did you do yesterday? | Что вы де'лали вчера'? | ¿Qué hiciste ayer? | مَاذَا فَعَلْتَ أَمْسِ؟ | 昨日は何をしましたか。 | きのうはなにをしましたか。
yday_park | Yesterday I walked in the park. | Вчера' я гуля'л{/а} в па'рке. | Ayer paseé por el parque. | أَمْسِ تَمَشَّيْتُ فِي الحَدِيقَة. | 昨日は公園を歩きました。 | きのうはこうえんをあるきました。
yday_cook | Yesterday I cooked dinner. | Вчера' я гото'вил{/а} у'жин. | Ayer cociné la cena. | أَمْسِ طَبَخْتُ العَشَاء. | 昨日は夕食を作りました。 | きのうはゆうしょくをつくりました。
yday_read | Yesterday I read a book. | Вчера' я чита'л{/а} кни'гу. | Ayer leí un libro. | أَمْسِ قَرَأْتُ كِتَابًا. | 昨日は本を読みました。 | きのうはほんをよみました。
cy_nice | That sounds nice! | Звучи'т здо'рово! | ¡Qué bien suena! | يَبْدُو جَمِيلًا! | いいですね！ |
cy2_q | Did you sleep well last night? | Вы хорошо' спа'ли но'чью? | ¿Dormiste bien anoche? | هَلْ نِمْتَ جَيِّدًا البَارِحَة؟ | 昨夜はよく眠れましたか。 | さくやはよくねむれましたか。
slept_well | Yes, I slept well. | Да, я хорошо' спа'л{/а}. | Sí, dormí bien. | نَعَم، نِمْتُ جَيِّدًا. | はい、よく眠れました。 | はい、よくねむれました。
slept_badly | No, I slept badly. | Нет, я пло'хо спа'л{/а}. | No, dormí mal. | لَا، نِمْتُ نَوْمًا سَيِّئًا. | いいえ、よく眠れませんでした。 | いいえ、よくねむれませんでした。
ct_q | What are you going to do tomorrow? | Что вы бу'дете де'лать за'втра? | ¿Qué vas a hacer mañana? | مَاذَا سَتَفْعَلُ غَدًا؟ | 明日は何をしますか。 | あしたはなにをしますか。
tom_fish | Tomorrow I will go fishing. | За'втра я пойду' на ры'бную ло'влю. | Mañana iré a pescar. | غَدًا سَأَذْهَبُ لِصَيْدِ السَّمَك. | 明日は釣りに行きます。 | あしたはつりにいきます。
tom_friends | Tomorrow I will visit friends. | За'втра я пойду' в го'сти к друзья'м. | Mañana visitaré a mis amigos. | غَدًا سَأَزُورُ أَصْدِقَائِي. | 明日は友達に会います。 | あしたはともだちにあいます。
tom_work | Tomorrow I will work. | За'втра я бу'ду рабо'тать. | Mañana trabajaré. | غَدًا سَأَعْمَل. | 明日は仕事をします。 | あしたはしごとをします。
ct_plan | That sounds like a good plan! | Хоро'ший план! | ¡Suena como un buen plan! | يَبْدُو كَخُطَّةٍ جَيِّدَة! | いい計画ですね！ | いいけいかくですね！
ct2_q | What are you going to do this evening? | Что вы бу'дете де'лать сего'дня ве'чером? | ¿Qué vas a hacer esta tarde? | مَاذَا سَتَفْعَلُ هَذَا المَسَاء؟ | 今晩は何をしますか。 | こんばんはなにをしますか。
eve_cook | This evening I will cook. | Сего'дня ве'чером я бу'ду гото'вить. | Esta tarde voy a cocinar. | هَذَا المَسَاءَ سَأَطْبُخ. | 今晩は料理をします。 | こんばんはりょうりをします。
eve_tv | This evening I will watch TV. | Сего'дня ве'чером я бу'ду смотре'ть телеви'зор. | Esta tarde voy a ver la tele. | هَذَا المَسَاءَ سَأُشَاهِدُ التِّلْفَاز. | 今晩はテレビを見ます。 | こんばんはテレビをみます。
eve_walk | This evening I will go for a walk. | Сего'дня ве'чером я пойду' гуля'ть. | Esta tarde voy a dar un paseo. | هَذَا المَسَاءَ سَأَذْهَبُ لِلتَّنَزُّه. | 今晩は散歩に行きます。 | こんばんはさんぽにいきます。
# small talk: family, food, free time
cf_q | Do you have a big family? | У вас больша'я семья'? | ¿Tienes una familia grande? | هَلْ عَائِلَتُكَ كَبِيرَة؟ | 大家族ですか。 | だいかぞくですか。
fam_big | Yes, my family is big. | Да, у меня' больша'я семья'. | Sí, mi familia es grande. | نَعَم، عَائِلَتِي كَبِيرَة. | はい、大家族です。 | はい、だいかぞくです。
fam_small | No, my family is small. | Нет, у меня' ма'ленькая семья'. | No, mi familia es pequeña. | لَا، عَائِلَتِي صَغِيرَة. | いいえ、家族は少ないです。 | いいえ、かぞくはすくないです。
cf2_q | Do you have a brother or a sister? | У вас есть брат и'ли сестра'? | ¿Tienes un hermano o una hermana? | هَلْ لَدَيْكَ أَخٌ أَوْ أُخْت؟ | 兄弟か姉妹はいますか。 | きょうだいかしまいはいますか。
have_brother | I have a brother. | У меня' есть брат. | Tengo un hermano. | عِنْدِي أَخ. | 兄がいます。 | あにがいます。
have_sister | I have a sister. | У меня' есть сестра'. | Tengo una hermana. | عِنْدِي أُخْت. | 姉がいます。 | あねがいます。
have_neither | No, I have neither. | Нет, у меня' нет ни бра'та, ни сестры'. | No, no tengo ninguno. | لَا، لَيْسَ عِنْدِي لَا أَخٌ وَلَا أُخْت. | いいえ、いません。 |
cf_nice | How nice! A family is a treasure. | Как здо'рово! Семья' — э'то сокро'вище. | ¡Qué bien! La familia es un tesoro. | مَا أَجْمَلَ هَذَا! العَائِلَةُ كَنْز. | いいですね！家族は宝物です。 | いいですね！かぞくはたからものです。
cfd_q | What do you eat for breakfast? | Что вы еди'те на за'втрак? | ¿Qué desayunas? | مَاذَا تَأْكُلُ فِي الإِفْطَار؟ | 朝ごはんは何を食べますか。 | あさごはんはなにをたべますか。
bf_bread | I eat bread and eggs. | Я ем хлеб и я'йца. | Como pan y huevos. | آكُلُ الخُبْزَ وَالبَيْض. | パンと卵を食べます。 | パンとたまごをたべます。
bf_rice | I eat rice. | Я ем рис. | Como arroz. | آكُلُ الأُرْز. | ご飯を食べます。 | ごはんをたべます。
bf_soup | I eat soup. | Я ем суп. | Como sopa. | آكُلُ الشُّورْبَة. | スープを飲みます。 | スープをのみます。
cfd2_q | What do you drink in the morning? | Что вы пьёте по утра'м? | ¿Qué bebes por la mañana? | مَاذَا تَشْرَبُ فِي الصَّبَاح؟ | 朝は何を飲みますか。 | あさはなにをのみますか。
drink_coffee | I drink coffee. | Я пью ко'фе. | Bebo café. | أَشْرَبُ القَهْوَة. | コーヒーを飲みます。 | コーヒーをのみます。
drink_tea | I drink tea. | Я пью чай. | Bebo té. | أَشْرَبُ الشَّاي. | お茶を飲みます。 | おちゃをのみます。
drink_juice | I drink juice. | Я пью сок. | Bebo jugo. | أَشْرَبُ العَصِير. | ジュースを飲みます。 | ジュースをのみます。
cfr_q | What do you do in your free time? | Что вы де'лаете в свобо'дное вре'мя? | ¿Qué haces en tu tiempo libre? | مَاذَا تَفْعَلُ فِي وَقْتِ فَرَاغِك؟ | 暇なときは何をしますか。 | ひまなときはなにをしますか。
free_read | I read books. | Я чита'ю кни'ги. | Leo libros. | أَقْرَأُ الكُتُب. | 本を読みます。 | ほんをよみます。
free_walk | I walk in the park. | Я гуля'ю в па'рке. | Paseo por el parque. | أَتَمَشَّى فِي الحَدِيقَة. | 公園を歩きます。 | こうえんをあるきます。
free_music | I listen to music. | Я слу'шаю му'зыку. | Escucho música. | أَسْتَمِعُ إِلَى المُوسِيقَى. | 音楽を聞きます。 | おんがくをききます。
free_sport | I play sports. | Я занима'юсь спо'ртом. | Hago deporte. | أُمَارِسُ الرِّيَاضَة. | スポーツをします。 |
cfr_nice | That sounds like fun! | Звучи'т ве'село! | ¡Suena divertido! | يَبْدُو مُمْتِعًا! | 楽しそうですね！ | たのしそうですね！
cfr2_q | Where do you like to go on the weekend? | Куда' вы лю'бите хо'дить в выходны'е? | ¿Adónde te gusta ir el fin de semana? | إِلَى أَيْنَ تُحِبُّ أَنْ تَذْهَبَ فِي عُطْلَةِ الأُسْبُوع؟ | 週末はどこに行くのが好きですか。 | しゅうまつはどこにいくのがすきですか。
go_park | On the weekend I go to the park. | В выходны'е я хожу' в парк. | El fin de semana voy al parque. | فِي عُطْلَةِ الأُسْبُوعِ أَذْهَبُ إِلَى الحَدِيقَة. | 週末は公園に行きます。 | しゅうまつはこうえんにいきます。
go_lake | On the weekend I go to the lake. | В выходны'е я хожу' на о'зеро. | El fin de semana voy al lago. | فِي عُطْلَةِ الأُسْبُوعِ أَذْهَبُ إِلَى البُحَيْرَة. | 週末は湖に行きます。 | しゅうまつはみずうみにいきます。
go_forest | On the weekend I go to the forest. | В выходны'е я хожу' в лес. | El fin de semana voy al bosque. | فِي عُطْلَةِ الأُسْبُوعِ أَذْهَبُ إِلَى الغَابَة. | 週末は森に行きます。 | しゅうまつはもりにいきます。
"""
