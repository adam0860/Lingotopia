"""What the learner is doing, did and is going to do: the sentences the town asks about.

Every activity has three first-person sentences:  act_<id> (I am ...ing), past_<id> (I ...ed) and
will_<id> (I am going to ...).  Many also have a place or object variant, e.g. act_walk@sidewalk
("I am walking along the sidewalk"); those are built here from the activity's verb and a place phrase,
so the three tenses always agree.

Gender: {a/b} is "a" for a masculine speaker and "b" for a feminine one (Russian past tense, Spanish and
Arabic "sitting"/"standing").  Russian stress is an apostrophe after the stressed vowel.

Line format of ACTS:   id | English | ru | es | ar | ja | ja reading
A hidden id (leading underscore) is only a verb for place variants and is never asked about.
Line format of PLACES: act@key | verb source | English | ru | es | ar | ja prefix | prefix reading
  ru/es/ar words are appended after the verb; the Japanese prefix goes before it.
"""

ACTS_NOW = """
walk | I am walking. | Я иду'. | Estoy caminando. | أَنَا أَمْشِي. | 歩いています。 | あるいています。
_walkin | I am walking. | Я хожу'. | Estoy caminando. | أَنَا أَمْشِي. | 歩いています。 | あるいています。
cross | I am crossing the street. | Я перехожу' доро'гу. | Estoy cruzando la calle. | أَنَا أَعْبُرُ الشَّارِع. | 道を渡っています。 | みちをわたっています。
stand | I am standing. | Я стою'. | Estoy de pie. | أَنَا {وَاقِف/وَاقِفَة}. | 立っています。 | たっています。
sit | I am sitting. | Я сижу'. | Estoy sentad{o/a}. | أَنَا {جَالِس/جَالِسَة}. | 座っています。 | すわっています。
sleep | I am sleeping. | Я сплю. | Estoy durmiendo. | أَنَا أَنَامُ. | 寝ています。 | ねています。
talk | I am talking. | Я говорю'. | Estoy hablando. | أَنَا أَتَحَدَّثُ. | 話しています。 | はなしています。
bike | I am riding my bike. | Я е'ду на велосипе'де. | Estoy montando en bicicleta. | أَنَا أَرْكَبُ الدَّرَّاجَة. | 自転車で走っています。 | じてんしゃではしっています。
pet | I am petting an animal. | Я гла'жу живо'тное. | Estoy acariciando a un animal. | أَنَا أُدَاعِبُ حَيَوَانًا. | 動物をなでています。 | どうぶつをなでています。
_pet | I am petting | Я гла'жу | Estoy acariciando | أَنَا أُدَاعِبُ | なでています。 | なでています。
shop | I am shopping. | Я де'лаю поку'пки. | Estoy de compras. | أَنَا أَتَسَوَّقُ. | 買い物をしています。 | かいものをしています。
fish | I am fishing. | Я ловлю' ры'бу. | Estoy pescando. | أَنَا أَصْطَادُ السَّمَك. | 魚を釣っています。 | さかなをつっています。
sweep | I am sweeping. | Я подмета'ю. | Estoy barriendo. | أَنَا أَكْنُسُ. | 掃いています。 | はいています。
water | I am watering the flowers. | Я полива'ю цветы'. | Estoy regando las flores. | أَنَا أَسْقِي الزُّهُور. | 花に水をやっています。 | はなにみずをやっています。
_water | I am watering | Я полива'ю | Estoy regando | أَنَا أَسْقِي | 水をやっています。 | みずをやっています。
hike | I am hiking. | Я иду' в похо'д. | Estoy de excursión. | أَنَا أَقُومُ بِرِحْلَة مَشْي. | ハイキングをしています。 | ハイキングをしています。
read | I am reading a book. | Я чита'ю кни'гу. | Estoy leyendo un libro. | أَنَا أَقْرَأُ كِتَابًا. | 本を読んでいます。 | ほんをよんでいます。
news | I am reading the newspaper. | Я чита'ю газе'ту. | Estoy leyendo el periódico. | أَنَا أَقْرَأُ الجَرِيدَة. | 新聞を読んでいます。 | しんぶんをよんでいます。
photo | I am taking photos. | Я фотографи'рую. | Estoy sacando fotos. | أَنَا أَلْتَقِطُ صُوَرًا. | 写真を撮っています。 | しゃしんをとっています。
pick | I am picking berries. | Я собира'ю я'годы. | Estoy recogiendo bayas. | أَنَا أَقْطِفُ التُّوت. | ベリーを摘んでいます。 | ベリーをつんでいます。
soccer | I am playing soccer. | Я игра'ю в футбо'л. | Estoy jugando al fútbol. | أَنَا أَلْعَبُ كُرَةَ القَدَم. | サッカーをしています。 | サッカーをしています。
basketball | I am playing basketball. | Я игра'ю в баскетбо'л. | Estoy jugando al baloncesto. | أَنَا أَلْعَبُ كُرَةَ السَّلَّة. | バスケットボールをしています。 | バスケットボールをしています。
cook | I am cooking. | Я гото'влю обе'д. | Estoy cocinando. | أَنَا أَطْبُخُ. | 料理をしています。 | りょうりをしています。
wash | I am washing the dishes. | Я мо'ю посу'ду. | Estoy lavando los platos. | أَنَا أَغْسِلُ الأَطْبَاق. | お皿を洗っています。 | おさらをあらっています。
tv | I am watching TV. | Я смотрю' телеви'зор. | Estoy viendo la tele. | أَنَا أُشَاهِدُ التِّلْفَاز. | テレビを見ています。 | テレビをみています。
piano | I am playing the piano. | Я игра'ю на пиани'но. | Estoy tocando el piano. | أَنَا أَعْزِفُ عَلَى البِيَانُو. | ピアノを弾いています。 | ピアノをひいています。
eat | I am eating. | Я ем. | Estoy comiendo. | أَنَا آكُلُ. | 食べています。 | たべています。
drink | I am drinking coffee. | Я пью' ко'фе. | Estoy tomando café. | أَنَا أَشْرَبُ القَهْوَة. | コーヒーを飲んでいます。 | コーヒーをのんでいます。
order | I am ordering coffee. | Я заказы'ваю ко'фе. | Estoy pidiendo café. | أَنَا أَطْلُبُ القَهْوَة. | コーヒーを注文しています。 | コーヒーをちゅうもんしています。
study | I am studying. | Я учу'сь. | Estoy estudiando. | أَنَا أَدْرُسُ. | 勉強しています。 | べんきょうしています。
write | I am writing. | Я пишу'. | Estoy escribiendo. | أَنَا أَكْتُبُ. | 書いています。 | かいています。
draw | I am drawing. | Я рису'ю. | Estoy dibujando. | أَنَا أَرْسُمُ. | 絵を描いています。 | えをかいています。
sing | I am singing. | Я пою'. | Estoy cantando. | أَنَا أُغَنِّي. | 歌っています。 | うたっています。
dine | I am having lunch. | Я обе'даю. | Estoy almorzando. | أَنَا أَتَنَاوَلُ الغَدَاء. | 昼ごはんを食べています。 | ひるごはんをたべています。
tryon | I am trying on clothes. | Я меря'ю оде'жду. | Me estoy probando ropa. | أَنَا أُجَرِّبُ مَلَابِس. | 服を試着しています。 | ふくをしちゃくしています。
escalator | I am taking the escalator. | Я е'ду на эскала'торе. | Estoy en la escalera mecánica. | أَنَا عَلَى السُّلَّم المُتَحَرِّك. | エスカレーターに乗っています。 | エスカレーターにのっています。
elevator | I am taking the elevator. | Я е'ду на ли'фте. | Estoy en el ascensor. | أَنَا فِي المِصْعَد. | エレベーターに乗っています。 | エレベーターにのっています。
arcade | I am playing video games. | Я игра'ю в видеои'гры. | Estoy jugando videojuegos. | أَنَا أَلْعَبُ أَلْعَابَ الفِيدِيُو. | ゲームをしています。 | ゲームをしています。
"""

