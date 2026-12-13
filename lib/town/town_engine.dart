import 'dart:math';

import 'package:flutter/foundation.dart';

import 'town_assist.dart';
import 'town_content.dart';
import 'town_entities.dart';
import 'town_quiz.dart';
import 'town_save.dart';
import 'town_world.dart';

part 'town_talk.dart';
part 'town_play.dart';
part 'town_plan.dart';
part 'town_mall.dart';

// ---------------------------------------------------------------------------------------------
// Conversation script steps

abstract class _Step {}

/// Someone says something; the player taps to go on (or it goes on by itself
/// after [auto] seconds).
class _SayStep extends _Step {
  _SayStep(this.line, {this.mob, this.player = false, this.auto = 0});

  final Line line;
  final Mob? mob;
  final bool player;
  final double auto;
}

/// A question with answers.
class _ChooseStep extends _Step {
  _ChooseStep({
    required this.ask,
    required this.choices,
    required this.onPick,
    this.mob,
  });

  final Line? ask;
  final List<PromptChoice> choices;
  final void Function(int index) onPick;
  final Mob? mob;
}

/// Something that happens between two lines.
class _DoStep extends _Step {
  _DoStep(this.run);

  final void Function() run;
}

class _Fishing {
  _Fishing(this.timer);

  /// 0 waiting for a bite, 1 the fish is on.
  int phase = 0;
  double timer;
}

/// One customer at the counter.
class CounterOrder {
  CounterOrder(this.items, this.customer);

  final List<String> items;
  final String customer;
  final Set<String> picked = {};
  bool clean = true;
}

/// The whole game: one learner, one language. It knows nothing about widgets;
/// the screen feeds it input and draws what it reports.
class TownEngine extends ChangeNotifier {
  TownEngine({
    required this.world,
    required this.content,
    required this.save,
    required this.lang,
    Random? random,
    DateTime Function()? clock,
  })  : rng = random ?? Random(),
        _clock = clock ?? DateTime.now {
    content.female = save.female;
    _quiz = QuizMaker(
      content,
      rng,
      score: (id) => save.concepts[id] ?? 0,
      weight: (key) => save.srs.weight(key, _nowMs),
      box: (key) => save.srs.box(key),
    );
    _rollDay();
    _ensurePlan();
    final start = Dir.fromLetter(save.dir);
    player = Mover(save.x, save.y, start);
    _enterMap(save.map, save.x, save.y, start, announce: false);
  }

  final WorldDef world;
  final TownContent content;
  final TownSave save;
  final String lang;
  final Random rng;
  final DateTime Function() _clock;
  late final QuizMaker _quiz;

  // ------------------------------------------------------------------ settings (the screen sets these)
  AssistMode assistMode = AssistMode.unknown;
  QuizRate quizRate = QuizRate.normal;
  bool showReading = true;

  TownAssist get assist => TownAssist(assistMode);

  /// Which forms the learner says about themselves.
  void setFemale(bool v) {
    save.female = v;
    content.female = v;
    _dirty();
    _changed();
  }

  /// Friendship points that make somebody a friend, and the hearts shown.
  static const int friendAt = 6;
  static int heartsFor(int points) => min(5, points ~/ 2);

  @override
  void dispose() {
    frame.dispose();
    super.dispose();
  }

  // ------------------------------------------------------------------ hooks
  void Function(String text, String id)? onSpeak;
  void Function(TownReward reward)? onReward;
  void Function()? onSave;
  void Function(bool correct)? onAnswerSound;

  // ------------------------------------------------------------------ what the screen draws
  /// Ticks every frame; the painter repaints on it. [notifyListeners] is for
  /// changes the widgets need to rebuild for.
  final ValueNotifier<int> frame = ValueNotifier<int>(0);

