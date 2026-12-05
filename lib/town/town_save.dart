import 'dart:convert';
import 'dart:math';

import 'package:shared_preferences/shared_preferences.dart';

import 'town_srs.dart';

/// Everything about one learner's town in one language.
class TownSave {
  TownSave();

  String name = 'Alex';

  /// Which forms to say about oneself where the language has them (Russian past tense, Spanish and
  /// Arabic "sitting").
  bool female = false;

  /// Which of the three characters (player0, player1, player2).
  int look = 0;

  String map = 'town';
  int x = 7;
  int y = 9;
  String dir = 'd';

  int money = 20;
  final Set<String> tools = {};
  bool bikeOn = false;

  /// Food and fish carried, by item id.
  final Map<String, int> bag = {};

  /// Furniture owned (placed or not), by id.
  final Map<String, int> furniture = {};

  /// slot id -> furniture id
  final Map<String, String> placed = {};
  int houseLevel = 1;

  /// npc id -> friendship points
  final Map<String, int> friendship = {};

  /// "npc|topic" -> game day on which it last counted
  final Map<String, int> topicDay = {};

  /// npc id -> game day a gift was last given
  final Map<String, int> giftDay = {};
  final Set<String> met = {};
  final Set<String> friendsAnnounced = {};

  /// concept id -> score (known at 4 and over); phrase id -> times heard
  final Map<String, int> concepts = {};
  final Map<String, int> phrases = {};
  final Set<String> seenZones = {};

  /// When each question is next due (see [TownSrs]).
  final TownSrs srs = TownSrs();

  /// Activity id -> times done, for good.
  final Map<String, int> done = {};

  /// Activities done on the current game day.
  final Set<String> todayDone = {};

  /// The day's plan: activity ids, and the ones already done.
  List<String> plan = [];
  final Set<String> planDone = {};
  int planDay = 0;
  bool planBonus = false;

  /// Game days. A new one starts when the real date changes and when you sleep.
  int day = 1;
  String dayKey = '';

  // today's work
  int swept = 0;
  final Set<String> sweptSpots = {};
  int waterDone = 0;
  String? waterColor;
  int ordersDone = 0;

  /// Cups of coffee, tea or juice bought at the café and not yet drunk.
  int cups = 0;

  /// Berry bushes picked on the current game day, as "map,x,y".
  final Set<String> pickedSpots = {};

  // XP from the town is capped per real day
  String xpDay = '';
  int xpToday = 0;

  // statistics
  int quizRight = 0;
  int quizTotal = 0;
  int fishCaught = 0;
  int totalEarned = 0;

  bool introDone = false;

  Map<String, dynamic> toJson() => {
        'v': 1,
        'name': name,
        'female': female,
        'look': look,
        'map': map,
        'x': x,
        'y': y,
        'dir': dir,
        'money': money,
        'tools': tools.toList(),
        'bikeOn': bikeOn,
        'bag': bag,
        'furniture': furniture,
        'placed': placed,
        'houseLevel': houseLevel,
        'friendship': friendship,
        'topicDay': topicDay,
        'giftDay': giftDay,
        'met': met.toList(),
        'announced': friendsAnnounced.toList(),
        'concepts': concepts,
        'phrases': phrases,
        'seenZones': seenZones.toList(),
        'srs': srs.toJson(),
        'done': done,
        'todayDone': todayDone.toList(),
        'plan': plan,
        'planDone': planDone.toList(),
        'planDay': planDay,
        'planBonus': planBonus,
        'day': day,
        'dayKey': dayKey,
        'swept': swept,
        'sweptSpots': sweptSpots.toList(),
        'waterDone': waterDone,
        'waterColor': waterColor,
        'ordersDone': ordersDone,
        'cups': cups,
        'picked': pickedSpots.toList(),
        'xpDay': xpDay,
        'xpToday': xpToday,
        'quizRight': quizRight,
        'quizTotal': quizTotal,
        'fishCaught': fishCaught,
        'totalEarned': totalEarned,
        'introDone': introDone,
      };

  static Map<String, int> _ints(Object? v) {
    final out = <String, int>{};
    if (v is Map) {
      v.forEach((k, val) {
        if (val is num) out[k.toString()] = val.toInt();
      });
    }
    return out;
  }

  static Set<String> _strings(Object? v) =>
      v is List ? v.map((e) => e.toString()).toSet() : <String>{};

