import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/town/town_assist.dart';
import 'package:lingotopia/town/town_content.dart';
import 'package:lingotopia/town/town_engine.dart';
import 'package:lingotopia/town/town_entities.dart';
import 'package:lingotopia/town/town_quiz.dart';
import 'package:lingotopia/town/town_save.dart';
import 'package:lingotopia/town/town_world.dart';

final String _contentRaw = File('assets/town/content.json').readAsStringSync();
final WorldDef _world = WorldDef.parse(File('assets/town/maps.json').readAsStringSync());

TownEngine make({
  String lang = 'es',
  int seed = 1,
  DateTime Function()? clock,
  void Function(TownSave s)? tweak,
  bool plan = false,
}) {
  final save = TownSave()..name = 'Test';
  tweak?.call(save);
  if (!plan && save.plan.isEmpty) {
    // keep the day's plan out of the way of tests about other things
    save.plan = ['none'];
    save.planDay = save.day;
  }
  return TownEngine(
    world: _world,
    content: TownContent.parse(_contentRaw, lang),
    save: save,
    lang: lang,
    random: Random(seed),
    clock: clock ?? () => DateTime(2026, 12, 4, 10),
  );
}

void run(TownEngine e, double seconds) {
  final n = (seconds * 20).round();
  for (var i = 0; i < n; i++) {
    e.update(0.05);
  }
}

void place(TownEngine e, int x, int y, Dir d) {
  e.player
    ..tx = x
    ..ty = y
    ..moving = false
    ..t = 0
    ..dir = d;
}

bool free(TownEngine e, int x, int y) =>
    e.rt.inBounds(x, y) && !e.rt.blocked[y][x] && e.rt.mobAt(x, y) == null;

/// Stands the player on a free tile next to ([x], [y]) facing it.
void standBeside(TownEngine e, int x, int y) {
  for (final d in Dir.values) {
    final nx = x - d.dx;
    final ny = y - d.dy;
    if (free(e, nx, ny) && e.rt.portalAt(nx, ny) == null) {
      place(e, nx, ny, d);
      return;
    }
  }
  fail('nowhere to stand beside $x,$y');
}

int pickChoice(TownEngine e, Prompt p, bool right) {
  TopicStep? step;
  final shown = {for (final c in p.choices) c.line.id};
  for (final list in e.content.topics.values) {
    for (final s in list) {
      // several topics ask the same question with different answers: take the one that matches
      if (s.question != null && s.question == p.line?.id && shown.every((id) => s.ok.contains(id) || s.bad.contains(id))) {
        step = s;
      }
    }
  }
  final enabled = [for (var i = 0; i < p.choices.length; i++) if (p.choices[i].enabled) i];
  if (step == null) return enabled.first;
  final ok = [for (final i in enabled) if (step.ok.contains(p.choices[i].line.id)) i];
  final bad = [for (final i in enabled) if (!step.ok.contains(p.choices[i].line.id)) i];
  if (right || bad.isEmpty) return ok.first;
  return bad.first;
}

/// Plays whatever is on screen to the end.
void drive(TownEngine e, {bool right = true, int max = 300}) {
  var guard = 0;
  while (e.prompt != null && guard++ < max) {
    final p = e.prompt!;
    switch (p.kind) {
      case PromptKind.say:
        e.advance();
      case PromptKind.choose:
        e.choose(pickChoice(e, p, right));
      case PromptKind.quiz:
        if (p.answered) {
          e.advance();
        } else {
          e.answerQuiz(right ? p.correct! : (p.correct! + 1) % p.choices.length);
        }
    }
  }
  expect(guard, lessThan(max), reason: 'the conversation never ended');
}

Dir? freeDir(TownEngine e) {
  for (final d in Dir.values) {
    if (free(e, e.player.tx + d.dx, e.player.ty + d.dy)) return d;
  }
  return null;
}

