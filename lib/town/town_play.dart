part of 'town_engine.dart';

/// Moving about, using things, the street, animals and the questions the
/// town asks. The conversations and the shop are in town_talk.dart.
extension TownPlay on TownEngine {
  // ================================================================== cars

  void _updateCars(double dt) {
    final cars = rt.cars;
    if (cars.isEmpty) return;
    final w = rt.def.w;
    for (final c in cars) {
      var stop = false;

      // the player and everyone on foot
      bool blocks(int px) {
        if (c.dir > 0) {
          final oc = px + 0.5;
          if (oc <= c.x + 1) return false;
          return px - (c.x + 2) < 2.2;
        }
        final oc = px + 0.5;
        if (oc >= c.x + 1) return false;
        return c.x - (px + 1) < 2.2;
      }

      final p = player;
      if (p.ty == c.lane && blocks(p.tx)) stop = true;
      if (p.moving && p.ny == c.lane && blocks(p.nx)) stop = true;
      if (!stop) {
        for (final m in rt.mobs) {
          if (m.ty == c.lane && blocks(m.tx)) stop = true;
          if (m.moving && m.ny == c.lane && blocks(m.nx)) stop = true;
          if (stop) break;
        }
      }
      // the car in front
      if (!stop) {
        for (final o in cars) {
          if (identical(o, c) || o.lane != c.lane) continue;
          if (c.dir > 0) {
            if (o.x > c.x && o.x - (c.x + 2) < 0.8) stop = true;
          } else {
            if (o.x < c.x && c.x - (o.x + 2) < 0.8) stop = true;
          }
          if (stop) break;
        }
      }

      c.waiting = stop;
      if (stop) continue;
      c.x += c.dir * c.speed * dt;
      if (c.dir > 0 && c.x > w + 1) c.x = -3.0;
      if (c.dir < 0 && c.x < -3) c.x = w + 1.0;
    }
  }

  // ================================================================== people and animals

  void _updateMobs(double dt) {
    for (final m in rt.mobs) {
      if (m.heart > 0) m.heart -= dt;
      if (m.moving) {
        m.t += dt * (m.isPerson ? 2.0 : 2.4);
        if (m.t >= 1) {
          m.tx = m.nx;
          m.ty = m.ny;
          m.t = 0;
          m.moving = false;
          m.idle = 0.8 + rng.nextDouble() * 3.0;
        }
        continue;
      }
      if (m.hold > 0) {
        m.hold -= dt;
        continue;
      }
      if (m.wander <= 0) continue;
      m.idle -= dt;
      if (m.idle > 0) continue;
      m.idle = 0.8 + rng.nextDouble() * 3.0;
      final d = Dir.values[rng.nextInt(4)];
      m.dir = d;
      if (m.animal != null && d.dx != 0) m.flip = d.dx < 0;
      final nx = m.tx + d.dx;
      final ny = m.ty + d.dy;
      if ((nx - m.homeX).abs() > m.wander || (ny - m.homeY).abs() > m.wander) continue;
      if (!_mobCanEnter(m, nx, ny)) continue;
      m.nx = nx;
      m.ny = ny;
      m.t = 0;
      m.moving = true;
    }
  }

  bool _mobCanEnter(Mob m, int x, int y) {
    if (!rt.inBounds(x, y)) return false;
    final g = rt.def.groundAt(x, y);
    if (m.water) {
      if (g != 'W' || rt.objectSolid[y][x]) return false;
    } else {
      if (rt.blocked[y][x]) return false;
      if ('rlc'.contains(g)) return false;
    }
    if (player.occupies(x, y)) return false;
    for (final o in rt.mobs) {
      if (!identical(o, m) && o.occupies(x, y)) return false;
    }
    if (rt.portalAt(x, y) != null) return false;
    return true;
  }

  Mob? _mobWithNpc(String id) {
    for (final m in rt.mobs) {
      if (m.npcId == id) return m;
    }
    return null;
  }

  void _faceMob(Mob m) {
    m.dir = player.dir.opposite;
    if (m.animal != null && player.dir.dx != 0) m.flip = player.dir.dx > 0;
  }