ACTS_PAST = """
walk | I walked. | Я {шёл/шла}. | Caminé. | مَشَيْتُ. | 歩きました。 | あるきました。
_walkin | I walked. | Я ходи'л{/а}. | Caminé. | مَشَيْتُ. | 歩きました。 | あるきました。
cross | I crossed the street. | Я {перешёл/перешла'} доро'гу. | Crucé la calle. | عَبَرْتُ الشَّارِع. | 道を渡りました。 | みちをわたりました。
stand | I stood. | Я {стоя'л/стояла'}. | Estuve de pie. | وَقَفْتُ. | 立ちました。 | たちました。
sit | I sat down. | Я {се'л/се'ла}. | Me senté. | جَلَسْتُ. | 座りました。 | すわりました。
sleep | I slept. | Я {спал/спала'}. | Dormí. | نِمْتُ. | 寝ました。 | ねました。
talk | I talked. | Я {говори'л/говори'ла}. | Hablé. | تَحَدَّثْتُ. | 話しました。 | はなしました。
bike | I rode my bike. | Я {е'хал/е'хала} на велосипе'де. | Monté en bicicleta. | رَكِبْتُ الدَّرَّاجَة. | 自転車で走りました。 | じてんしゃではしりました。
pet | I petted an animal. | Я {погла'дил/погла'дила} живо'тное. | Acaricié a un animal. | دَاعَبْتُ حَيَوَانًا. | 動物をなでました。 | どうぶつをなでました。
_pet | I petted | Я {погла'дил/погла'дила} | Acaricié | دَاعَبْتُ | なでました。 | なでました。
shop | I went shopping. | Я {сходи'л/сходи'ла} за поку'пками. | Fui de compras. | تَسَوَّقْتُ. | 買い物をしました。 | かいものをしました。
fish | I fished. | Я {лови'л/лови'ла} ры'бу. | Pesqué. | اصْطَدْتُ السَّمَك. | 魚を釣りました。 | さかなをつりました。
sweep | I swept. | Я {подмёл/подмела'}. | Barrí. | كَنَسْتُ. | 掃きました。 | はきました。
water | I watered the flowers. | Я {поли'л/полила'} цветы'. | Regué las flores. | سَقَيْتُ الزُّهُور. | 花に水をやりました。 | はなにみずをやりました。
_water | I watered | Я {поли'л/полила'} | Regué | سَقَيْتُ | 水をやりました。 | みずをやりました。
hike | I went hiking. | Я {ходи'л/ходи'ла} в похо'д. | Hice una excursión. | قُمْتُ بِرِحْلَة مَشْي. | ハイキングをしました。 | ハイキングをしました。
read | I read a book. | Я {прочита'л/прочита'ла} кни'гу. | Leí un libro. | قَرَأْتُ كِتَابًا. | 本を読みました。 | ほんをよみました。
news | I read the newspaper. | Я {прочита'л/прочита'ла} газе'ту. | Leí el periódico. | قَرَأْتُ الجَرِيدَة. | 新聞を読みました。 | しんぶんをよみました。
photo | I took photos. | Я {сфотографи'ровал/сфотографи'ровала}. | Saqué fotos. | الْتَقَطْتُ صُوَرًا. | 写真を撮りました。 | しゃしんをとりました。
pick | I picked berries. | Я {собра'л/собрала'} я'годы. | Recogí bayas. | قَطَفْتُ التُّوت. | ベリーを摘みました。 | ベリーをつみました。
soccer | I played soccer. | Я {игра'л/игра'ла} в футбо'л. | Jugué al fútbol. | لَعِبْتُ كُرَةَ القَدَم. | サッカーをしました。 | サッカーをしました。
basketball | I played basketball. | Я {игра'л/игра'ла} в баскетбо'л. | Jugué al baloncesto. | لَعِبْتُ كُرَةَ السَّلَّة. | バスケットボールをしました。 | バスケットボールをしました。
cook | I cooked. | Я {пригото'вил/пригото'вила} обе'д. | Cociné. | طَبَخْتُ. | 料理をしました。 | りょうりをしました。
wash | I washed the dishes. | Я {помы'л/помы'ла} посу'ду. | Lavé los platos. | غَسَلْتُ الأَطْبَاق. | お皿を洗いました。 | おさらをあらいました。
tv | I watched TV. | Я {смотре'л/смотре'ла} телеви'зор. | Vi la tele. | شَاهَدْتُ التِّلْفَاز. | テレビを見ました。 | テレビをみました。
piano | I played the piano. | Я {игра'л/игра'ла} на пиани'но. | Toqué el piano. | عَزَفْتُ عَلَى البِيَانُو. | ピアノを弾きました。 | ピアノをひきました。
eat | I ate. | Я {съел/съе'ла}. | Comí. | أَكَلْتُ. | 食べました。 | たべました。
drink | I drank coffee. | Я {вы'пил/вы'пила} ко'фе. | Tomé café. | شَرِبْتُ القَهْوَة. | コーヒーを飲みました。 | コーヒーをのみました。
order | I ordered coffee. | Я {заказа'л/заказа'ла} ко'фе. | Pedí café. | طَلَبْتُ القَهْوَة. | コーヒーを注文しました。 | コーヒーをちゅうもんしました。
study | I studied. | Я {учи'лся/учи'лась}. | Estudié. | دَرَسْتُ. | 勉強しました。 | べんきょうしました。
write | I wrote. | Я {написа'л/написа'ла}. | Escribí. | كَتَبْتُ. | 書きました。 | かきました。
draw | I drew. | Я {нарисова'л/нарисова'ла}. | Dibujé. | رَسَمْتُ. | 絵を描きました。 | えをかきました。
sing | I sang. | Я {спел/спела'}. | Canté. | غَنَّيْتُ. | 歌いました。 | うたいました。
dine | I had lunch. | Я {пообе'дал/пообе'дала}. | Almorcé. | تَنَاوَلْتُ الغَدَاء. | 昼ごはんを食べました。 | ひるごはんをたべました。
tryon | I tried on clothes. | Я {приме'рил/приме'рила} оде'жду. | Me probé ropa. | جَرَّبْتُ مَلَابِس. | 服を試着しました。 | ふくをしちゃくしました。
escalator | I took the escalator. | Я {пое'хал/пое'хала} на эскала'торе. | Subí en la escalera mecánica. | رَكِبْتُ السُّلَّم المُتَحَرِّك. | エスカレーターに乗りました。 | エスカレーターにのりました。
elevator | I took the elevator. | Я {пое'хал/пое'хала} на ли'фте. | Subí en el ascensor. | رَكِبْتُ المِصْعَد. | エレベーターに乗りました。 | エレベーターにのりました。
arcade | I played video games. | Я {поигра'л/поигра'ла} в видеои'гры. | Jugué videojuegos. | لَعِبْتُ أَلْعَابَ الفِيدِيُو. | ゲームをしました。 | ゲームをしました。
"""

