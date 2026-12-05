import 'dart:math';

/// One question the town asks, remembered: how well it is known and when it is next due.
class SrsCard {
  SrsCard({this.box = 0, this.due = 0, this.seen = 0, this.lapses = 0});

  /// 0 is new or just missed; higher means known for longer.
  int box;

  /// When it is next due, in milliseconds since the epoch.
  int due;
  int seen;
  int lapses;

  List<int> toJson() => [box, due, seen, lapses];

  static SrsCard fromJson(Object? v) {
    if (v is List && v.length >= 4) {
      return SrsCard(
        box: (v[0] as num).toInt(),
        due: (v[1] as num).toInt(),
        seen: (v[2] as num).toInt(),
        lapses: (v[3] as num).toInt(),
      );
    }
    return SrsCard();
  }
}

/// Spaced repetition for the questions the game asks while you play.
///
/// Every question has a key ("doing:walk", "what:bench", "did:water@red" ...). A right answer moves its
/// key up the ladder, so it is asked again after a minute, five minutes, twenty-five minutes, two hours,
/// eight hours, a day, three days, a week, three weeks. A wrong answer drops it two steps and brings it
/// back within the minute. A key that is not due is not asked at all, so what you know turns up less and
/// less, and what you are learning turns up often.
class TownSrs {
  /// Seconds to wait after each box.
  static const List<int> ladder = [0, 60, 300, 1500, 7200, 28800, 86400, 259200, 604800, 1814400];

  /// From this box on a question counts as known (two hours or more).
  static const int knownBox = 4;

  /// Questions in the first boxes at once before new ones slow down.
  static const int learningLimit = 14;

  final Map<String, SrsCard> cards = {};

  bool isNew(String key) => !cards.containsKey(key);

  int box(String key) => cards[key]?.box ?? 0;

  bool isKnown(String key) => box(key) >= knownBox;

  int _learning = -1;

  int get learning {
    if (_learning < 0) {
      _learning = cards.values.where((c) => c.box < knownBox).length;
    }
    return _learning;
  }

  /// How much a question wants to be asked now: 0 when it is not due yet.
  double weight(String key, int nowMs) {
    final c = cards[key];
    if (c == null) {
      // new questions come in more slowly when many are still being learned
      return learning >= learningLimit ? 0.25 : 1.0;
    }
    if (nowMs < c.due) return 0;
    final span = max(60, ladder[min(c.box, ladder.length - 1)]);
    final late = (nowMs - c.due) / 1000.0;
    return 1.5 + min(3.0, late / span);
  }

  /// Records an answer.
  void grade(String key, bool good, int nowMs) {
    final c = cards.putIfAbsent(key, SrsCard.new);
    c.seen++;
    if (good) {
      c.box = min(ladder.length - 1, c.box + 1);
    } else {
      c.lapses++;
      c.box = max(0, c.box - 2);
    }
    final wait = good ? ladder[c.box] : 30;
    c.due = nowMs + wait * 1000;
    _learning = -1;
  }

  int dueCount(int nowMs) => cards.values.where((c) => nowMs >= c.due).length;

  int get knownCount => cards.values.where((c) => c.box >= knownBox).length;

  int get total => cards.length;

  Map<String, dynamic> toJson() => {for (final e in cards.entries) e.key: e.value.toJson()};

  void load(Object? v) {
    cards.clear();
    if (v is Map) {
      v.forEach((k, val) => cards[k.toString()] = SrsCard.fromJson(val));
    }
    _learning = -1;
  }
}