  // ================================================================== using things

  void _interact() {
    final p = player;
    final fx = p.tx + p.dir.dx;
    final fy = p.ty + p.dir.dy;

    final mob = rt.mobAt(fx, fy);
    if (mob != null) {
      _interactMob(mob);
      return;
    }

    final o = rt.inBounds(fx, fy) ? rt.objectAt(fx, fy) : null;
    if (o != null && o.kind.act != null && _useObject(o, fx, fy)) return;

    // leaves under the player's feet
    for (final ob in rt.objects) {
      if (ob.spot != null && ob.covers(p.tx, p.ty)) {
        _sweep(ob);
        return;
      }
    }

    if (rt.inBounds(fx, fy) && rt.def.groundAt(fx, fy) == 'W') {
      _faceWater();
      return;
    }

    if (o != null && _useObject(o, fx, fy)) return;

    if (rt.inBounds(fx, fy)) {
      final id = switch (rt.def.groundAt(fx, fy)) {
        'r' || 'l' => 'street',
        'c' => 'crosswalk',
        's' || 'u' || 'n' => 'sidewalk',
        _ => null,
      };
      if (id != null) _toastLine(content.word(id));
    }
  }

  void _interactMob(Mob m) {
    if (m.npcId != null) {
      _talkTo(m);
    } else if (m.visitor != null) {
      _chatVisitor(m);
    } else if (m.animal != null) {
      _pet(m);
    }
  }

  bool _useObject(ObjInst o, int fx, int fy) {
    final act = o.kind.act;
    if (act == 'sit') {
      _sit(o, fx, fy);
      return true;
    }
    if (act == 'sleep') {
      _sleep(o, fx, fy);
      return true;
    }
    if (act == 'leaf') {
      _sweep(o);
      return true;
    }
    if (act != null && act.startsWith('bed:')) {
      _water(o, act.substring(4));
      return true;
    }
    if (act != null && act.startsWith('do:')) {
      _doThing(o, act.substring(3));
      return true;
    }
    if (act != null && act.startsWith('npc:')) {
      final m = _mobWithNpc(act.substring(4));
      if (m != null) {
        _talkTo(m);
        return true;
      }
      return false;
    }
    final c = o.kind.concept;
    if (c != null && content.concept(c) != null) {
      _toastLine(content.word(c));
      return true;
    }
    return false;
  }

  void _syncPlayer() {
    save.x = player.tx;
    save.y = player.ty;
    save.dir = player.dir.letter;
    _dirty();
    _checkZone(announce: true);
  }

  // ------------------------------------------------------------------ things to do

  /// Using something that is there to be used: read, play, cook ... The sentence for it is said aloud
  /// ("I am reading a book"), and a little later the town asks what you just did.
  void _doThing(ObjInst o, String verb) {
    final line = content.actLine('act', verb);
    if (line == null) return;
    if (_doCooldown > 0) return;
    _doCooldown = 2.5;
    // the café: you order first, then you can drink what you bought
    if (verb == 'order') {
      final price = content.pay['cup'] ?? 3;
      if (save.money < price) {
        _doCooldown = 0;
        _toastPhrase('no_money');
        return;
      }
      save.money -= price;
      save.cups += 1;
      _dirty();
    } else if (verb == 'drink' && save.cups <= 0) {
      _doCooldown = 0;
      _toastPhrase('need_order');
      return;
    } else if (verb == 'drink') {
      save.cups -= 1;
      _dirty();
    } else if (verb == 'dine') {
      if (!_dine()) {
        _doCooldown = 0;
        return;
      }
    } else if (verb == 'pick') {
      final spot = '${rt.def.id},${o.x},${o.y}';
      if (save.pickedSpots.contains(spot)) {
        _doCooldown = 0;
        _toastPhrase('already_picked');
        return;
      }
      save.pickedSpots.add(spot);
      _dirty();
    }
    final c = o.kind.concept;
    if (c != null && content.concept(c) != null) _bumpConcept(c, 1);
    _doVerb = verb;
    _setAct(PlayerAct.use, seconds: 4);
    final first = !save.todayDone.contains(verb) && verb != 'order';
    if (verb != 'dine') {
      // (what you eat is announced by the meal itself)
      toast = Toast(line, icon: first ? 'i_coin' : null, kind: ToastKind.say, seconds: 3.4);
      _hear(line);
      _speak(line);
    }
    if (first) {
      _earn(content.pay['do'] ?? 2);
      _reward(1, {'town_activities': 1});
    }
    _afterAction(verb);
    _changed();
  }

