import 'dart:math';

import 'town_content.dart';

enum QuizType { doing, where, what, color, who, heard, howMuch, did, today, will, plan }

/// Something nearby the player a question can point at.
class QuizObject {
  const QuizObject(this.concept, this.kind, this.x, this.y, {this.color});

  final String concept;

  /// The concept group (household, animal ...), to choose look-alike wrong answers.
  final String kind;
  final int x;
  final int y;
  final String? color;
}

/// A question with three answers.
class QuizQuestion {
  const QuizQuestion({
    required this.type,
    required this.question,
    required this.options,
    required this.correct,
    this.speak,
    this.icon,
    this.targetX,
    this.targetY,
    this.concepts = const [],
    this.phrases = const [],
    this.key,
  });

  final QuizType type;
  final Line question;
  final List<Line> options;
  final int correct;

  /// Something to say aloud when the question appears.
  final String? speak;

  /// A sprite to show next to the question.
  final String? icon;

  /// A tile the question is about; the game points at it.
  final int? targetX;
  final int? targetY;

  /// Words and sentences the question tests.
  final List<String> concepts;
  final List<String> phrases;

  /// What the spaced repetition remembers this question by ("doing:walk", "what:bench" ...).
  final String? key;

  Line get right => options[correct];
}

/// Builds the questions the town asks.
///
/// [weight] says how much each question key wants to be asked now (0 = not due; see TownSrs). Without
/// it the maker falls back to preferring the words with the lowest [score]. [box] says how well a key
/// is known; the sentences that say where something happens only come once the plain one is known.
class QuizMaker {
  QuizMaker(
    this.content,
    this.rng, {
    int Function(String concept)? score,
    double Function(String key)? weight,
    int Function(String key)? box,
  })  : _score = score ?? ((_) => 0),
        _weight = weight,
        _box = box ?? ((_) => 0);

  final TownContent content;
  final Random rng;
  final int Function(String concept) _score;
  final double Function(String key)? _weight;
  final int Function(String key) _box;

  /// A plain sentence ("I am walking") must have reached this box before the more exact one
  /// ("I am walking along the sidewalk") is asked.
  static const int placeAfterBox = 2;

  String? _lastKey;

  T _pick<T>(List<T> items) => items[rng.nextInt(items.length)];

  /// How much [key] wants asking; [concept] is used when there is no spaced repetition.
  double _w(String key, [String? concept]) {
    final w = _weight;
    if (w != null) return w(key);
    return 1.0 / (1 + max(0, _score(concept ?? key)));
  }

  /// Picks an item by weight; null when nothing wants asking.
  T? _pickW<T>(List<T> items, double Function(T) wt) {
    if (items.isEmpty) return null;
    final weights = [for (final i in items) wt(i)];
    final total = weights.fold<double>(0, (a, b) => a + b);
    if (total <= 0) return null;
    var roll = rng.nextDouble() * total;
    for (var i = 0; i < items.length; i++) {
      roll -= weights[i];
      if (roll <= 0 && weights[i] > 0) return items[i];
    }
    for (var i = items.length - 1; i >= 0; i--) {
      if (weights[i] > 0) return items[i];
    }
    return null;
  }

  /// Places [right] among [wrong] at a random position.
  ({List<Line> options, int correct}) _mix(Line right, List<Line> wrong) {
    final all = [...wrong];
    final at = rng.nextInt(all.length + 1);
    all.insert(at, right);
    return (options: all, correct: at);
  }

  List<Line> _distinct(Line right, List<Line> candidates, int n) {
    final out = <Line>[];
    final seen = <String>{right.text};
    final pool = [...candidates]..shuffle(rng);
    for (final c in pool) {
      if (seen.add(c.text)) out.add(c);
      if (out.length == n) break;
    }
    return out;
  }

  /// [n] wrong answers: the [preferred] ones first, then others from [rest].
  List<Line> _fill(Line right, List<Line> preferred, List<Line> rest, int n) {
    final out = <Line>[];
    final seen = <String>{right.text};
    for (final c in preferred) {
      if (out.length < n && seen.add(c.text)) out.add(c);
    }
    final pool = [...rest]..shuffle(rng);
    for (final c in pool) {
      if (out.length >= n) break;
      if (seen.add(c.text)) out.add(c);
    }
    return out;
  }

  // ------------------------------------------------------------------ doing, did, will

  /// "What are you doing?" for the activity [act] (a key of [TownContent.actions]). [places] are the
  /// places and objects it is happening at, most exact first.
  QuizQuestion? doing(String act, {List<String> places = const []}) =>
      _acts('act', QuizType.doing, 'doing', 'q_doing', act, places);