  static TownSave fromJson(Map<String, dynamic> j) {
    final s = TownSave();
    s.name = (j['name'] as String?) ?? s.name;
    s.female = (j['female'] as bool?) ?? false;
    s.look = min(2, max(0, (j['look'] as num?)?.toInt() ?? 0));
    s.map = (j['map'] as String?) ?? s.map;
    s.x = (j['x'] as num?)?.toInt() ?? s.x;
    s.y = (j['y'] as num?)?.toInt() ?? s.y;
    s.dir = (j['dir'] as String?) ?? s.dir;
    s.money = (j['money'] as num?)?.toInt() ?? s.money;
    s.tools.addAll(_strings(j['tools']));
    s.bikeOn = (j['bikeOn'] as bool?) ?? false;
    s.bag.addAll(_ints(j['bag']));
    s.furniture.addAll(_ints(j['furniture']));
    final placed = j['placed'];
    if (placed is Map) {
      placed.forEach((k, v) => s.placed[k.toString()] = v.toString());
    }
    s.houseLevel = min(3, max(1, (j['houseLevel'] as num?)?.toInt() ?? 1));
    s.friendship.addAll(_ints(j['friendship']));
    s.topicDay.addAll(_ints(j['topicDay']));
    s.giftDay.addAll(_ints(j['giftDay']));
    s.met.addAll(_strings(j['met']));
    s.friendsAnnounced.addAll(_strings(j['announced']));
    s.concepts.addAll(_ints(j['concepts']));
    s.phrases.addAll(_ints(j['phrases']));
    s.seenZones.addAll(_strings(j['seenZones']));
    s.srs.load(j['srs']);
    s.done.addAll(_ints(j['done']));
    s.todayDone.addAll(_strings(j['todayDone']));
    s.plan = (j['plan'] is List) ? (j['plan'] as List).map((e) => e.toString()).toList() : <String>[];
    s.planDone.addAll(_strings(j['planDone']));
    s.planDay = (j['planDay'] as num?)?.toInt() ?? 0;
    s.planBonus = (j['planBonus'] as bool?) ?? false;
    s.day = (j['day'] as num?)?.toInt() ?? 1;
    s.dayKey = (j['dayKey'] as String?) ?? '';
    s.swept = (j['swept'] as num?)?.toInt() ?? 0;
    s.sweptSpots.addAll(_strings(j['sweptSpots']));
    s.waterDone = (j['waterDone'] as num?)?.toInt() ?? 0;
    s.waterColor = j['waterColor'] as String?;
    s.ordersDone = (j['ordersDone'] as num?)?.toInt() ?? 0;
    s.cups = (j['cups'] as num?)?.toInt() ?? 0;
    s.pickedSpots.addAll(_strings(j['picked']));
    s.xpDay = (j['xpDay'] as String?) ?? '';
    s.xpToday = (j['xpToday'] as num?)?.toInt() ?? 0;
    s.quizRight = (j['quizRight'] as num?)?.toInt() ?? 0;
    s.quizTotal = (j['quizTotal'] as num?)?.toInt() ?? 0;
    s.fishCaught = (j['fishCaught'] as num?)?.toInt() ?? 0;
    s.totalEarned = (j['totalEarned'] as num?)?.toInt() ?? 0;
    s.introDone = (j['introDone'] as bool?) ?? false;
    return s;
  }

  /// Words met at least once, and words known well.
  int get wordsMet => concepts.values.where((v) => v > 0).length;
  int get wordsKnown => concepts.values.where((v) => v >= knownScore).length;

  static const int knownScore = 4;
  static const int maxScore = 10;
  static const int phraseKnownHearings = 3;

  bool conceptKnown(String id) => (concepts[id] ?? 0) >= knownScore;
  bool phraseKnown(String id) => (phrases[id] ?? 0) >= phraseKnownHearings;
}

/// Where the saves live: one entry per language in shared preferences.
class TownStore {
  static String _key(String lang) => 'town_save_$lang';

  static Future<bool> exists(String lang) async {
    final p = await SharedPreferences.getInstance();
    return p.containsKey(_key(lang));
  }

  static Future<TownSave?> load(String lang) async {
    final p = await SharedPreferences.getInstance();
    final raw = p.getString(_key(lang));
    if (raw == null) return null;
    try {
      return TownSave.fromJson(json.decode(raw) as Map<String, dynamic>);
    } catch (_) {
      return null;
    }
  }

  static Future<void> save(String lang, TownSave s) async {
    final p = await SharedPreferences.getInstance();
    await p.setString(_key(lang), json.encode(s.toJson()));
  }

  static Future<void> erase(String lang) async {
    final p = await SharedPreferences.getInstance();
    await p.remove(_key(lang));
  }
}
