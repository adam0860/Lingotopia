import 'dart:convert';

/// A piece of target-language text with its reading and its English.
///
/// [reading] is the kana reading of Japanese text that has kanji; it is empty
/// for every other language. [id] is the phrase or word it came from, so the
/// game can count how often it has been met.
class Line {
  const Line(this.text, {this.reading = '', this.en = '', this.id});

  final String text;
  final String reading;
  final String en;
  final String? id;

  bool get isEmpty => text.isEmpty;
}

/// One word of the town's vocabulary.
class Concept {
  const Concept({
    required this.id,
    required this.kind,
    required this.en,
    required this.text,
    required this.reading,
    required this.order,
  });

  final String id;

  /// Group: place, household, garden, food, fish, animal, person, tool, thing, color.
  final String kind;
  final String en;
  final String text;
  final String reading;

  /// The form used after "I'd like": the same as [text] except where the
  /// language needs another case.
  final String order;
}

/// A sentence the game says.
class Phrase {
  const Phrase({
    required this.id,
    required this.en,
    required this.text,
    required this.reading,
  });

  final String id;
  final String en;
  final String text;
  final String reading;
}

/// A person who lives in town.
class TownNpc {
  const TownNpc({
    required this.id,
    required this.concept,
    required this.sprite,
    required this.name,
    required this.nameReading,
  });

  final String id;
  final String concept;
  final String sprite;
  final String name;
  final String nameReading;
}

/// One step of a conversation topic.
class TopicStep {
  const TopicStep({
    this.question,
    this.ok = const [],
    this.bad = const [],
    this.reactions = const {},
    this.reactionOk,
    this.give,
    this.say,
  });

  /// The NPC's question; null for a "give" step.
  final String? question;

  /// Replies that fit, and replies that do not.
  final List<String> ok;
  final List<String> bad;

  /// What the NPC says to a particular reply.
  final Map<String, String> reactions;

  /// What the NPC says to any fitting reply that has no reaction of its own.
  final String? reactionOk;

  /// An item the NPC hands over at this step.
  final String? give;

  /// A sentence the NPC just says, with nothing to answer.
  final String? say;
}

class ShopEntry {
  const ShopEntry({
    required this.id,
    required this.price,
    required this.icon,
    this.countable = false,
  });

  final String id;
  final int price;
  final String icon;
  final bool countable;
}

/// One shop or restaurant of the mall: who runs it, what it sells.
class MallShop {
  const MallShop({
    required this.id,
    required this.concept,
    required this.npc,
    required this.floor,
    required this.food,
    required this.items,
  });

  final String id;
  final String concept;
  final String npc;
  final int floor;

  /// A restaurant: what you buy there is eaten at a table in the food court.
  final bool food;
  final List<ShopEntry> items;
}

class FurnitureDef {
  const FurnitureDef({
    required this.id,
    required this.price,
    required this.slot,
    required this.sprite,
    required this.solid,
  });

  final String id;
  final int price;

  /// floor, wide or wall
  final String slot;
  final String sprite;
  final bool solid;
}

class ZoneInfo {
  const ZoneInfo({required this.concept, required this.where});

  final String concept;
  final String where;
}

/// Everything the town says, for one language.
class TownContent {
  TownContent._({
    required this.lang,
    required this.concepts,
    required this.phrases,
    required this.npcs,
    required this.topics,
    required this.idle,
    required this.actions,
    required this.acts,
    required this.teach,
    required this.zones,
    required this.flowers,
    required this.join,
    required this.money,
    required this.groceries,
    required this.tools,
    required this.fish,
    required this.furniture,
    required this.housePrices,
    required this.pay,
    required this.shops,
  });

  final String lang;
  final Map<String, Concept> concepts;
  final Map<String, Phrase> phrases;
  final Map<String, TownNpc> npcs;
  final Map<String, List<TopicStep>> topics;
  final List<String> idle;

  /// action id -> phrase id ("walk" -> "act_walk")
  final Map<String, String> actions;

  /// activity id -> the places and objects it has its own sentences for
  final Map<String, List<String>> acts;

  /// The activities in the order the game teaches them.
  final List<String> teach;
  final Map<String, ZoneInfo> zones;

  /// Which forms to use for the speaker: {masculine/feminine}.
  bool female = false;

  /// flower colour -> noun phrase ("the red flowers")
  final Map<String, Line> flowers;
  final String join;

  /// amount -> words
  final Map<int, Line> money;
  final List<ShopEntry> groceries;
  final List<ShopEntry> tools;
  final List<ShopEntry> fish;

  /// The mall's shops by id, and by the NPC that runs each one.
  final Map<String, MallShop> shops;
  final List<FurnitureDef> furniture;
  final Map<int, int> housePrices;
  final Map<String, int> pay;

  /// Words the town teaches.
  int get conceptCount => concepts.length;