  // ------------------------------------------------------------------ sitting and sleeping

  void _seatOn(ObjInst o, int fx) {
    final sx = max(o.x, min(fx, o.x + o.kind.w - 1));
    _sitFromX = player.tx;
    _sitFromY = player.ty;
    _sitDir = player.dir;
    player.tx = sx;
    player.ty = o.y;
    player.moving = false;
    player.t = 0;
    player.dir = Dir.down;
    _sitting = true;
  }

  void _sit(ObjInst o, int fx, int fy) {
    _seatOn(o, fx);
    _setAct(PlayerAct.sit);
    _syncPlayer();
    final c = o.kind.concept;
    _seatKey = c;
    if (c != null) _toastLine(content.word(c));
    _afterAction('sit');
    _changed();
  }

  void _standUp(Dir? d) {
    if (!_sitting) return;
    var tx = _sitFromX;
    var ty = _sitFromY;
    var dir = _sitDir;
    if (d != null) {
      final nx = player.tx + d.dx;
      final ny = player.ty + d.dy;
      if (rt.inBounds(nx, ny) && !rt.blocked[ny][nx] && rt.mobAt(nx, ny) == null) {
        tx = nx;
        ty = ny;
        dir = d;
      }
    }
    final (fx, fy) = _nearestFree(tx, ty);
    player.tx = fx;
    player.ty = fy;
    player.dir = dir;
    _sitting = false;
    _setAct(PlayerAct.idle);
    _syncPlayer();
    _changed();
  }

  void _sleep(ObjInst o, int fx, int fy) {
    _seatOn(o, fx);
    mode = TownMode.sleeping;
    _setAct(PlayerAct.sleep);
    _syncPlayer();
    if (quizRate != QuizRate.off && rng.nextDouble() < 0.5) {
      _afterKey = 'sleep';
      _afterDelay = 1.6;
    }
    flush();
    _changed();
  }

  void _wake() {
    if (mode != TownMode.sleeping) return;
    save.day++;
    _newDay();
    save.dayKey = _dateKey(_clock());
    mode = TownMode.world;
    _afterKey = null;
    prompt = null;
    _standUp(null);
    fade = 1;
    _fadeDir = -1;
    _toastPhrase('nice_day');
    _reward(1);
    _afterAction('sleep');
    if (quizRate != QuizRate.off && save.plan.isNotEmpty) {
      _afterKey = '*plan';
      _afterDelay = 6.0;
    }
    flush();
    _changed();
  }

  // ------------------------------------------------------------------ animals and strangers

  void _pet(Mob m) {
    _faceMob(m);
    m.hold = 2.6;
    m.heart = 1.8;
    _setAct(PlayerAct.pet, seconds: 5);
    _toastLine(content.word(m.animal!));
    _petKey = m.animal;
    // in the zoo you feed the animals, in the aquarium and the reserve you watch them
    _petVerb = switch (rt.def.id) {
      'zoo' => 'feed',
      'aquarium' || 'wild' => 'watch',
      _ => 'pet',
    };
    _afterAction(_petVerb);
  }

  void _chatVisitor(Mob m) {
    _talkingTo = m;
    m.hold = 600;
    _faceMob(m);
    final hi = rng.nextBool() ? 'hello' : 'hi';
    _play([
      _SayStep(content.phrase(hi), mob: m),
      _SayStep(content.phrase(rng.nextBool() ? 'hello' : 'hi'), player: true, auto: 1.6),
    ]);
  }

  // ------------------------------------------------------------------ jobs on the street