  late Mover player;
  late MapRuntime rt;
  TownMode mode = TownMode.world;
  PlayerAct act = PlayerAct.idle;
  String zone = '';
  Prompt? prompt;
  Toast? toast;
  Toast? banner;
  CounterOrder? order;
  Line? orderLine;
  int shopTab = 0;
  String? shopSelected;

  /// The mall shop whose catalogue is open.
  String? catalogShop;

  /// The customer is listening only; the words stay hidden until peeked.
  bool orderListening = false;
  bool orderPeeked = false;

  /// "Correct!" or "Not quite." after a question is answered.
  Line? quizFeedback;

  /// The last activity done, for "what did you just do?".
  DoneAct? lastDone;

  /// 0 clear, 1 black: portals fade the screen.
  double fade = 0;

  /// How far (logical pixels) the camera lifts the player above the middle of
  /// the screen so a box of answers does not cover them. The screen sets
  /// [liftTarget]; [lift] eases toward it.
  double liftTarget = 0;
  double lift = 0;

  /// "+6" beside the coin counter.
  int coinPop = 0;
  double coinPopTime = 0;

  /// A tile the current quiz points at.
  int? quizX;
  int? quizY;

  /// The slot being edited in decorate mode.
  String? decorSlot;

  /// The question on screen, if any.
  QuizQuestion? get currentQuiz => _quizNow;

  /// Counts [act] as done, as if the learner had just done it (for tests).
  @visibleForTesting
  void debugDid(String act) => _didAct(act);

  bool get sitting => _sitting;
  bool get isFishing => _fishing != null;
  double get time => _time;
  String get playerSprite => 'player${save.look}';

  /// Where the camera looks, in tiles.
  double get focusX {
    final s = _slotOf(decorSlot);
    return s != null ? s.x + s.width / 2 - 0.5 : player.fx;
  }

  double get focusY {
    final s = _slotOf(decorSlot);
    return s != null ? s.y.toDouble() : player.fy;
  }

  // ------------------------------------------------------------------ private state
  double _time = 0;
  Dir? _held;
  double _pendingA = 0;
  double _actTimer = 0;
  PlayerAct _lastAct = PlayerAct.idle;
  double _actLock = 0;
  bool _sitting = false;
  int _sitFromX = 0;
  int _sitFromY = 0;
  _Fishing? _fishing;
  double _quizTimer = 40;
  double _quizAfterCooldown = 0;
  String? _afterKey;
  double _afterDelay = 0;
  double _sinceMoved = 9;
  int _stepsWalked = 0;
  bool _crossing = false;

  /// What the learner last sat on, petted or watered: the keys of the place sentences.
  String? _seatKey;
  String? _petKey;
  String _petVerb = 'pet';
  String? _waterKey;

  /// The activity of a thing just used ("read", "piano" ...) while its animation lasts.
  String? _doVerb;
  double _doCooldown = 0;
  double _orderDelay = 0;
  double _dayCheck = 0;
  Dir _sitDir = Dir.down;
  double _autoTimer = 0;
  double _saveTimer = 0;
  int _fadeDir = 0;
  PortalDef? _portal;
  QuizQuestion? _quizNow;
  final Map<String, double> _lastHeard = {};
  final List<_Step> _script = [];
  _ChooseStep? _choose;
  Mob? _talkingTo;

  // ================================================================== input

  /// The direction held on the pad or keys; null when none.
  void setHeld(Dir? d) {
    // after an escalator or the lift, going on the same way would take you straight back
    if (_viaLock != null && d != _viaLock) _viaLock = null;
    _held = d;
  }

  /// The direction held when an escalator or lift was taken; walking on that way is stopped at the
  /// foot of the one you arrive beside until you let go or turn.
  Dir? _viaLock;

  /// The A button: use what is in front, or go on.
  void pressA() {
    if (prompt != null) {
      _promptA();
      return;
    }
    switch (mode) {
      case TownMode.sleeping:
        _wake();
        return;
      case TownMode.world:
        break;
      default:
        return;
    }
    if (_fadeDir != 0) return;
    if (_fishing != null) {
      _reel();
      return;
    }
    if (_sitting) {
      _standUp(null);
      return;
    }
    if (player.moving) {
      _pendingA = 0.45;
      return;
    }
    _interact();
  }