  static TownContent parse(String raw, String lang) {
    final j = json.decode(raw) as Map<String, dynamic>;

    String pick(Map<String, dynamic> m) => (m[lang] as String?) ?? '';

    final concepts = <String, Concept>{};
    for (final c in (j['concepts'] as List)) {
      final m = c as Map<String, dynamic>;
      final t = (m['t'] as Map<String, dynamic>);
      final r = (m['r'] as Map<String, dynamic>?) ?? const <String, dynamic>{};
      final o = (m['o'] as Map<String, dynamic>?) ?? const <String, dynamic>{};
      final text = pick(t);
      concepts[m['id'] as String] = Concept(
        id: m['id'] as String,
        kind: m['kind'] as String,
        en: m['en'] as String,
        text: text,
        reading: pick(r),
        order: pick(o).isEmpty ? text : pick(o),
      );
    }

    final phrases = <String, Phrase>{};
    (j['phrases'] as Map<String, dynamic>).forEach((id, v) {
      final m = v as Map<String, dynamic>;
      phrases[id] = Phrase(
        id: id,
        en: m['en'] as String,
        text: pick(m['t'] as Map<String, dynamic>),
        reading: pick((m['r'] as Map<String, dynamic>?) ?? const <String, dynamic>{}),
      );
    });

    final npcs = <String, TownNpc>{};
    (j['npcs'] as Map<String, dynamic>).forEach((id, v) {
      final m = v as Map<String, dynamic>;
      final name = (m['name'] as Map<String, dynamic>)[lang] as List;
      npcs[id] = TownNpc(
        id: id,
        concept: m['concept'] as String,
        sprite: m['sprite'] as String,
        name: name[0] as String,
        nameReading: name.length > 1 ? name[1] as String : '',
      );
    });

    final topics = <String, List<TopicStep>>{};
    (j['topics'] as Map<String, dynamic>).forEach((id, v) {
      final steps = <TopicStep>[];
      for (final s in (v as List)) {
        final m = s as Map<String, dynamic>;
        steps.add(TopicStep(
          question: m['q'] as String?,
          ok: ((m['ok'] as List?) ?? const []).cast<String>(),
          bad: ((m['bad'] as List?) ?? const []).cast<String>(),
          reactions: ((m['re'] as Map<String, dynamic>?) ?? const <String, dynamic>{})
              .map((k, val) => MapEntry(k, val as String)),
          reactionOk: m['reOk'] as String?,
          give: m['give'] as String?,
          say: m['s'] as String?,
        ));
      }
      topics[id] = steps;
    });

    final zones = <String, ZoneInfo>{};
    (j['zones'] as Map<String, dynamic>).forEach((id, v) {
      final m = v as Map<String, dynamic>;
      zones[id] = ZoneInfo(concept: m['concept'] as String, where: m['where'] as String);
    });

    final flowers = <String, Line>{};
    (j['flowers'] as Map<String, dynamic>).forEach((color, v) {
      final m = v as Map<String, dynamic>;
      flowers[color] = Line(
        pick(m['t'] as Map<String, dynamic>),
        reading: pick((m['r'] as Map<String, dynamic>?) ?? const <String, dynamic>{}),
        en: '$color flowers',
      );
    });

    final money = <int, Line>{};
    ((j['money'] as Map<String, dynamic>)[lang] as Map<String, dynamic>).forEach((n, v) {
      final pair = v as List;
      final amount = int.parse(n);
      money[amount] = Line(
        pair[0] as String,
        reading: pair[1] as String,
        en: amount == 1 ? '1 coin' : '$amount coins',
        id: 'money:$amount',
      );
    });

    final items = j['items'] as Map<String, dynamic>;
    List<ShopEntry> entries(String key) => [
          for (final e in (items[key] as List))
            ShopEntry(
              id: (e as Map<String, dynamic>)['id'] as String,
              price: e['price'] as int,
              icon: e['icon'] as String,
              countable: (e['count'] as bool?) ?? false,
            ),
        ];

    final shops = <String, MallShop>{};
    ((j['shops'] as Map<String, dynamic>?) ?? const <String, dynamic>{}).forEach((id, v) {
      final e = v as Map<String, dynamic>;
      shops[id] = MallShop(
        id: id,
        concept: e['concept'] as String,
        npc: e['npc'] as String,
        floor: e['floor'] as int,
        food: e['food'] as bool,
        items: [
          for (final it in (e['items'] as List))
            ShopEntry(id: (it as Map<String, dynamic>)['id'] as String, price: it['price'] as int, icon: it['icon'] as String),
        ],
      );
    });

    return TownContent._(
      lang: lang,
      shops: shops,
      concepts: concepts,
      phrases: phrases,
      npcs: npcs,
      topics: topics,
      idle: (j['idle'] as List).cast<String>(),
      actions: (j['actions'] as Map<String, dynamic>).map((k, v) => MapEntry(k, v as String)),
      acts: (j['acts'] as Map<String, dynamic>).map((k, v) => MapEntry(k, (v as List).cast<String>())),
      teach: (j['teach'] as List).cast<String>(),
      zones: zones,
      flowers: flowers,
      join: ((j['join'] as Map<String, dynamic>)[lang] as String?) ?? ' ',
      money: money,
      groceries: entries('groceries'),
      tools: entries('tools'),
      fish: entries('fish'),
      furniture: [
        for (final e in (items['furniture'] as List))
          FurnitureDef(
            id: (e as Map<String, dynamic>)['id'] as String,
            price: e['price'] as int,
            slot: e['slot'] as String,
            sprite: e['sprite'] as String,
            solid: e['solid'] as bool,
          ),
      ],
      housePrices: (items['house'] as Map<String, dynamic>)
          .map((k, v) => MapEntry(int.parse(k), v as int)),
      pay: (items['pay'] as Map<String, dynamic>).map((k, v) => MapEntry(k, v as int)),
    );
  }