  void _sweep(ObjInst leaf) {
    if (!save.tools.contains('broom')) {
      _toastPhrase('need_broom');
      return;
    }
    rt.objects.remove(leaf);
    final spot = leaf.spot;
    if (spot != null) save.sweptSpots.add(spot);
    save.swept++;
    final pay = content.pay['sweep'] ?? 6;
    _earn(pay);
    _reward(3, {'town_jobs': 1});
    _setAct(PlayerAct.sweep, seconds: 5);
    toast = Toast(
      content.phrase('job_pay', subs: {'price': content.moneyLine(pay)}),
      icon: 'i_coin',
      kind: ToastKind.reward,
      seconds: 3.2,
    );
    _hear(content.word('leaves'));
    _speak(toast!.line);
    if (leavesLeft == 0) {
      _afterKey = null;
    } else {
      _afterAction('sweep');
    }
    _changed();
  }

  void _water(ObjInst bed, String color) {
    final colorId = QuizMaker.colorConcept(color);
    if (!save.tools.contains('watering_can')) {
      _toastPhrase('need_can');
      return;
    }
    final wanted = save.waterColor;
    if (wanted == null) {
      _toastLine(content.word(colorId));
      return;
    }
    if (wanted != color) {
      _bumpConcept(QuizMaker.colorConcept(wanted), -1);
      _toastPhrase('water_wrong');
      return;
    }
    save.waterColor = null;
    save.waterDone++;
    final pay = content.pay['water'] ?? 10;
    _earn(pay);
    _bumpConcept(colorId, 2);
    _reward(3, {'town_jobs': 1});
    _setAct(PlayerAct.water, seconds: 5);
    toast = Toast(
      content.phrase(save.waterDone >= 4 ? 'water_done' : 'water_good'),
      icon: 'i_coin',
      kind: ToastKind.reward,
      seconds: 3.2,
    );
    _speak(toast!.line);
    _waterKey = color;
    _afterAction('water');
    _changed();
  }

  // ------------------------------------------------------------------ fishing

  bool get fishBiting => _fishing?.phase == 1;

  void _faceWater() {
    if (!save.tools.contains('fishing_rod')) {
      _toastLine(content.word('pond'));
      return;
    }
    _fishing = _Fishing(1.8 + rng.nextDouble() * 3.5);
    _setAct(PlayerAct.fish);
    _toastPhrase('fish_wait');
    _changed();
  }

  void _tickFishing(double dt) {
    final f = _fishing;
    if (f == null) return;
    f.timer -= dt;
    if (f.timer > 0) return;
    if (f.phase == 0) {
      f.phase = 1;
      f.timer = 1.1;
      _toastPhrase('fish_bite');
      _changed();
    } else {
      _fishing = null;
      _setAct(PlayerAct.idle);
      _toastPhrase('fish_nothing');
      _changed();
    }
  }

  static const Map<String, int> _fishWeights = {'carp': 35, 'fish': 25, 'goldfish': 25, 'boot': 15};

  String _rollFish() {
    var roll = rng.nextInt(100);
    for (final e in _fishWeights.entries) {
      roll -= e.value;
      if (roll < 0) return e.key;
    }
    return 'carp';
  }

  void _reel() {
    final f = _fishing;
    if (f == null) return;
    _fishing = null;
    if (f.phase == 0) {
      _setAct(PlayerAct.idle);
      _toastPhrase('fish_nothing');
      _changed();
      return;
    }
    final id = _rollFish();
    save.bag[id] = (save.bag[id] ?? 0) + 1;
    save.fishCaught++;
    final item = content.word(id);
    toast = Toast(
      content.phrase('fish_caught', subs: {'item': item}),
      icon: content.iconOf(id),
      kind: ToastKind.reward,
      seconds: 3.6,
    );
    _hear(item);
    _speak(toast!.line);
    _setAct(PlayerAct.fish, seconds: 6);
    _reward(1);
    _afterAction('fish');
    _dirty();
    _changed();
  }

  // ================================================================== the questions

  bool _modeAllowsQuiz(String? key) =>
      mode == TownMode.world || (mode == TownMode.sleeping && key == 'sleep');

