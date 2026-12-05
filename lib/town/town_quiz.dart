import 'dart:math';

import 'town_content.dart';

enum QuizType { doing, where, what, color, who, heard, howMuch }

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

  Line get right => options[correct];
}

/// Builds the questions the town asks.
class QuizMaker {
  QuizMaker(this.content, this.rng, {int Function(String concept)? score})
      : _score = score ?? ((_) => 0);

  final TownContent content;
  final Random rng;
  final int Function(String concept) _score;

  String? _lastKey;

  T _pick<T>(List<T> items) => items[rng.nextInt(items.length)];

  /// Picks an item, preferring the ones the learner knows least.
  T _pickWeighted<T>(List<T> items, int Function(T) score) {
    final weights = [for (final i in items) 1.0 / (1 + max(0, score(i)))];
    final total = weights.fold<double>(0, (a, b) => a + b);
    var roll = rng.nextDouble() * total;
    for (var i = 0; i < items.length; i++) {
      roll -= weights[i];
      if (roll <= 0) return items[i];
    }
    return items.last;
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

  // ------------------------------------------------------------------ doing

  /// "What are we doing right now?" for the action [action] (a key of
  /// [TownContent.actions]).
  QuizQuestion? doing(String action) {
    final phraseId = content.actions[action];
    if (phraseId == null) return null;
    final right = content.phrase(phraseId);
    final others = [
      for (final e in content.actions.entries)
        if (e.key != action && e.value != phraseId) content.phrase(e.value),
    ];
    final wrong = _distinct(right, others, 2);
    if (wrong.length < 2) return null;
    final m = _mix(right, wrong);
    return QuizQuestion(
      type: QuizType.doing,
      question: content.phrase('q_doing'),
      options: m.options,
      correct: m.correct,
      phrases: [phraseId, ...wrong.map((l) => l.id ?? '')],
    );
  }

  // ------------------------------------------------------------------ where

  QuizQuestion? where(String zone) {
    final info = content.zones[zone];
    if (info == null) return null;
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
    if (usable.isEmpty) return null;
    final o = _pickWeighted(usable, (QuizObject q) => _score(q.concept));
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
    );
  }

  // ------------------------------------------------------------------ colour

  static String colorConcept(String color) => color == 'orange' ? 'orange_color' : color;

  QuizQuestion? color(List<QuizObject> near) {
    final beds = [for (final o in near) if (o.color != null) o];
    if (beds.isEmpty) return null;
    final o = _pick(beds);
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
    );
  }

  // ------------------------------------------------------------------ who

  QuizQuestion? who(String npcId, int x, int y) {
    final npc = content.npc(npcId);
    if (npc == null) return null;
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
    );
  }

  // ------------------------------------------------------------------ heard

  static const Set<String> _listenKinds = {
    'household', 'food', 'animal', 'place', 'fish', 'person', 'tool', 'garden',
  };

  QuizQuestion? heard() {
    final pool = [
      for (final c in content.concepts.values)
        if (_listenKinds.contains(c.kind) && c.id != _lastKey) c,
    ];
    if (pool.isEmpty) return null;
    final c = _pickWeighted(pool, (Concept q) => _score(q.id));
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
    );
  }

  // ------------------------------------------------------------------ how much

  QuizQuestion? howMuch() {
    if (content.groceries.isEmpty) return null;
    final g = _pick(content.groceries);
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
    );
  }
}