  /// The B button: back out of whatever is open, or open the menu.
  void pressB() {
    if (prompt != null) {
      if (prompt!.kind == PromptKind.quiz) _skipQuiz();
      return;
    }
    switch (mode) {
      case TownMode.world:
        if (_fishing != null) {
          _fishing = null;
          _setAct(PlayerAct.idle);
          _changed();
          return;
        }
        if (_sitting) {
          _standUp(null);
          return;
        }
        if (_fadeDir != 0) return;
        mode = TownMode.menu;
        _changed();
      case TownMode.sleeping:
        _wake();
      case TownMode.menu:
        mode = TownMode.world;
        _changed();
      case TownMode.counter:
        order = null;
        mode = TownMode.shop;
        _changed();
      case TownMode.shop:
        _leaveShop();
      case TownMode.catalog:
        leaveShop();
      case TownMode.decorate:
        decorSlot = null;
        mode = TownMode.menu;
        _changed();
      default:
        mode = TownMode.menu;
        _changed();
    }
  }

  void openPanel(TownMode m) {
    if (prompt != null || _fadeDir != 0) return;
    mode = m;
    if (m == TownMode.decorate) {
      decorSlot = null;
    }
    _changed();
  }

  void closePanel() {
    if (prompt != null) return;
    if (mode == TownMode.decorate) decorSlot = null;
    mode = TownMode.world;
    _changed();
  }

  void toggleBike() {
    if (!save.tools.contains('bike')) return;
    if (!_outdoors) {
      _say('no', null);
      return;
    }
    save.bikeOn = !save.bikeOn;
    _dirty();
    _changed();
  }

  static const Set<String> _outdoorMaps = {
    'town', 'backyard', 'trail', 'avenue', 'zoo', 'wild', 'base', 'row',
  };

  bool get _outdoors => _outdoorMaps.contains(rt.def.id);

  /// The English quick toggle in the corner.
  void toggleEnglish() {
    assistMode = assist.toggled;
    _changed();
  }

  /// The ? button: show the English for what is on screen now.
  void peek() {
    final p = prompt;
    if (p != null) {
      p.peeked = true;
    } else if (toast != null) {
      toast!.peeked = true;
    }
    _changed();
  }

  // ================================================================== the frame

  void update(double dtIn) {
    final dt = dtIn > 0.1 ? 0.1 : dtIn;
    _time += dt;

    _sinceMoved = player.moving ? 0 : _sinceMoved + dt;
    lift += (liftTarget - lift) * (dt * 9 > 1 ? 1.0 : dt * 9);
    if ((liftTarget - lift).abs() < 0.5) lift = liftTarget;
    _tickToasts(dt);
    _tickFade(dt);
    _updateCars(dt);
    _updateMobs(dt);
    _updatePlayer(dt);
    _tickAct(dt);
    _tickFishing(dt);
    _tickAuto(dt);
    _tickQuiz(dt);
    _tickSteps();
    _tickOrder(dt);
    _tickDay(dt);
    _tickSave(dt);

    frame.value++;
  }

  void _tickToasts(double dt) {
    final t = toast;
    if (t != null) {
      t.seconds -= dt;
      if (t.seconds <= 0) {
        toast = null;
        _changed();
      }
    }
    final b = banner;
    if (b != null) {
      b.seconds -= dt;
      if (b.seconds <= 0) {
        banner = null;
        _changed();
      }
    }
    if (coinPopTime > 0) {
      coinPopTime -= dt;
      if (coinPopTime <= 0) {
        coinPop = 0;
        _changed();
      }
    }
  }

