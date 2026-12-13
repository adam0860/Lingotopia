part of 'town_engine.dart';

/// Something the learner just did: what, where, and when (engine seconds).
class DoneAct {
  const DoneAct(this.act, this.places, this.at);

  final String act;

  /// The places and objects it happened at, most exact first.
  final List<String> places;
  final double at;
}

/// What you are doing, what you did and what you plan to do: keeping track of the day's activities,
/// the plan, and the questions about them.
extension TownPlan on TownEngine {
  int get _nowMs => _clock().millisecondsSinceEpoch;

  // ================================================================== what was done

  /// The places and objects the activity [act] is happening at, most exact first. They are the keys of
  /// the place sentences ("walk@sidewalk", "sit@bench", "pet@dog" ...).
  List<String> _placeKeys(String act) {
    final out = <String>[];
    switch (act) {
      case 'sit':
        final k = _seatKey;
        if (k != null) out.add(k);
      case 'pet' || 'feed' || 'watch':
        final k = _petKey;
        if (k != null) out.add(k);
      case 'water':
        final k = _waterKey;
        if (k != null) out.add(k);
      case 'fish':
        out.add(zone == 'lake' ? 'lake' : 'pond');
      case 'walk' || 'bike' || 'hike':
        if (zone.isNotEmpty) out.add(zone);
        final g = rt.def.groundAt(player.tx, player.ty);
        final k = switch (g) {
          's' || 'u' || 'n' => 'sidewalk',
          'd' => 'path',
          'a' => 'pond',
          'g' || 'p' || 'w' || 'y' => 'grass',
          _ => null,
        };
        if (k != null) out.add(k);
      default:
        break;
    }
    return out;
  }

  /// Records that the learner has just done [act].
  void _didAct(String act) {
    if (!content.actions.containsKey(act)) return;
    save.done[act] = (save.done[act] ?? 0) + 1;
    save.todayDone.add(act);
    lastDone = DoneAct(act, _placeKeys(act), _time);
    _planProgress(act);
    _dirty();
  }

  /// Walking and biking are done when you stop after a good few steps; crossing the road when you are
  /// over it.
  void _trackSteps() {
    final g = rt.def.groundAt(player.tx, player.ty);
    if ('rlc'.contains(g)) {
      _crossing = true;
      return;
    }
    if (_crossing) {
      _crossing = false;
      _afterAction('cross');
      return;
    }
    if (!_sitting) _stepsWalked++;
  }

  String get _moveAct {
    if (save.bikeOn) return 'bike';
    if (rt.def.id == 'trail' || rt.def.id == 'wild') return 'hike';
    return 'walk';
  }

  void _tickSteps() {
    if (_stepsWalked >= 8 && _sinceMoved > 1.6 && prompt == null && mode == TownMode.world) {
      _stepsWalked = 0;
      _afterAction(_moveAct);
    }
  }

  // ================================================================== the plan

  /// The activities that can be done somewhere in town now.
  Set<String> get doableActs {
    final out = <String>{'pet', 'shop'};
    final t = save.tools;
    if (t.contains('fishing_rod')) out.add('fish');
    if (t.contains('watering_can')) out.add('water');
    if (t.contains('broom')) out.add('sweep');
    if (t.contains('bike')) out.add('bike');
    for (final k in world.kinds.values) {
      final a = k.act;
      if (a != null && a.startsWith('do:')) out.add(a.substring(3));
    }
    if (world.kinds.containsKey('esc_up')) out.addAll(const ['escalator', 'elevator']);
    out.removeWhere((a) => !content.actions.containsKey(a));
    return out;
  }

  /// Three things to do today, picked afresh each game day; the ones the learner knows least come up
  /// more often.
  void _ensurePlan() {
    if (save.planDay == save.day && save.plan.isNotEmpty) return;
    final pool = doableActs.toList()..sort();
    final picks = <String>[];
    while (picks.length < 3 && pool.isNotEmpty) {
      final weights = [for (final a in pool) 0.3 + save.srs.weight('will:$a', _nowMs)];
      final total = weights.fold<double>(0, (x, y) => x + y);
      var roll = rng.nextDouble() * total;
      var at = pool.length - 1;
      for (var i = 0; i < pool.length; i++) {
        roll -= weights[i];
        if (roll <= 0) {
          at = i;
          break;
        }
      }
      picks.add(pool.removeAt(at));
    }
    save.plan = picks;
    save.planDone.clear();
    save.planBonus = false;
    save.planDay = save.day;
    _dirty();
  }

  /// The day's plan, each item with whether it is done.
  List<({String act, bool done})> get planItems =>
      [for (final a in save.plan) (act: a, done: save.planDone.contains(a))];

  String? get nextPlanAct {
    for (final a in save.plan) {
      if (!save.planDone.contains(a)) return a;
    }
    return null;
  }

  void _planProgress(String act) {
    if (!save.plan.contains(act) || save.planDone.contains(act)) return;
    save.planDone.add(act);
    _earn(content.pay['plan'] ?? 3);
    _reward(2, {'town_plan': 1});
    final next = nextPlanAct;
    if (next == null) {
      if (!save.planBonus) {
        save.planBonus = true;
        _earn(content.pay['plan_all'] ?? 10);
        _reward(5);
      }
      banner = Toast(content.phrase('plan_done'), seconds: 3.2, kind: ToastKind.place);
      _speak(banner!.line);
    } else {
      banner = Toast(content.phrase('plan_step'), seconds: 2.4, kind: ToastKind.place);
      if (quizRate != QuizRate.off && _afterKey == null && _quizAfterCooldown <= 0) {
        _afterKey = '*will';
        _afterDelay = 4.0;
      }
    }
    _changed();
  }

  // ================================================================== questions about activities

  /// The question that follows [key]: an activity just done ("did"), or a marker for another kind.
  QuizQuestion? _afterQuestion(String key) {
    if (key == '*plan') return _quiz.plan(save.plan);
    if (key == '*will') {
      final next = nextPlanAct;
      return next == null ? null : _quiz.will(next, places: _placeKeys(next));
    }
    final recent = lastDone;
    final places = recent != null && recent.act == key ? recent.places : _placeKeys(key);
    final did = mode == TownMode.sleeping ? null : _quiz.did(key, places: places);
    final doing = _quiz.doing(key, places: places);
    if (did != null && doing != null) return rng.nextDouble() < 0.6 ? did : doing;
    return did ?? doing;
  }
}