ACTS_WILL = """
walk | I am going to walk. | Я пойду'. | Voy a caminar. | سَأَمْشِي. | 歩きます。 | あるきます。
_walkin | I am going to walk. | Я похожу'. | Voy a caminar. | سَأَمْشِي. | 歩きます。 | あるきます。
cross | I am going to cross the street. | Я перейду' доро'гу. | Voy a cruzar la calle. | سَأَعْبُرُ الشَّارِع. | 道を渡ります。 | みちをわたります。
stand | I am going to stand here. | Я постою' здесь. | Voy a quedarme de pie. | سَأَقِفُ هُنَا. | ここに立ちます。 | ここにたちます。
sit | I am going to sit down. | Я ся'ду. | Voy a sentarme. | سَأَجْلِسُ. | 座ります。 | すわります。
sleep | I am going to sleep. | Я пойду' спать. | Voy a dormir. | سَأَنَامُ. | 寝ます。 | ねます。
talk | I am going to talk. | Я поговорю'. | Voy a hablar. | سَأَتَحَدَّثُ. | 話します。 | はなします。
bike | I am going to ride my bike. | Я пое'ду на велосипе'де. | Voy a montar en bicicleta. | سَأَرْكَبُ الدَّرَّاجَة. | 自転車で走ります。 | じてんしゃではしります。
pet | I am going to pet an animal. | Я погла'жу живо'тное. | Voy a acariciar a un animal. | سَأُدَاعِبُ حَيَوَانًا. | 動物をなでます。 | どうぶつをなでます。
_pet | I am going to pet | Я погла'жу | Voy a acariciar | سَأُدَاعِبُ | なでます。 | なでます。
shop | I am going to go shopping. | Я пойду' за поку'пками. | Voy a ir de compras. | سَأَتَسَوَّقُ. | 買い物をします。 | かいものをします。
fish | I am going to fish. | Я пойду' лови'ть ры'бу. | Voy a pescar. | سَأَصْطَادُ السَّمَك. | 魚を釣ります。 | さかなをつります。
sweep | I am going to sweep. | Я подмету'. | Voy a barrer. | سَأَكْنُسُ. | 掃きます。 | はきます。
water | I am going to water the flowers. | Я полью' цветы'. | Voy a regar las flores. | سَأَسْقِي الزُّهُور. | 花に水をやります。 | はなにみずをやります。
_water | I am going to water | Я полью' | Voy a regar | سَأَسْقِي | 水をやります。 | みずをやります。
hike | I am going to go hiking. | Я пойду' в похо'д. | Voy a hacer una excursión. | سَأَقُومُ بِرِحْلَة مَشْي. | ハイキングをします。 | ハイキングをします。
read | I am going to read a book. | Я почита'ю кни'гу. | Voy a leer un libro. | سَأَقْرَأُ كِتَابًا. | 本を読みます。 | ほんをよみます。
news | I am going to read the newspaper. | Я прочита'ю газе'ту. | Voy a leer el periódico. | سَأَقْرَأُ الجَرِيدَة. | 新聞を読みます。 | しんぶんをよみます。
photo | I am going to take photos. | Я сфотографи'рую. | Voy a sacar fotos. | سَأَلْتَقِطُ صُوَرًا. | 写真を撮ります。 | しゃしんをとります。
pick | I am going to pick berries. | Я соберу' я'годы. | Voy a recoger bayas. | سَأَقْطِفُ التُّوت. | ベリーを摘みます。 | ベリーをつみます。
soccer | I am going to play soccer. | Я бу'ду игра'ть в футбо'л. | Voy a jugar al fútbol. | سَأَلْعَبُ كُرَةَ القَدَم. | サッカーをします。 | サッカーをします。
basketball | I am going to play basketball. | Я бу'ду игра'ть в баскетбо'л. | Voy a jugar al baloncesto. | سَأَلْعَبُ كُرَةَ السَّلَّة. | バスケットボールをします。 | バスケットボールをします。
cook | I am going to cook. | Я пригото'влю обе'д. | Voy a cocinar. | سَأَطْبُخُ. | 料理をします。 | りょうりをします。
wash | I am going to wash the dishes. | Я помо'ю посу'ду. | Voy a lavar los platos. | سَأَغْسِلُ الأَطْبَاق. | お皿を洗います。 | おさらをあらいます。
tv | I am going to watch TV. | Я посмотрю' телеви'зор. | Voy a ver la tele. | سَأُشَاهِدُ التِّلْفَاز. | テレビを見ます。 | テレビをみます。
piano | I am going to play the piano. | Я бу'ду игра'ть на пиани'но. | Voy a tocar el piano. | سَأَعْزِفُ عَلَى البِيَانُو. | ピアノを弾きます。 | ピアノをひきます。
eat | I am going to eat. | Я пое'м. | Voy a comer. | سَآكُلُ. | 食べます。 | たべます。
drink | I am going to drink coffee. | Я вы'пью ко'фе. | Voy a tomar café. | سَأَشْرَبُ القَهْوَة. | コーヒーを飲みます。 | コーヒーをのみます。
order | I am going to order coffee. | Я закажу' ко'фе. | Voy a pedir café. | سَأَطْلُبُ القَهْوَة. | コーヒーを注文します。 | コーヒーをちゅうもんします。
study | I am going to study. | Я бу'ду учи'ться. | Voy a estudiar. | سَأَدْرُسُ. | 勉強します。 | べんきょうします。
write | I am going to write. | Я напишу'. | Voy a escribir. | سَأَكْتُبُ. | 書きます。 | かきます。
draw | I am going to draw. | Я нарису'ю. | Voy a dibujar. | سَأَرْسُمُ. | 絵を描きます。 | えをかきます。
sing | I am going to sing. | Я спою'. | Voy a cantar. | سَأُغَنِّي. | 歌います。 | うたいます。
dine | I am going to have lunch. | Я пообе'даю. | Voy a almorzar. | سَأَتَنَاوَلُ الغَدَاء. | 昼ごはんを食べます。 | ひるごはんをたべます。
tryon | I am going to try on clothes. | Я приме'рю оде'жду. | Voy a probarme ropa. | سَأُجَرِّبُ مَلَابِس. | 服を試着します。 | ふくをしちゃくします。
escalator | I am going to take the escalator. | Я пое'ду на эскала'торе. | Voy a tomar la escalera mecánica. | سَأَرْكَبُ السُّلَّم المُتَحَرِّك. | エスカレーターに乗ります。 | エスカレーターにのります。
elevator | I am going to take the elevator. | Я пое'ду на ли'фте. | Voy a tomar el ascensor. | سَأَرْكَبُ المِصْعَد. | エレベーターに乗ります。 | エレベーターにのります。
arcade | I am going to play video games. | Я поигра'ю в видеои'гры. | Voy a jugar videojuegos. | سَأَلْعَبُ أَلْعَابَ الفِيدِيُو. | ゲームをします。 | ゲームをします。
"""