void main() {
  group('walking', () {
    test('the player starts in the front yard and can walk', () {
      final e = make();
      expect(e.rt.def.id, 'town');
      expect(e.zone, 'front_yard');
      final d = freeDir(e)!;
      final sx = e.player.tx;
      final sy = e.player.ty;
      e.setHeld(d);
      run(e, 0.5);
      expect(e.player.tx != sx || e.player.ty != sy, true);
    });

    test('walls and objects stop the player', () {
      final e = make();
      for (var y = 0; y < e.rt.def.h; y++) {
        for (var x = 0; x < e.rt.def.w; x++) {
          if (!free(e, x, y) || e.rt.portalAt(x, y) != null) continue;
          for (final d in Dir.values) {
            final nx = x + d.dx;
            final ny = y + d.dy;
            if (e.rt.inBounds(nx, ny) && e.rt.blocked[ny][nx]) {
              place(e, x, y, d);
              e.setHeld(d);
              run(e, 1);
              e.setHeld(null);
              expect([e.player.tx, e.player.ty], [x, y]);
              return;
            }
          }
        }
      }
    });

    test('the front door leads in and the mat leads out', () {
      final e = make();
      place(e, 7, 7, Dir.up);
      e.setHeld(Dir.up);
      run(e, 1.5);
      e.setHeld(null);
      expect(e.rt.def.id, 'house1');
      expect(e.fade, 0);
      expect(e.save.map, 'house');
      place(e, 3, 8, Dir.down);
      e.setHeld(Dir.down);
      run(e, 1.5);
      e.setHeld(null);
      expect(e.rt.def.id, 'town');
    });

    test('naming a place counts as meeting the word', () {
      final e = make();
      place(e, 7, 7, Dir.up);
      e.setHeld(Dir.up);
      run(e, 1.5);
      e.setHeld(null);
      expect(e.save.seenZones, isNotEmpty);
      expect(e.save.concepts.values.any((v) => v > 0), true);
    });
  });

  group('talking', () {
    TownEngine facingGrandma({String lang = 'es', int seed = 1}) {
      final e = make(lang: lang, seed: seed);
      final g = e.rt.mobs.firstWhere((m) => m.npcId == 'grandma');
      standBeside(e, g.tx, g.ty);
      return e;
    }

    test('the first meeting teaches names and makes a first step toward friendship', () {
      final e = facingGrandma();
      e.pressA();
      expect(e.prompt?.kind, PromptKind.choose);
      drive(e);
      expect(e.save.met, contains('grandma'));
      expect(e.save.friendship['grandma'], 2);
      expect(e.prompt, isNull);
    });

    test('a wrong answer is answered kindly and the same question comes back', () {
      final e = facingGrandma();
      e.pressA();
      e.choose(pickChoice(e, e.prompt!, false));
      expect(e.prompt!.kind, PromptKind.say);
      expect(e.prompt!.player, true);
      e.advance();
      expect(e.prompt!.line!.id, 'huh');
      e.advance();
      expect(e.prompt!.kind, PromptKind.choose);
      expect(e.prompt!.choices.where((c) => !c.enabled).length, 1);
      drive(e, right: false);
      expect(e.save.friendship['grandma'], 1, reason: 'not a perfect talk');
    });

    test('each topic counts once a day, and friendship, a gift and a friend follow', () {
      final e = facingGrandma();
      final rewards = <TownReward>[];
      e.onReward = rewards.add;
      e.pressA();
      drive(e);
      e.pressA();
      drive(e);
      expect(e.save.bag['bread'], 1, reason: 'grandma hands over bread');
      expect(e.save.friendsAnnounced, contains('grandma'));
      final before = e.save.friendship['grandma'];
      e.pressA();
      drive(e);
      expect(e.save.friendship['grandma'], before, reason: 'nothing new to talk about today');
      expect(rewards.fold<int>(0, (a, r) => a + r.xp), greaterThan(0));
    });

    test('a gift helps friendship once a day', () {
      final e = facingGrandma(seed: 2);
      e.save.bag['apple'] = 2;
      e.giveGift('apple');
      drive(e);
      expect(e.save.friendship['grandma'], 2);
      expect(e.save.bag['apple'], 1);
      e.giveGift('apple');
      expect(e.prompt, isNull);
      expect(e.save.bag['apple'], 1);
    });

    for (final lang in ['ru', 'es', 'ar', 'ja']) {
      test('everyone in town can be talked to ($lang)', () {
        final ids = TownContent.parse(_contentRaw, lang).npcs.keys.toList();
        for (final id in ids) {
          final mapDef = _world.maps.values.firstWhere((m) => m.npcs.any((n) => n.id == id));
          final e = make(lang: lang, seed: 6, tweak: (s) {
            s.map = mapDef.id;
            s.x = mapDef.spawnX;
            s.y = mapDef.spawnY;
          });
          final m = e.rt.mobs.firstWhere((m) => m.npcId == id);
          standBeside(e, m.tx, m.ty);
          e.pressA();
          drive(e);
          if (e.mode != TownMode.world) e.closePanel();
          e.pressA();
          drive(e);
          if (e.mode != TownMode.world) e.closePanel();
          expect(e.save.met, contains(id), reason: id);
        }
      });
    }
  });

  group('the store', () {
    test('buying and selling', () {
      final e = make();
      e.mode = TownMode.shop;
      e.save.money = 10;
      e.buy('broom');
      expect(e.toast!.line.id, 'shop_poor');
      expect(e.save.tools, isNot(contains('broom')));
      e.save.money = 200;
      e.buy('broom');
      expect(e.save.tools, contains('broom'));
      expect(e.save.money, 140);
      e.buy('broom');
      expect(e.toast!.line.id, 'already_have');
      expect(e.save.money, 140);
      e.buy('apple');
      e.buy('lamp');
      expect(e.save.bag['apple'], 1);
      expect(e.save.furniture['lamp'], 1);
      e.selectShopItem('milk');
      expect(e.toast!.line.id, 'shop_price');
      expect(e.toast!.line.text, isNot(contains('{')));
      e.save.bag['carp'] = 2;
      final money = e.save.money;
      e.sell('carp', all: true);
      expect(e.save.money, money + 24);
      expect(e.save.bag.containsKey('carp'), false);
    });

    test('the counter job pays and brings the next customer', () {
      final e = make();
      e.mode = TownMode.shop;
      e.startCounterJob();
      expect(e.mode, TownMode.counter);
      final o = e.order!;
      final money = e.save.money;
      e.counterPick(e.content.groceries.firstWhere((g) => !o.items.contains(g.id)).id);
      expect(e.order!.clean, false);
      for (final id in o.items) {
        e.counterPick(id);
      }
      expect(e.save.money, money + 12, reason: 'no tip after a mistake');
      expect(e.save.ordersDone, 1);
      expect(e.order, isNull);
      run(e, 3);
      expect(e.order, isNotNull);
      e.leaveShop();
      expect(e.mode, TownMode.shop);
      e.leaveShop();
      expect(e.mode, TownMode.world);
    });

    test('six orders is the day\'s limit', () {
      final e = make();
      e.save.ordersDone = 6;
      e.mode = TownMode.shop;
      e.startCounterJob();
      expect(e.mode, TownMode.shop);
      expect(e.toast!.line.id, 'job_tomorrow');
    });
  });

  group('jobs and the street', () {
    test('sweeping leaves pays six coins a pile, and only with a broom', () {
      final e = make();
      final leaf = e.rt.objects.firstWhere((o) => o.spot != null);
      standBeside(e, leaf.x, leaf.y);
      e.pressA();
      expect(e.toast!.line.id, 'need_broom');
      expect(e.rt.objects, contains(leaf));
      e.save.tools.add('broom');
      final money = e.save.money;
      final left = e.leavesLeft;
      e.pressA();
      expect(e.save.money, money + 6);
      expect(e.rt.objects, isNot(contains(leaf)));
      expect(e.leavesLeft, left - 1);
    });

    test('only some of the leaf spots hold leaves, and the pick changes each day', () {
      final a = make();
      expect(a.leavesLeft, 9);
      final b = make(tweak: (s) => s.day = 5);
      expect(b.leavesLeft, 9);
      final sa = {for (final o in a.rt.objects) if (o.spot != null) o.spot};
      final sb = {for (final o in b.rt.objects) if (o.spot != null) o.spot};
      expect(sa, isNot(sb));
    });

    test('watering the flowers someone asked for', () {
      final e = make();
      e.save.tools.add('watering_can');
      e.save.waterColor = 'red';
      ObjInst bed(String c) => e.rt.objects.firstWhere((o) => o.kind.act == 'bed:$c');
      final blue = bed('blue');
      standBeside(e, blue.x, blue.y);
      final money = e.save.money;
      e.pressA();
      expect(e.toast!.line.id, 'water_wrong');
      expect(e.save.money, money);
      final red = bed('red');
      standBeside(e, red.x, red.y);
      e.pressA();
      expect(e.save.money, money + 10);
      expect(e.save.waterDone, 1);
      expect(e.save.waterColor, isNull);
    });

    test('fishing: wait, a bite, reel in', () {
      final e = make(seed: 4);
      e.save.tools.add('fishing_rod');
      var found = false;
      final def = e.rt.def;
      for (var y = 0; y < def.h && !found; y++) {
        for (var x = 0; x < def.w && !found; x++) {
          if (def.groundAt(x, y) != 'W' || e.rt.mobAt(x, y) != null) continue;
          for (final d in Dir.values) {
            final sx = x - d.dx;
            final sy = y - d.dy;
            if (free(e, sx, sy) && def.groundAt(sx, sy) != 'W') {
              place(e, sx, sy, d);
              found = true;
              break;
            }
          }
        }
      }
      expect(found, true);
      e.pressA();
      expect(e.isFishing, true);
      var waited = 0.0;
      while (!e.fishBiting && waited < 10) {
        run(e, 0.1);
        waited += 0.1;
      }
      expect(e.fishBiting, true);
      e.pressA();
      expect(e.isFishing, false);
      expect(e.save.fishCaught, 1);
      expect(e.save.bag.values.fold<int>(0, (a, b) => a + b), 1);
    });

    test('a bite that is ignored gets away', () {
      final e = make(seed: 4);
      e.save.tools.add('fishing_rod');
      final def = e.rt.def;
      outer:
      for (var y = 0; y < def.h; y++) {
        for (var x = 0; x < def.w; x++) {
          if (def.groundAt(x, y) != 'W' || e.rt.mobAt(x, y) != null) continue;
          for (final d in Dir.values) {
            final sx = x - d.dx;
            final sy = y - d.dy;
            if (free(e, sx, sy) && def.groundAt(sx, sy) != 'W') {
              place(e, sx, sy, d);
              break outer;
            }
          }
        }
      }
      e.pressA();
      run(e, 12);
      expect(e.isFishing, false);
      expect(e.save.fishCaught, 0);
    });

    test('benches can be sat on and left again', () {
      final e = make();
      final bench = e.rt.objects.firstWhere((o) => o.kind.act == 'sit');
      standBeside(e, bench.x, bench.y);
      final fromX = e.player.tx;
      final fromY = e.player.ty;
      e.pressA();
      expect(e.sitting, true);
      e.pressB();
      expect(e.sitting, false);
      expect([e.player.tx, e.player.ty], [fromX, fromY]);
    });

    test('cars never drive over the player', () {
      final e = make(seed: 9);
      place(e, 12, 13, Dir.down);
      for (var i = 0; i < 1200; i++) {
        e.update(0.05);
        for (final c in e.rt.cars) {
          if (c.lane != 13) continue;
          final overlaps = c.x < e.player.tx + 1 && c.x + 2 > e.player.tx;
          expect(overlaps, false, reason: 'car at ${c.x} over the player at frame $i');
        }
      }
    });
  });

  group('the house', () {
    TownEngine inside({void Function(TownSave s)? tweak}) {
      final e = make(tweak: (s) {
        s.map = 'house';
        s.x = 3;
        s.y = 8;
        tweak?.call(s);
      });
      expect(e.rt.def.id, 'house1');
      return e;
    }

    test('sleeping starts a new day', () {
      final e = inside();
      final bed = e.rt.objects.firstWhere((o) => o.kind.act == 'sleep');
      standBeside(e, bed.x, bed.y);
      final day = e.save.day;
      e.pressA();
      expect(e.mode, TownMode.sleeping);
      e.save.waterDone = 3;
      e.pressA();
      expect(e.mode, TownMode.world);
      expect(e.save.day, day + 1);
      expect(e.save.waterDone, 0);
      expect(e.sitting, false);
    });

    test('furniture can be bought, placed and taken away', () {
      final e = inside();
      e.save.furniture['plant'] = 1;
      final slot = e.slots.firstWhere((s) => s.cat == 'floor');
      expect(e.placeable(slot).map((f) => f.id), contains('plant'));
      e.placeFurniture(slot.id, 'plant');
      expect(e.rt.objects.any((o) => o.slot == slot.id), true);
      expect(e.freeFurniture('plant'), 0);
      e.placeFurniture(slot.id, 'plant');
      expect(e.save.placed.length, 1);
      e.removeFurniture(slot.id);
      expect(e.rt.objects.any((o) => o.slot == slot.id), false);
      expect(e.freeFurniture('plant'), 1);
    });

    test('a piece only goes where it fits', () {
      final e = inside();
      e.save.furniture['piano'] = 1;
      final floor = e.slots.firstWhere((s) => s.cat == 'floor');
      e.placeFurniture(floor.id, 'piano');
      expect(e.save.placed, isEmpty);
    });

    test('placed furniture comes back with the save', () {
      final e = inside(tweak: (s) {
        s.furniture['lamp'] = 1;
        s.placed['f1'] = 'lamp';
      });
      expect(e.rt.objects.any((o) => o.slot == 'f1'), true);
    });

    test('the builder sells a bigger house', () {
      final e = make(tweak: (s) => s.money = 1000);
      final b = e.rt.mobs.firstWhere((m) => m.npcId == 'builder');
      standBeside(e, b.tx, b.ty);
      e.pressA();
      drive(e);
      expect(e.save.houseLevel, 2);
      expect(e.save.money, 400);
    });
  });

  group('English help', () {
    const known = Line('casa', en: 'house', id: 'house');
    test('each mode shows English when it should', () {
      expect(const TownAssist(AssistMode.always).show(known: true), true);
      expect(const TownAssist(AssistMode.unknown).show(known: true), false);
      expect(const TownAssist(AssistMode.unknown).show(known: false), true);
      expect(const TownAssist(AssistMode.tap).show(known: false), false);
      expect(const TownAssist(AssistMode.tap).show(known: false, tapped: true), true);
      expect(const TownAssist(AssistMode.never).show(known: false, tapped: true), false);
      expect(const TownAssist(AssistMode.never).toggled, AssistMode.always);
      expect(const TownAssist(AssistMode.unknown).toggled, AssistMode.never);
    });

    test('a word stops needing English once it is known', () {
      final e = make();
      e.assistMode = AssistMode.unknown;
      expect(e.showEnglish(known), true);
      e.save.concepts['house'] = 5;
      expect(e.showEnglish(known), false);
      e.assistMode = AssistMode.always;
      expect(e.showEnglish(known), true);
      expect(e.showEnglish(const Line('casa', id: 'house')), false, reason: 'nothing to show');
    });

    test('the corner button flips between English and none', () {
      final e = make();
      e.assistMode = AssistMode.unknown;
      e.toggleEnglish();
      expect(e.assistMode, AssistMode.never);
      e.toggleEnglish();
      expect(e.assistMode, AssistMode.always);
    });

    test('Russian stress marks are not spoken', () {
      final e = make(lang: 'ru');
      String? said;
      e.onSpeak = (t, id) => said = t;
      e.say(const Line('приве́т'));
      expect(said, 'привет');
    });
  });

  group('questions', () {
    TownEngine quizzy({int seed = 3, void Function(TownSave s)? tweak}) {
      final e = make(seed: seed, tweak: tweak);
      e.quizRate = QuizRate.often;
      return e;
    }

    bool waitForQuiz(TownEngine e, [double max = 600]) {
      var t = 0.0;
      while (e.prompt?.kind != PromptKind.quiz && t < max) {
        e.update(0.1);
        t += 0.1;
      }
      return e.prompt?.kind == PromptKind.quiz;
    }

    test('a right answer pays two coins and counts', () {
      final e = quizzy();
      expect(waitForQuiz(e), true);
      final p = e.prompt!;
      expect(p.choices.length, 3);
      final money = e.save.money;
      e.answerQuiz(p.correct!);
      expect(e.save.money, money + 2);
      expect(e.save.quizRight, 1);
      expect(e.quizFeedback!.id, 'fb_right');
      e.advance();
      expect(e.prompt, isNull);
    });

    test('a wrong answer costs nothing but a point on the word', () {
      final e = quizzy(seed: 8);
      expect(waitForQuiz(e), true);
      final money = e.save.money;
      e.answerQuiz((e.prompt!.correct! + 1) % 3);
      expect(e.save.money, money);
      expect(e.save.quizRight, 0);
      expect(e.save.quizTotal, 1);
      expect(e.quizFeedback!.id, 'fb_wrong');
    });

    test('with questions off, none come', () {
      final e = quizzy();
      e.quizRate = QuizRate.off;
      expect(waitForQuiz(e, 900), false);
    });

    test('questions keep coming and always have one right answer', () {
      final e = quizzy(seed: 11);
      for (var i = 0; i < 40; i++) {
        expect(waitForQuiz(e), true, reason: 'question $i');
        final p = e.prompt!;
        final texts = {for (final c in p.choices) c.line.text};
        expect(texts.length, p.choices.length, reason: 'three different answers');
        expect(p.correct, inInclusiveRange(0, p.choices.length - 1));
        e.answerQuiz(i.isEven ? p.correct! : (p.correct! + 1) % p.choices.length);
        e.advance();
      }
      expect(e.save.quizTotal, 40);
    });

    test('B skips a question without penalty', () {
      final e = quizzy(seed: 5);
      expect(waitForQuiz(e), true);
      e.pressB();
      expect(e.prompt, isNull);
      expect(e.save.quizTotal, 0);
    });

    test('town XP is capped for the day but the counters still count', () {
      final e = quizzy(seed: 6, tweak: (s) {
        s.xpDay = '2026-12-04';
        s.xpToday = 119;
      });
      final rewards = <TownReward>[];
      e.onReward = rewards.add;
      expect(waitForQuiz(e), true);
      e.answerQuiz(e.prompt!.correct!);
      expect(rewards.fold<int>(0, (a, r) => a + r.xp), lessThanOrEqualTo(1));
      expect(e.save.xpToday, lessThanOrEqualTo(TownEngine.xpCapPerDay));
      e.advance();
      expect(waitForQuiz(e), true);
      e.answerQuiz(e.prompt!.correct!);
      expect(rewards.any((r) => r.counters.containsKey('town_quiz')), true);
      expect(e.save.xpToday, TownEngine.xpCapPerDay);
    });

    for (final lang in ['ru', 'es', 'ar', 'ja']) {
      test('every kind of question can be made ($lang)', () {
        final c = TownContent.parse(_contentRaw, lang);
        final q = QuizMaker(c, Random(2));
        for (final a in c.actions.keys) {
          final r = q.doing(a)!;
          expect(r.right.id, c.actions[a]);
          expect(r.options.length, 3);
        }
        for (final z in c.zones.keys) {
          expect(q.where(z)!.right.id, c.zones[z]!.where);
        }
        expect(q.what([const QuizObject('house', 'place', 4, 4), const QuizObject('tree', 'garden', 5, 5)]),
            isNotNull);
        expect(q.color([const QuizObject('red', 'color', 1, 1, color: 'red')])!.right.id, 'red');
        expect(q.who('grandma', 1, 1)!.right.id, 'grandma');
        expect(q.heard()!.speak, isNotEmpty);
        expect(q.howMuch()!.options.length, 3);
      });
    }
  });

  group('days', () {
    test('a new calendar day brings a new game day and resets the daily work', () {
      var now = DateTime(2026, 12, 4, 23, 0);
      final e = make(clock: () => now, tweak: (s) {
        s.waterDone = 4;
        s.ordersDone = 6;
      });
      expect(e.save.day, 1);
      now = DateTime(2026, 12, 5, 8);
      run(e, 35);
      expect(e.save.day, 2);
      expect(e.save.waterDone, 0);
      expect(e.save.ordersDone, 0);
    });

    test('a saved game opened the same day stays on its day', () {
      final e = make(tweak: (s) {
        s.dayKey = '2026-12-04';
        s.day = 7;
      });
      expect(e.save.day, 7);
    });
  });

  group('soak', () {
    for (final lang in ['ru', 'ja']) {
      test('random play for a long while never breaks the rules ($lang)', () {
        final rng = Random(77);
        final e = make(lang: lang, seed: 13, tweak: (s) {
          s.money = 5000;
          s.tools.addAll(['broom', 'watering_can', 'fishing_rod', 'bike']);
          s.furniture['plant'] = 2;
        });
        e.quizRate = QuizRate.often;
        const dirs = [Dir.up, Dir.down, Dir.left, Dir.right];
        var held = dirs[0];
        for (var frame = 0; frame < 20000; frame++) {
          if (frame % 12 == 0) {
            held = dirs[rng.nextInt(4)];
            e.setHeld(rng.nextInt(8) == 0 ? null : held);
          }
          if (frame % 17 == 0) e.pressA();
          if (frame % 331 == 0) e.toggleBike();
          if (frame % 997 == 0 && e.mode == TownMode.world && e.prompt == null) {
            e.openPanel(const [
              TownMode.menu,
              TownMode.bag,
              TownMode.words,
              TownMode.friends,
              TownMode.settings,
            ][(frame ~/ 997) % 5]);
          }

          if (e.prompt != null && frame % 3 == 0) {
            final p = e.prompt!;
            switch (p.kind) {
              case PromptKind.say:
                e.advance();
              case PromptKind.choose:
                final open = [for (var i = 0; i < p.choices.length; i++) if (p.choices[i].enabled) i];
                e.choose(open[rng.nextInt(open.length)]);
              case PromptKind.quiz:
                if (p.answered) {
                  e.advance();
                } else {
                  e.answerQuiz(rng.nextInt(p.choices.length));
                }
            }
          }

          switch (e.mode) {
            case TownMode.shop:
              if (frame % 5 == 0) {
                final ids = [
                  ...e.content.groceries.map((g) => g.id),
                  ...e.content.furniture.map((f) => f.id),
                ];
                e.buy(ids[rng.nextInt(ids.length)]);
                if (rng.nextInt(4) == 0) e.startCounterJob();
                if (rng.nextInt(6) == 0) e.leaveShop();
              }
            case TownMode.counter:
              if (frame % 4 == 0) {
                final o = e.order;
                if (o != null) {
                  e.counterPick(rng.nextBool()
                      ? o.items.first
                      : e.content.groceries[rng.nextInt(e.content.groceries.length)].id);
                }
                if (rng.nextInt(30) == 0) e.leaveShop();
              }
            case TownMode.sleeping:
              if (frame % 40 == 0) e.pressA();
            case TownMode.world:
              break;
            default:
              if (frame % 9 == 0) e.pressB();
          }
          e.update(0.05);

          // the rules
          final def = e.rt.def;
          expect(e.player.tx, inInclusiveRange(0, def.w - 1));
          expect(e.player.ty, inInclusiveRange(0, def.h - 1));
          if (!e.sitting) {
            expect(e.rt.blocked[e.player.ty][e.player.tx], false,
                reason: 'player inside something at frame $frame on ${def.id}');
          }
          for (final m in e.rt.mobs) {
            if (m.water || (m.tx == m.homeX && m.ty == m.homeY)) continue;
            expect(e.rt.blocked[m.ty][m.tx], false, reason: '${m.npcId ?? m.animal} stuck at frame $frame');
          }
          expect(e.save.money, greaterThanOrEqualTo(0));
        }
      });
    }
  });
}