  /// "What did you just do?"
  QuizQuestion? did(String act, {List<String> places = const []}) =>
      _acts('past', QuizType.did, 'did', 'q_did', act, places);

  /// "What are you going to do?"
  QuizQuestion? will(String act, {List<String> places = const []}) =>
      _acts('will', QuizType.will, 'will', 'q_will', act, places);

  QuizQuestion? _acts(
    String tense,
    QuizType type,
    String kind,
    String questionId,
    String act,
    List<String> places,
  ) {
    if (!content.actions.containsKey(act) || content.actLine(tense, act) == null) return null;
    final baseKey = '$kind:$act';
    String? place;
    for (final p in places) {
      if (content.hasPhrase('${tense}_$act@$p')) {
        place = p;
        break;
      }
    }
    var usePlace = false;
    if (place != null && _box(baseKey) >= placeAfterBox && _w('$baseKey@$place') > 0) {
      usePlace = true;
    }
    final key = usePlace ? '$baseKey@$place' : baseKey;
    if (_w(key) <= 0) return null;

    final right = content.actLine(tense, act, place: usePlace ? place : null)!;
    final preferred = <Line>[];
    if (usePlace) {
      // the same thing somewhere else, and something else in the same place
      final elsewhere = [
        for (final p in content.acts[act] ?? const <String>[])
          if (p != place) p,
      ];
      if (elsewhere.isNotEmpty) {
        final l = content.actLine(tense, act, place: _pick(elsewhere));
        if (l != null) preferred.add(l);
      }
      final same = <Line>[];
      for (final e in content.acts.entries) {
        if (e.key != act && e.value.contains(place)) {
          final l = content.actLine(tense, e.key, place: place);
          if (l != null) same.add(l);
        }
      }
      if (same.isNotEmpty) preferred.add(_pick(same));
    }
    final rest = [
      for (final a in content.actions.keys)
        if (a != act) content.actLine(tense, a)!,
    ];
    final wrong = _fill(right, preferred, rest, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: type,
      question: content.phrase(questionId),
      options: m.options,
      correct: m.correct,
      phrases: [right.id ?? ''],
      key: key,
    );
  }

  /// "What did you do today?" with an activity done today as the answer.
  QuizQuestion? today(Set<String> done) {
    final mine = [for (final a in done) if (content.actions.containsKey(a)) a];
    final act = _pickW(mine, (String a) => _w('today:$a'));
    if (act == null) return null;
    final right = content.actLine('past', act)!;
    final rest = [
      for (final a in content.actions.keys)
        if (!done.contains(a)) content.actLine('past', a)!,
    ];
    final wrong = _fill(right, const [], rest, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.today,
      question: content.phrase('q_didtoday'),
      options: m.options,
      correct: m.correct,
      phrases: [right.id ?? ''],
      key: 'today:$act',
    );
  }

  /// "What are you going to do today?" with something from the day's plan as the answer.
  QuizQuestion? plan(List<String> planned) {
    final mine = [for (final a in planned) if (content.actions.containsKey(a)) a];
    final act = _pickW(mine, (String a) => _w('plan:$a'));
    if (act == null) return null;
    final right = content.actLine('will', act)!;
    final rest = [
      for (final a in content.actions.keys)
        if (!planned.contains(a)) content.actLine('will', a)!,
    ];
    final wrong = _fill(right, const [], rest, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.plan,
      question: content.phrase('q_plan'),
      options: m.options,
      correct: m.correct,
      phrases: [right.id ?? ''],
      key: 'plan:$act',
    );
  }

  // ------------------------------------------------------------------ where

  QuizQuestion? where(String zone) {
    final info = content.zones[zone];
    if (info == null) return null;
    final key = 'where:$zone';
    if (_w(key, info.concept) <= 0) return null;
    final right = content.phrase(info.where);
    final others = [
      for (final z in content.zones.values)
        if (z.where != info.where) content.phrase(z.where),
    ];
    final wrong = _distinct(right, others, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.where,
      question: content.phrase('q_where'),
      options: m.options,
      correct: m.correct,
      concepts: [info.concept],
      phrases: [info.where],
      key: key,
    );
  }

  // ------------------------------------------------------------------ what