# act@place | verb source | English | ru | es | ar | ja prefix | prefix reading
PLACES = """
# ---- walking out of doors
walk@sidewalk | walk | along the sidewalk | по тротуа'ру | por la acera | عَلَى الرَّصِيف | 歩道を | ほどうを
walk@path | walk | along the path | по доро'жке | por el camino | عَلَى المَمَرّ | 小道を | こみちを
walk@grass | walk | across the grass | по траве' | por el césped | عَلَى العُشْب | 芝生を | しばふを
walk@park | walk | in the park | по па'рку | por el parque | فِي الحَدِيقَة العَامَّة | 公園を | こうえんを
walk@pond | walk | around the pond | вокру'г пруда' | alrededor del estanque | حَوْلَ البِرْكَة | 池のまわりを | いけのまわりを
walk@front_yard | walk | in the front yard | по двору' | por el jardín delantero | فِي الحَدِيقَة الأَمَامِيَّة | 前庭を | まえにわを
walk@backyard | walk | in the backyard | по за'днему двору' | por el patio trasero | فِي الحَدِيقَة الخَلْفِيَّة | 裏庭を | うらにわを
walk@field | walk | on the sports field | по спорти'вному по'лю | por el campo deportivo | فِي المَلْعَب | グラウンドを | グラウンドを
walk@schoolyard | walk | in the schoolyard | по шко'льному двору' | por el patio de la escuela | فِي سَاحَة المَدْرَسَة | 校庭を | こうていを
# ---- walking indoors
walk@kitchen | _walkin | in the kitchen | по ку'хне | por la cocina | فِي المَطْبَخ | キッチンを | キッチンを
walk@living_room | _walkin | in the living room | по гости'ной | por la sala | فِي غُرْفَة الجُلُوس | リビングを | リビングを
walk@bedroom | _walkin | in the bedroom | по спа'льне | por el dormitorio | فِي غُرْفَة النَّوْم | 寝室を | しんしつを
walk@bathroom | _walkin | in the bathroom | по ва'нной | por el baño | فِي الحَمَّام | お風呂場を | おふろばを
walk@study | _walkin | in the study | по кабине'ту | por el estudio | فِي غُرْفَة المَكْتَب | 書斎を | しょさいを
walk@guest_room | _walkin | in the guest room | по гостево'й ко'мнате | por la habitación de invitados | فِي غُرْفَة الضُّيُوف | 客間を | きゃくまを
walk@store | _walkin | in the store | по магази'ну | por la tienda | فِي المَتْجَر | お店の中を | おみせのなかを
walk@cafe | _walkin | in the cafe | по кафе' | por la cafetería | فِي المَقْهَى | カフェの中を | カフェのなかを
walk@hallway | _walkin | along the hallway | по коридо'ру | por el pasillo | فِي المَمَرّ | 廊下を | ろうかを
walk@classroom | _walkin | in the classroom | по кла'ссу | por el aula | فِي الفَصْل | 教室を | きょうしつを
walk@gym | _walkin | in the gym | по спортза'лу | por el gimnasio | فِي الصَّالَة الرِّيَاضِيَّة | 体育館を | たいいくかんを
walk@library | _walkin | in the library | по библиоте'ке | por la biblioteca | فِي المَكْتَبَة | 図書館を | としょかんを
walk@cafeteria | _walkin | in the cafeteria | по столо'вой | por el comedor | فِي المَقْصِف | 食堂を | しょくどうを
# ---- hiking
hike@trail | walk | along the trail | по тропе' | por el sendero | عَلَى المَسَار | 山道を | やまみちを
hike@bridge | walk | over the bridge | по мосту' | por el puente | عَلَى الجِسْر | 橋を | はしを
hike@forest | walk | in the forest | по ле'су | por el bosque | فِي الغَابَة | 森を | もりを
# ---- biking
bike@sidewalk | bike | along the sidewalk | по тротуа'ру | por la acera | عَلَى الرَّصِيف | 歩道を | ほどうを
bike@path | bike | along the path | по доро'жке | por el camino | عَلَى المَمَرّ | 小道を | こみちを
bike@park | bike | in the park | по па'рку | por el parque | فِي الحَدِيقَة العَامَّة | 公園を | こうえんを
bike@schoolyard | bike | in the schoolyard | по шко'льному двору' | por el patio de la escuela | فِي سَاحَة المَدْرَسَة | 校庭を | こうていを
bike@trail | bike | on the trail | по тропе' | por el sendero | عَلَى المَسَار | 山道を | やまみちを
bike@grass | bike | across the grass | по траве' | por el césped | عَلَى العُشْب | 芝生を | しばふを
# ---- sitting
sit@bench | sit | on the bench | на скамье' | en el banco | عَلَى المَقْعَد | ベンチに | ベンチに
sit@sofa | sit | on the sofa | на дива'не | en el sofá | عَلَى الأَرِيكَة | ソファに | ソファに
sit@chair | sit | on the chair | на сту'ле | en la silla | عَلَى الكُرْسِيّ | いすに | いすに
sit@armchair | sit | in the armchair | в кре'сле | en el sillón | عَلَى الكُرْسِيّ المُرِيح | ひじかけいすに | ひじかけいすに
sit@school_desk | sit | at my desk | за па'ртой | en mi pupitre | فِي مَقْعَدِي | 席に | せきに
# ---- fishing
fish@pond | fish | at the pond | на пруду' | en el estanque | عِنْدَ البِرْكَة | 池で | いけで
fish@lake | fish | at the lake | на о'зере | en el lago | عِنْدَ البُحَيْرَة | 湖で | みずうみで
# ---- petting
pet@dog | _pet | the dog | соба'ку | al perro | الكَلْب | 犬を | いぬを
pet@cat | _pet | the cat | ко'шку | al gato | القِطَّة | 猫を | ねこを
pet@rabbit | _pet | the rabbit | кро'лика | al conejo | الأَرْنَب | うさぎを | うさぎを
pet@chicken | _pet | the chicken | ку'рицу | a la gallina | الدَّجَاجَة | 鶏を | にわとりを
pet@duck | _pet | the duck | у'тку | al pato | البَطَّة | アヒルを | アヒルを
pet@bird | _pet | the bird | пти'цу | al pájaro | العُصْفُور | 鳥を | とりを
pet@deer | _pet | the deer | оле'ня | al ciervo | الغَزَال | 鹿を | しかを
pet@squirrel | _pet | the squirrel | бе'лку | a la ardilla | السِّنْجَاب | リスを | リスを
# ---- watering (the colours come from FLOWER_NP)
walk@mall1 | _walkin | in the mall | по торго'вому це'нтру | por el centro comercial | فِي المَرْكَز التِّجَارِيّ | モールの中を | モールのなかを
walk@mall2 | _walkin | in the mall | по торго'вому це'нтру | por el centro comercial | فِي المَرْكَز التِّجَارِيّ | モールの中を | モールのなかを
walk@food_court | _walkin | in the food court | по фуд-ко'рту | por la zona de restaurantes | فِي مَنْطَقَة المَطَاعِم | フードコートを | フードコートを
walk@arcade | _walkin | in the arcade | по игрово'му за'лу | por la sala de juegos | فِي صَالَة الأَلْعَاب | ゲームセンターの中を | ゲームセンターのなかを
sit@food_table | sit | at the table | за сто'ликом | en la mesa | عَلَى الطَّاوِلَة | テーブルに | テーブルに
"""