  void _tickFade(double dt) {
    if (_fadeDir == 0) return;
    fade += dt * 5.5 * _fadeDir;
    if (_fadeDir > 0 && fade >= 1) {
      fade = 1;
      final p = _portal;
      if (p != null) {
        _enterMap(p.to, p.tx, p.ty, p.dir, announce: true);
        final via = p.via;
        if (via != null) {
          _viaLock = _held;
          _rideThrough(via);
        }
      }
      _portal = null;
      _fadeDir = -1;
    } else if (_fadeDir < 0 && fade <= 0) {
      fade = 0;
      _fadeDir = 0;
    }
  }

  void _tickAct(double dt) {
    if (_actLock > 0) _actLock -= dt;
    if (_actTimer > 0) {
      _actTimer -= dt;
      if (_actTimer <= 0 && act == _lastAct && _fishing == null && !_sitting) {
        act = PlayerAct.idle;
      }
    }
    if (_pendingA > 0) _pendingA -= dt;
    if (_quizAfterCooldown > 0) _quizAfterCooldown -= dt;
    if (_doCooldown > 0) _doCooldown -= dt;
  }

  void _tickAuto(double dt) {
    if (_autoTimer <= 0) return;
    _autoTimer -= dt;
    if (_autoTimer <= 0 && prompt != null) {
      final p = prompt!;
      if (p.kind == PromptKind.say) {
        _runNext();
      } else if (p.kind == PromptKind.quiz && p.answered) {
        _closeQuiz();
      }
    }
  }

  void _tickSave(double dt) {
    if (!_saveDirty) return;
    _saveTimer += dt;
    if (_saveTimer >= 6) flush();
  }

  bool _saveDirty = false;

  void _dirty() {
    _saveDirty = true;
  }

  /// Writes the save now.
  void flush() {
    _saveTimer = 0;
    if (!_saveDirty) return;
    _saveDirty = false;
    onSave?.call();
  }

  void _changed() => notifyListeners();

  // ================================================================== the player

  void _updatePlayer(double dt) {
    if (mode != TownMode.world || prompt != null || _fadeDir != 0) {
      // Standing still while something is open; finish a step already started.
      if (player.moving) _advanceStep(dt, false);
      return;
    }
    if (_sitting) {
      if (_held != null) _standUp(_held);
      return;
    }
    if (_fishing != null || _actLock > 0) {
      if (player.moving) _advanceStep(dt, false);
      return;
    }
    if (player.moving) {
      _advanceStep(dt, true);
    } else if (_held != null) {
      _startStep(_held!, 0);
    } else if (_pendingA > 0) {
      _pendingA = 0;
      _interact();
    }
  }

  double get _speed => save.bikeOn ? 8.5 : 5.0;

  void _advanceStep(double dt, bool mayContinue) {
    final p = player;
    p.t += dt * _speed;
    if (p.t < 1) return;
    final carry = p.t - 1;
    p.tx = p.nx;
    p.ty = p.ny;
    p.t = 0;
    p.moving = false;
    _arrived();
    if (!mayContinue || mode != TownMode.world || prompt != null || _fadeDir != 0) return;
    if (_pendingA > 0) {
      _pendingA = 0;
      _interact();
      return;
    }
    if (_held != null) _startStep(_held!, carry);
  }

  void _startStep(Dir d, double carry) {
    final p = player;
    p.dir = d;
    final nx = p.tx + d.dx;
    final ny = p.ty + d.dy;
    if (!_playerCanEnter(nx, ny)) return;
    p.nx = nx;
    p.ny = ny;
    p.t = carry;
    p.moving = true;
    if (act != PlayerAct.fish) {
      _setAct(PlayerAct.idle);
    }
  }

  bool _playerCanEnter(int x, int y) {
    if (!rt.inBounds(x, y) || rt.blocked[y][x]) return false;
    if (rt.mobAt(x, y) != null) return false;
    if (_carOver(x, y)) return false;
    if (_viaLock != null && rt.portalAt(x, y)?.via != null) return false;
    return true;
  }