  List<Line> _likeWords(Concept right) {
    final same = [
      for (final c in content.concepts.values)
        if (c.id != right.id && c.kind == right.kind) content.word(c.id),
    ];
    final any = [
      for (final c in content.concepts.values)
        if (c.id != right.id) content.word(c.id),
    ];
    final first = _distinct(content.word(right.id), same, 2);
    if (first.length >= 2) return first;
    return _distinct(content.word(right.id), [...first, ...any], 2);
  }

  QuizQuestion? what(List<QuizObject> near) {
    final usable = [
      for (final o in near)
        if (content.concept(o.concept) != null && o.concept != _lastKey) o,
    ];
    final o = _pickW(usable, (QuizObject q) => _w('what:${q.concept}', q.concept));
    if (o == null) return null;
    final concept = content.concept(o.concept)!;
    final right = content.word(concept.id);
    final wrong = _likeWords(concept);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    _lastKey = o.concept;
    return QuizQuestion(
      type: QuizType.what,
      question: content.phrase('q_what'),
      options: m.options,
      correct: m.correct,
      targetX: o.x,
      targetY: o.y,
      concepts: [concept.id],
      key: 'what:${concept.id}',
    );
  }

  // ------------------------------------------------------------------ colour

  static String colorConcept(String color) => color == 'orange' ? 'orange_color' : color;

  QuizQuestion? color(List<QuizObject> near) {
    final beds = [for (final o in near) if (o.color != null) o];
    final o = _pickW(beds, (QuizObject q) => _w('color:${colorConcept(q.color!)}', colorConcept(q.color!)));
    if (o == null) return null;
    final id = colorConcept(o.color!);
    final right = content.word(id);
    final others = [
      for (final c in content.concepts.values)
        if (c.kind == 'color' && c.id != id) content.word(c.id),
    ];
    final wrong = _distinct(right, others, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.color,
      question: content.phrase('q_color'),
      options: m.options,
      correct: m.correct,
      targetX: o.x,
      targetY: o.y,
      concepts: [id],
      key: 'color:$id',
    );
  }

  // ------------------------------------------------------------------ who

  QuizQuestion? who(String npcId, int x, int y) {
    final npc = content.npc(npcId);
    if (npc == null) return null;
    final key = 'who:$npcId';
    if (_w(key, npc.concept) <= 0) return null;
    final right = content.word(npc.concept);
    final others = [
      for (final n in content.npcs.values)
        if (n.id != npcId) content.word(n.concept),
    ];
    final wrong = _distinct(right, others, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.who,
      question: content.phrase('q_who'),
      options: m.options,
      correct: m.correct,
      targetX: x,
      targetY: y,
      concepts: [npc.concept],
      key: key,
    );
  }

  // ------------------------------------------------------------------ heard

  static const Set<String> _listenKinds = {
    'household', 'food', 'animal', 'place', 'fish', 'person', 'tool', 'garden',
    'school', 'sport', 'work', 'nature', 'drink', 'body', 'clothes', 'weather', 'cafe', 'news',
    'time', 'family', 'transport', 'adjective', 'tech', 'book', 'toy', 'pet', 'care', 'jewelry',
    'home', 'gift', 'accessory', 'meal', 'dessert', 'military', 'church', 'zoo', 'dining',
  };

  QuizQuestion? heard() {
    final pool = [
      for (final c in content.concepts.values)
        if (_listenKinds.contains(c.kind) && c.id != _lastKey) c,
    ];
    final c = _pickW(pool, (Concept q) => _w('heard:${q.id}', q.id));
    if (c == null) return null;
    final right = content.word(c.id);
    final wrong = _likeWords(c);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    _lastKey = c.id;
    return QuizQuestion(
      type: QuizType.heard,
      question: content.phrase('q_heard'),
      options: m.options,
      correct: m.correct,
      speak: c.text,
      concepts: [c.id],
      key: 'heard:${c.id}',
    );
  }

  // ------------------------------------------------------------------ how much

  QuizQuestion? howMuch() {
    if (content.groceries.isEmpty) return null;
    final g = _pickW(content.groceries, (ShopEntry e) => _w('howmuch:${e.id}', e.id));
    if (g == null) return null;
    final right = content.moneyLine(g.price);
    final prices = {for (final e in content.groceries) e.price}.toList();
    final others = [
      for (final p in prices)
        if (p != g.price && content.money.containsKey(p)) content.moneyLine(p),
    ];
    final wrong = _distinct(right, others, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.howMuch,
      question: content.phrase('q_howmuch'),
      options: m.options,
      correct: m.correct,
      icon: g.icon,
      concepts: [g.id],
      key: 'howmuch:${g.id}',
    );
  }
}