# a few more fixed sentences the questions use
QUESTIONS = """
q_doing | What are you doing right now? | Что ты сейча'с де'лаешь? | ¿Qué estás haciendo ahora? | مَاذَا {تَفْعَلُ/تَفْعَلِينَ} الآن؟ | 今、何をしていますか。 | いま、なにをしていますか。
q_did | What did you just do? | Что ты то'лько что сде'лал{/а}? | ¿Qué acabas de hacer? | مَاذَا {فَعَلْتَ/فَعَلْتِ} لِلتَّوّ؟ | 今、何をしましたか。 | いま、なにをしましたか。
q_didtoday | What did you do today? | Что ты де'лал{/а} сего'дня? | ¿Qué hiciste hoy? | مَاذَا {فَعَلْتَ/فَعَلْتِ} اليَوْم؟ | 今日は何をしましたか。 | きょうはなにをしましたか。
q_will | What are you going to do? | Что ты собира'ешься де'лать? | ¿Qué vas a hacer? | مَاذَا {سَتَفْعَلُ/سَتَفْعَلِينَ}؟ | これから何をしますか。 | これからなにをしますか。
q_plan | What are you going to do today? | Что ты собира'ешься де'лать сего'дня? | ¿Qué vas a hacer hoy? | مَاذَا {سَتَفْعَلُ/سَتَفْعَلِينَ} اليَوْم؟ | 今日は何をしますか。 | きょうはなにをしますか。
plan_title | My plan for today | Мой план на сего'дня | Mi plan para hoy | خُطَّتِي لِلْيَوْم | 今日の予定 | きょうのよてい
plan_done | I did everything in my plan! | Я сде'лал{/а} всё по пла'ну! | ¡Hice todo mi plan! | أَنْجَزْتُ كُلَّ خُطَّتِي! | 予定を全部しました！ | よていをぜんぶしました！
plan_step | One more thing done! | Ещё одно' де'ло сде'лано! | ¡Una cosa más hecha! | أَنْجَزْتُ شَيْئًا آخَر! | ひとつできました！ |
"""