  bool get _quizAllowed =>
      _modeAllowsQuiz(null) && prompt == null && _fadeDir == 0 && _fishing == null && _script.isEmpty;

  void _resetQuizTimer() {
    final base = quizRate.seconds;
    _quizTimer = base == 0 ? 60 : base * (0.7 + rng.nextDouble() * 0.6);
  }

  /// A short while after doing something, now and then, ask about it.
  void _afterAction(String key) {
    _didAct(key);
    if (quizRate == QuizRate.off) return;
    if (_quizAfterCooldown > 0) return;
    if (rng.nextDouble() > 0.5) return;
    _afterKey = key;
    _afterDelay = 1.6;
  }

  void _tickQuiz(double dt) {
    final key = _afterKey;
    if (key != null) {
      _afterDelay -= dt;
      if (_afterDelay <= 0) {
        _afterKey = null;
        if (_modeAllowsQuiz(key) && prompt == null && _fadeDir == 0 && _script.isEmpty) {
          final q = _afterQuestion(key);
          if (q != null) {
            _quizAfterCooldown = 20;
            _openQuiz(q);
            return;
          }
        }
      }
    }
    if (quizRate == QuizRate.off) return;
    if (!_quizAllowed) return;
    _quizTimer -= dt;
    if (_quizTimer > 0) return;
    final q = _makeQuiz();
    if (q == null) {
      _quizTimer = 10;
      return;
    }
    _openQuiz(q);
  }

  /// The action the "what are we doing?" question is about right now.
  String _currentAct() {
    if (mode == TownMode.sleeping) return 'sleep';
    final verb = _doVerb;
    if (verb != null && act == PlayerAct.use) return verb;
    if (_sitting) return 'sit';
    if (_fishing != null || act == PlayerAct.fish) return 'fish';
    if (act == PlayerAct.sweep) return 'sweep';
    if (act == PlayerAct.water) return 'water';
    if (act == PlayerAct.pet) return _petVerb;
    if (rt.def.id == 'store') return 'shop';
    if (_sinceMoved < 1.0) {
      final g = rt.def.groundAt(player.tx, player.ty);
      if ('rlc'.contains(g)) return 'cross';
      return _moveAct;
    }
    return 'stand';
  }

  List<QuizObject> _nearObjects() {
    final out = <QuizObject>[];
    for (final o in rt.objects) {
      final k = o.kind;
      final c = k.concept;
      if (c == null || o.spot != null) continue;
      final cx = o.x + (k.w - 1) ~/ 2;
      final cy = o.y - (k.h - 1) ~/ 2;
      if ((cx - player.tx).abs() > 6 || (cy - player.ty).abs() > 5) continue;
      final act = k.act;
      if (act != null && act.startsWith('bed:')) {
        final color = act.substring(4);
        out.add(QuizObject(QuizMaker.colorConcept(color), 'color', cx, cy, color: color));
        continue;
      }
      final concept = content.concept(c);
      if (concept == null) continue;
      out.add(QuizObject(c, concept.kind, cx, cy));
    }
    return out;
  }