  /// Whether a car is on or about to reach the tile.
  bool _carOver(int x, int y) {
    for (final c in rt.cars) {
      if (c.lane != y) continue;
      if (c.x < x + 1 + 0.2 && c.x + 2 > x - 0.2) return true;
    }
    return false;
  }

  void _arrived() {
    final p = player;
    save.x = p.tx;
    save.y = p.ty;
    save.dir = p.dir.letter;
    save.map = rt.def.id.startsWith('house') ? 'house' : rt.def.id;
    _dirty();
    _checkZone(announce: true);
    _trackSteps();
    final portal = rt.portalAt(p.tx, p.ty);
    if (portal != null) {
      _portal = portal;
      _fadeDir = 1;
    }
  }

  void _checkZone({required bool announce}) {
    final z = rt.def.zoneAt(player.tx, player.ty);
    if (z == zone) return;
    zone = z;
    if (!announce) return;
    final info = content.zones[z];
    if (info == null) return;
    final line = content.word(info.concept);
    banner = Toast(line, seconds: 2.4, kind: ToastKind.place);
    _bumpConcept(info.concept, 1);
    if (!save.seenZones.contains(z)) {
      save.seenZones.add(z);
      _speak(line);
    }
    _changed();
  }

  /// A free tile at or near ([x], [y]).
  (int, int) _nearestFree(int x, int y) {
    if (rt.inBounds(x, y) && !rt.blocked[y][x] && rt.mobAt(x, y) == null) return (x, y);
    for (var r = 1; r <= 5; r++) {
      for (var dy = -r; dy <= r; dy++) {
        for (var dx = -r; dx <= r; dx++) {
          if (dx.abs() != r && dy.abs() != r) continue;
          final nx = x + dx;
          final ny = y + dy;
          if (rt.inBounds(nx, ny) && !rt.blocked[ny][nx] && rt.mobAt(nx, ny) == null) {
            return (nx, ny);
          }
        }
      }
    }
    return (rt.def.spawnX, rt.def.spawnY);
  }

  // ================================================================== maps

  /// Builds [id] and puts the player at ([x], [y]).
  void _enterMap(String id, int x, int y, Dir dir, {required bool announce}) {
    var mapId = id;
    if (mapId == 'house') mapId = 'house${save.houseLevel}';
    final def = world.maps[mapId] ?? world.maps['town']!;
    final m = MapRuntime(def);

    for (final o in def.objects) {
      final k = world.kinds[o.kind];
      if (k != null) m.objects.add(ObjInst(k, o.x, o.y));
    }
    // furniture the learner put in the house
    for (final s in def.slots) {
      final fid = save.placed[s.id];
      if (fid == null) continue;
      final fd = content.furnitureDef(fid);
      final k = fd == null ? null : world.kinds[fd.sprite];
      if (k != null) m.objects.add(ObjInst(k, s.x, s.y, slot: s.id));
    }
    // leaves: a different handful each day, minus those already swept
    if (def.leaf.isNotEmpty) {
      for (final spot in _leafToday) {
        final key = '${spot[0]},${spot[1]}';
        if (save.sweptSpots.contains(key)) continue;
        final k = world.kinds[(spot[0] + spot[1]) % 2 == 0 ? 'leaf0' : 'leaf1'];
        if (k != null) m.objects.add(ObjInst(k, spot[0], spot[1], spot: key));
      }
    }
    m.rebuild(world);

    for (final n in def.npcs) {
      m.mobs.add(Mob(x: n.x, y: n.y, dir: n.dir, wander: n.wander, npcId: n.id, visitor: n.visitor)
        ..idle = 0.5 + rng.nextDouble() * 3);
    }
    for (final a in def.animals) {
      m.mobs.add(Mob(x: a.x, y: a.y, dir: Dir.right, wander: a.wander, animal: a.kind, water: a.water)
        ..idle = 0.5 + rng.nextDouble() * 3);
    }
    for (final c in def.cars) {
      m.cars.add(Car(c.lane, c.dir, c.x, c.sprite, c.speed));
    }
    rt = m;

    final (fx, fy) = _nearestFree(x, y);
    player.tx = fx;
    player.ty = fy;
    player.moving = false;
    player.t = 0;
    player.dir = dir;
    _sitting = false;
    _fishing = null;
    _stepsWalked = 0;
    _crossing = false;
    if (!_outdoors) save.bikeOn = false;
    zone = '';
    _checkZone(announce: announce);
    save.map = def.id.startsWith('house') ? 'house' : def.id;
    save.x = fx;
    save.y = fy;
    _dirty();
    _changed();
  }