# the everyday pace of each activity: which questions it takes part in and how it is done in the world
# (the engine decides where each can happen; this is only the list of verbs, in teaching order)
TEACHING_ORDER = [
    "walk", "stand", "sit", "sleep", "talk", "cross", "bike", "pet", "shop", "fish", "sweep", "water",
    "eat", "drink", "cook", "wash", "tv", "read", "news", "piano", "hike", "photo", "pick", "soccer",
    "basketball", "study", "write", "draw", "sing", "order", "dine", "tryon", "arcade", "escalator", "elevator",
]


# ---- the second expansion: base, park, zoo, church and restaurants
import pw_verbs as _pw  # noqa: E402

ACTS_NOW += _pw.NOW
ACTS_PAST += _pw.PAST
ACTS_WILL += _pw.WILL
PLACES += "\n" + _pw.animal_places() + "\n"
TEACHING_ORDER += _pw.TEACHING

PLACES += """
sit@pew | sit | on a pew | на церко'вной скамье' | en un banco de la iglesia | عَلَى مَقْعَد الكَنِيسَة | 長椅子に | ながいすに
walk@avenue | walk | along the avenue | по проспе'кту | por la avenida | عَلَى الجَادَّة | 大通りを | おおどおりを
walk@base | walk | around the base | по ба'зе | por la base | فِي القَاعِدَة | 基地を | きちを
walk@parade_ground | walk | across the parade ground | по пла'цу | por la plaza de armas | فِي سَاحَة العَرْض | 練兵場を | れんぺいじょうを
walk@airfield | walk | across the airfield | по аэродро'му | por el aeródromo | فِي المَطَار العَسْكَرِيّ | 飛行場を | ひこうじょうを
walk@zoo | walk | around the zoo | по зоопа'рку | por el zoo | فِي حَدِيقَة الحَيَوَان | 動物園を | どうぶつえんを
walk@wild | walk | in the nature reserve | по запове'днику | por la reserva natural | فِي المَحْمِيَّة الطَّبِيعِيَّة | 自然保護区を | しぜんほごくを
walk@campsite | walk | around the campsite | по ке'мпингу | por el campamento | فِي المُخَيَّم | キャンプ場を | キャンプじょうを
walk@row | walk | along restaurant row | по кварта'лу рестора'нов | por la zona de restaurantes | فِي حَيّ المَطَاعِم | レストラン街を | レストランがいを
walk@church | _walkin | in the church | по це'ркви | por la iglesia | فِي الكَنِيسَة | 教会の中を | きょうかいのなかを
walk@aquarium | _walkin | in the aquarium | по аква'риуму | por el acuario | فِي حَوْض الأَسْمَاك | 水族館の中を | すいぞくかんのなかを
walk@armory | _walkin | in the armory | по оруже'йной | por la armería | فِي مُسْتَوْدَع الأَسْلِحَة | 武器庫の中を | ぶきこのなかを
walk@barracks | _walkin | in the barracks | по казарме' | por el cuartel | فِي الثَّكَنَة | 兵舎の中を | へいしゃのなかを
"""