  QuizQuestion? _makeQuiz() {
    final near = _nearObjects();
    final beds = [for (final q in near) if (q.color != null) q];
    final things = [for (final q in near) if (q.color == null) q];
    final npcs = [
      for (final m in rt.mobs)
        if (m.npcId != null && (m.tx - player.tx).abs() <= 6 && (m.ty - player.ty).abs() <= 5) m,
    ];
    final last = lastDone;
    final recent = (last != null && _time - last.at < 150) ? last : null;
    final weights = <QuizType, double>{
      QuizType.doing: 3,
      QuizType.where: 2,
      QuizType.what: things.isEmpty ? 0 : 3,
      QuizType.color: beds.isEmpty ? 0 : 1.5,
      QuizType.who: npcs.isEmpty ? 0 : 1.5,
      QuizType.heard: 2,
      QuizType.howMuch: rt.def.id == 'store' ? 2 : 0.5,
      QuizType.did: recent == null ? 0 : 3,
      QuizType.today: save.todayDone.isEmpty ? 0 : 1.2,
      QuizType.plan: save.plan.isEmpty ? 0 : 1.5,
      QuizType.will: 0,
    };
    for (var attempt = 0; attempt < 5; attempt++) {
      final total = weights.values.fold<double>(0, (a, b) => a + b);
      var roll = rng.nextDouble() * total;
      var type = QuizType.doing;
      for (final e in weights.entries) {
        roll -= e.value;
        if (roll <= 0) {
          type = e.key;
          break;
        }
      }
      QuizQuestion? q;
      switch (type) {
        case QuizType.doing:
          final a = _currentAct();
          q = _quiz.doing(a, places: _placeKeys(a));
        case QuizType.did:
          if (recent != null) q = _quiz.did(recent.act, places: recent.places);
        case QuizType.today:
          q = _quiz.today(save.todayDone);
        case QuizType.plan:
          q = _quiz.plan(save.plan);
        case QuizType.will:
          break;
        case QuizType.where:
          q = _quiz.where(zone.isEmpty ? rt.def.defaultZone : zone);
        case QuizType.what:
          q = _quiz.what(things);
        case QuizType.color:
          q = _quiz.color(beds);
        case QuizType.who:
          if (npcs.isNotEmpty) {
            final m = npcs[rng.nextInt(npcs.length)];
            q = _quiz.who(m.npcId!, m.tx, m.ty);
          }
        case QuizType.heard:
          q = _quiz.heard();
        case QuizType.howMuch:
          q = _quiz.howMuch();
      }
      if (q != null) return q;
      weights[type] = 0;
    }
    return null;
  }

  void _openQuiz(QuizQuestion q) {
    _quizNow = q;
    quizFeedback = null;
    quizX = q.targetX;
    quizY = q.targetY;
    prompt = Prompt(
      kind: PromptKind.quiz,
      line: q.question,
      choices: [for (final o in q.options) PromptChoice(o)],
      correct: q.correct,
      icon: q.icon,
    );
    _hear(q.question);
    _speakQuiz(q);
    _changed();
  }

  void _speakQuiz(QuizQuestion q) {
    final s = q.speak;
    if (s != null) {
      onSpeak?.call(s.replaceAll('́', ''), q.concepts.isNotEmpty ? q.concepts.first : s);
    } else {
      _speak(q.question);
    }
  }

  /// The speaker button on a question.
  void replayQuiz() {
    final q = _quizNow;
    if (q != null) _speakQuiz(q);
  }

  /// The answer at position [i] was tapped.
  void answerQuiz(int i) {
    final p = prompt;
    final q = _quizNow;
    if (p == null || q == null || p.kind != PromptKind.quiz || p.answered) return;
    if (i < 0 || i >= q.options.length) return;
    p.picked = i;
    final good = i == q.correct;
    final k = q.key;
    if (k != null) save.srs.grade(k, good, _nowMs);
    save.quizTotal++;
    if (good) {
      save.quizRight++;
      for (final c in q.concepts) {
        _bumpConcept(c, 2);
      }
      final rid = q.right.id;
      if (rid != null && !content.concepts.containsKey(rid)) {
        save.phrases[rid] = (save.phrases[rid] ?? 0) + 1;
      }
      _earn(content.pay['quiz'] ?? 2);
      _reward(2, {'town_quiz': 1});
      quizFeedback = content.phrase('fb_right');
    } else {
      for (final c in q.concepts) {
        _bumpConcept(c, -1);
      }
      quizFeedback = content.phrase('fb_wrong');
    }
    onAnswerSound?.call(good);
    _speak(q.right);
    _autoTimer = 3.0;
    _dirty();
    _changed();
  }

  void _closeQuiz() {
    prompt = null;
    quizX = null;
    quizY = null;
    _quizNow = null;
    quizFeedback = null;
    _autoTimer = 0;
    _resetQuizTimer();
    _changed();
  }

  /// B on a question: skip it, nothing lost.
  void _skipQuiz() {
    final p = prompt;
    if (p == null || p.kind != PromptKind.quiz) return;
    _closeQuiz();
    if (!p.answered) _quizTimer = max(_quizTimer, 15);
  }
}