  /// The piles of leaves on the street today: a different handful each day.
  List<List<int>> get _leafToday {
    final all = world.maps['town']?.leaf ?? const <List<int>>[];
    final r = Random(save.day * 7919 + 13);
    final copy = [...all]..shuffle(r);
    return copy.take(min(9, copy.length)).toList();
  }

  /// Piles still to sweep today.
  int get leavesLeft {
    var left = 0;
    for (final s in _leafToday) {
      if (!save.sweptSpots.contains('${s[0]},${s[1]}')) left++;
    }
    return left;
  }

  // ================================================================== days

  String _dateKey(DateTime d) =>
      '${d.year.toString().padLeft(4, '0')}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

  void _rollDay() {
    final key = _dateKey(_clock());
    if (save.dayKey != key) {
      if (save.dayKey.isNotEmpty) {
        save.day++;
        _newDay();
      }
      save.dayKey = key;
    }
    if (save.xpDay != key) {
      save.xpDay = key;
      save.xpToday = 0;
    }
  }

  void _newDay() {
    save.waterDone = 0;
    save.waterColor = null;
    save.ordersDone = 0;
    save.sweptSpots.clear();
    save.pickedSpots.clear();
    save.swept = 0;
    save.todayDone.clear();
    _ensurePlan();
  }

  void _tickDay(double dt) {
    _dayCheck += dt;
    if (_dayCheck < 30) return;
    _dayCheck = 0;
    if (_dateKey(_clock()) != save.dayKey && mode == TownMode.world) {
      _rollDay();
      _dirty();
      _changed();
    }
  }

  // ================================================================== knowledge

  /// Whether the learner knows what [l] says well enough to do without English.
  bool isKnown(Line l) {
    final id = l.id;
    if (id == null) return false;
    if (content.concepts.containsKey(id)) return save.conceptKnown(id);
    return save.phraseKnown(id);
  }

  /// Whether the English for [l] is on screen. [peeked] is the ? button.
  bool showEnglish(Line l, {bool peeked = false}) {
    if (l.en.isEmpty || l.en == l.text) return false;
    return assist.show(known: isKnown(l), tapped: peeked);
  }

  void _bumpConcept(String id, int by) {
    final old = save.concepts[id] ?? 0;
    final next = min(TownSave.maxScore, max(0, old + by));
    if (next == old) return;
    save.concepts[id] = next;
    _dirty();
    if (old < TownSave.knownScore && next >= TownSave.knownScore) {
      _reward(4, {'town_words': 1});
    }
  }

  /// Counts a line as met: a word gains a point, a sentence one hearing.
  void _hear(Line l) {
    final id = l.id;
    if (id == null) return;
    final last = _lastHeard[id];
    if (last != null && _time - last < 8) return;
    _lastHeard[id] = _time;
    if (content.concepts.containsKey(id)) {
      _bumpConcept(id, 1);
    } else {
      save.phrases[id] = (save.phrases[id] ?? 0) + 1;
      _dirty();
    }
  }

  void _speak(Line l) {
    final text = l.text.replaceAll('́', '');
    if (text.trim().isEmpty) return;
    onSpeak?.call(text, l.id ?? text);
  }