  // ------------------------------------------------------------------ lookups

  Concept? concept(String id) => concepts[id];

  /// A word as a [Line]. [forOrder] gives the form used after "I'd like".
  Line word(String id, {bool forOrder = false}) {
    final c = concepts[id];
    if (c == null) return Line(id, id: id);
    return Line(forOrder ? c.order : c.text,
        reading: forOrder && c.order != c.text ? '' : c.reading, en: c.en, id: id);
  }

  static final RegExp _gender = RegExp(r'\{([^{}/]*)/([^{}/]*)\}');

  bool hasPhrase(String id) => phrases.containsKey(id);

  /// "I am walking" ([tense] act), "I walked" (past) or "I am going to walk" (will), for an activity,
  /// optionally at a place; null when there is no such sentence.
  Line? actLine(String tense, String act, {String? place}) {
    final id = place == null ? '${tense}_$act' : '${tense}_$act@$place';
    return phrases.containsKey(id) ? phrase(id) : null;
  }

  Line phrase(String id, {Map<String, Line> subs = const {}}) {
    final p = phrases[id];
    if (p == null) return Line(id, en: id, id: id);
    final base = p.text.replaceAllMapped(_gender, (m) => female ? m[2]! : m[1]!);
    var t = base;
    var r = p.reading.isEmpty ? base : p.reading;
    var e = p.en;
    subs.forEach((k, v) {
      t = t.replaceAll('{$k}', v.text);
      r = r.replaceAll('{$k}', v.reading.isEmpty ? v.text : v.reading);
      e = e.replaceAll('{$k}', v.en.isEmpty ? v.text : v.en);
    });
    return Line(t, reading: r == t ? '' : r, en: e, id: id);
  }

  /// An amount of money in words; falls back to the digits for amounts the
  /// table does not hold.
  Line moneyLine(int n) {
    final m = money[n];
    if (m == null) return Line('$n', en: n == 1 ? '1 coin' : '$n coins', id: 'money:$n');
    return Line(m.text, reading: m.reading, en: m.en, id: 'money:$n');
  }

  /// "an apple and a bread" for the counter job and the shopping list.
  Line orderList(List<String> itemIds) {
    final texts = <String>[];
    final readings = <String>[];
    final ens = <String>[];
    var anyReading = false;
    for (final id in itemIds) {
      final w = word(id, forOrder: true);
      texts.add(w.text);
      readings.add(w.reading.isEmpty ? w.text : w.reading);
      if (w.reading.isNotEmpty) anyReading = true;
      ens.add(w.en);
    }
    final t = texts.join(join);
    final r = readings.join(join);
    return Line(t, reading: anyReading && r != t ? r : '', en: ens.join(' and '));
  }

  TownNpc? npc(String id) => npcs[id];

  Line nameLine(String npcId) {
    final n = npcs[npcId];
    if (n == null) return Line(npcId);
    return Line(n.name, reading: n.nameReading, en: n.name);
  }

  Line zoneLine(String zone) {
    final z = zones[zone];
    return z == null ? Line(zone) : word(z.concept);
  }

  ShopEntry? grocery(String id) {
    for (final g in groceries) {
      if (g.id == id) return g;
    }
    return null;
  }

  FurnitureDef? furnitureDef(String id) {
    for (final f in furniture) {
      if (f.id == id) return f;
    }
    return null;
  }

  /// The mall shop run by [npcId], if any.
  MallShop? shopOfNpc(String npcId) {
    for (final s in shops.values) {
      if (s.npc == npcId) return s;
    }
    return null;
  }

  /// A mall shop's entry for [id] (its price there), or null.
  ShopEntry? mallEntry(String id, {String? shop}) {
    for (final s in shop == null ? shops.values : [if (shops[shop] != null) shops[shop]!]) {
      for (final e in s.items) {
        if (e.id == id) return e;
      }
    }
    return null;
  }

  /// True for what a restaurant sells.
  bool isMeal(String id) {
    for (final s in shops.values) {
      if (s.food && s.items.any((e) => e.id == id)) return true;
    }
    return false;
  }

  /// The price of anything sold, or null.
  int? priceOf(String id) {
    for (final g in [...groceries, ...tools, ...fish]) {
      if (g.id == id) return g.price;
    }
    return furnitureDef(id)?.price ?? mallEntry(id)?.price;
  }

  /// The icon sprite of anything carried.
  String? iconOf(String id) {
    for (final g in [...groceries, ...tools, ...fish]) {
      if (g.id == id) return g.icon;
    }
    return mallEntry(id)?.icon;
  }
}