  /// Say a word or sentence aloud again (the speaker button).
  void say(Line l) => _speak(l);

  // ================================================================== rewards

  static const int xpCapPerDay = 120;

  void _reward(int xp, [Map<String, int> counters = const {}]) {
    final room = max(0, xpCapPerDay - save.xpToday);
    final give = min(xp, room);
    save.xpToday += give;
    _dirty();
    if (give > 0 || counters.isNotEmpty) {
      onReward?.call(TownReward(give, counters: counters));
    }
  }

  void _earn(int n) {
    if (n <= 0) return;
    save.money += n;
    save.totalEarned += n;
    coinPop = coinPopTime > 0 ? coinPop + n : n;
    coinPopTime = 1.8;
    _dirty();
    _changed();
  }

  // ================================================================== toasts

  void _toastLine(Line line, {String? icon, ToastKind kind = ToastKind.word, double seconds = 3.0, bool speak = true}) {
    toast = Toast(line, icon: icon, kind: kind, seconds: seconds);
    _hear(line);
    if (speak) _speak(line);
    _changed();
  }

  void _toastPhrase(String id, {Map<String, Line> subs = const {}, String? icon, bool speak = true}) {
    _toastLine(content.phrase(id, subs: subs), icon: icon, kind: ToastKind.say, speak: speak);
  }

  void _say(String phraseId, Mob? m) {
    _toastPhrase(phraseId);
  }

  void _setAct(PlayerAct a, {double seconds = 0}) {
    act = a;
    if (seconds > 0) {
      _lastAct = a;
      _actTimer = seconds;
    }
  }

  // ================================================================== slots and furniture

  SlotDef? _slotOf(String? id) {
    if (id == null) return null;
    for (final s in rt.def.slots) {
      if (s.id == id) return s;
    }
    return null;
  }

  /// The slots of the house the player is in.
  List<SlotDef> get slots => rt.def.slots;

  bool get inHouse => rt.def.id.startsWith('house');

  /// Furniture owned and not placed, by id.
  int freeFurniture(String id) {
    var placed = 0;
    for (final v in save.placed.values) {
      if (v == id) placed++;
    }
    return (save.furniture[id] ?? 0) - placed;
  }

  /// Pieces that fit a slot and are free to place.
  List<FurnitureDef> placeable(SlotDef s) =>
      [for (final f in content.furniture) if (f.slot == s.cat && freeFurniture(f.id) > 0) f];

  void selectSlot(String? id) {
    decorSlot = id;
    _changed();
  }

  void placeFurniture(String slotId, String furnitureId) {
    final s = _slotOf(slotId);
    final f = content.furnitureDef(furnitureId);
    if (s == null || f == null || f.slot != s.cat) return;
    if (freeFurniture(furnitureId) <= 0) return;
    save.placed[slotId] = furnitureId;
    _refreshFurniture();
    _bumpConcept(furnitureId, 1);
    _speak(content.word(furnitureId));
    _reward(1);
  }

  void removeFurniture(String slotId) {
    if (save.placed.remove(slotId) == null) return;
    _refreshFurniture();
  }

  void _refreshFurniture() {
    rt.objects.removeWhere((o) => o.slot != null);
    for (final s in rt.def.slots) {
      final fid = save.placed[s.id];
      if (fid == null) continue;
      final fd = content.furnitureDef(fid);
      final k = fd == null ? null : world.kinds[fd.sprite];
      if (k != null) rt.objects.add(ObjInst(k, s.x, s.y, slot: s.id));
    }
    rt.rebuild(world);
    _dirty();
    _changed();
  }

  /// Who is the player facing, if anyone (for gifts).
  Mob? get facedNpc {
    final m = rt.mobAt(player.tx + player.dir.dx, player.ty + player.dir.dy);
    return (m != null && m.npcId != null) ? m : null;
  }
}
