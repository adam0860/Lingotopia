import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/town/town_assist.dart';
import 'package:lingotopia/town/town_content.dart';
import 'package:lingotopia/town/town_engine.dart';
import 'package:lingotopia/town/town_entities.dart';
import 'package:lingotopia/town/town_quiz.dart';
import 'package:lingotopia/town/town_save.dart';
import 'package:lingotopia/town/town_srs.dart';

import 'town_engine_test.dart' as base;

final String _raw = File('assets/town/content.json').readAsStringSync();
const _langs = ['ru', 'es', 'ar', 'ja'];

void main() {
  group('spaced repetition', () {
    test('right answers push a question later and later; a wrong one brings it back soon', () {
      final s = TownSrs();
      var now = 1000000;
      expect(s.weight('a', now), greaterThan(0), reason: 'a new question is welcome');
      var last = 0;
      for (var i = 0; i < 9; i++) {
        s.grade('a', true, now);
        final wait = s.cards['a']!.due - now;
        expect(wait, greaterThan(last), reason: 'step $i waits longer than the one before');
        last = wait;
        expect(s.weight('a', now), 0, reason: 'not due straight after');
        expect(s.weight('a', now + wait + 1), greaterThan(0), reason: 'due when the wait is over');
        now += wait + 1;
      }
      expect(s.isKnown('a'), true);
      s.grade('a', false, now);
      expect(s.box('a'), TownSrs.ladder.length - 1 - 2 > 0 ? greaterThan(0) : 0);
      expect(s.cards['a']!.due - now, 30000, reason: 'a mistake is back in half a minute');
      expect(s.cards['a']!.lapses, 1);
    });

    test('an overdue question wants asking more than one that has just come due', () {
      final s = TownSrs();
      s.grade('x', true, 0);
      s.grade('y', true, 0);
      final due = s.cards['x']!.due;
      final fresh = s.weight('x', due + 1);
      final stale = s.weight('y', due + 10 * 60 * 1000);
      expect(stale, greaterThan(fresh));
    });

    test('new questions slow down while many are still being learned', () {
      final s = TownSrs();
      final fresh = s.weight('new', 0);
      for (var i = 0; i < TownSrs.learningLimit; i++) {
        s.grade('k$i', false, 0);
      }
      expect(s.weight('new', 0), lessThan(fresh));
    });

    test('it survives being saved', () {
      final save = TownSave();
      save.srs.grade('doing:walk', true, 5000);
      save.srs.grade('did:pet', false, 6000);
      save.done['pet'] = 3;
      save.todayDone.add('pet');
      save.plan = ['fish', 'water'];
      save.planDone.add('fish');
      save.female = true;
      final back = TownSave.fromJson(save.toJson());
      expect(back.srs.box('doing:walk'), 1);
      expect(back.srs.cards['did:pet']!.due, 36000);
      expect(back.done['pet'], 3);
      expect(back.todayDone, {'pet'});
      expect(back.plan, ['fish', 'water']);
      expect(back.planDone, {'fish'});
      expect(back.female, true);
    });

    test('an old save without any of it still opens', () {
      final back = TownSave.fromJson({'name': 'Old', 'money': 5});
      expect(back.srs.total, 0);
      expect(back.plan, isEmpty);
      expect(back.female, false);
    });
  });

  group('what I am doing, did and will do', () {
    for (final lang in _langs) {
      test('every activity has its three sentences and its places ($lang)', () {
        final c = TownContent.parse(_raw, lang);
        expect(c.actions.length, greaterThanOrEqualTo(30));
        for (final a in c.actions.keys) {
          for (final t in ['act', 'past', 'will']) {
            final l = c.actLine(t, a);
            expect(l, isNotNull, reason: '$t $a');
            expect(l!.text.trim(), isNotEmpty);
            expect(l.en, isNotEmpty);
          }
          for (final place in c.acts[a] ?? const <String>[]) {
            for (final t in ['act', 'past', 'will']) {
              expect(c.actLine(t, a, place: place), isNotNull, reason: '$t $a@$place');
            }
          }
        }
        expect(c.teach.toSet(), c.actions.keys.toSet());
      });

      test('the questions can be made for every activity ($lang)', () {
        final c = TownContent.parse(_raw, lang);
        final q = QuizMaker(c, Random(4), weight: (_) => 1, box: (_) => 5);
        for (final a in c.actions.keys) {
          final places = c.acts[a] ?? const <String>[];
          for (final entry in [('act', q.doing), ('past', q.did), ('will', q.will)]) {
            final r = entry.$2(a, places: places)!;
            final want = places.isEmpty ? '${entry.$1}_$a' : '${entry.$1}_$a@${places.first}';
            expect(r.right.id, want);
            expect(r.options.length, 3);
            expect({for (final o in r.options) o.text}.length, 3, reason: 'three different answers for $want');
            expect(r.key, startsWith(entry.$1 == 'act' ? 'doing:' : entry.$1 == 'past' ? 'did:' : 'will:'));
          }
        }
        final t = q.today({'fish', 'pet'})!;
        expect(t.right.id, anyOf('past_fish', 'past_pet'));
        expect(t.key, startsWith('today:'));
        final p = q.plan(['fish', 'water', 'read'])!;
        expect(p.right.id, anyOf('will_fish', 'will_water', 'will_read'));
        expect(p.key, startsWith('plan:'));
        expect(q.today({}), isNull);
      });
    }

    test('the sentence that says where waits until the plain one is known', () {
      final c = TownContent.parse(_raw, 'es');
      var box = 0;
      final q = QuizMaker(c, Random(1), weight: (_) => 1, box: (_) => box);
      expect(q.doing('walk', places: ['sidewalk'])!.right.id, 'act_walk');
      box = QuizMaker.placeAfterBox;
      final r = q.doing('walk', places: ['sidewalk'])!;
      expect(r.right.id, 'act_walk@sidewalk');
      expect(r.right.text, contains('acera'));
      // the wrong answers are the same thing somewhere else, and something else in the same place
      final ids = [for (final o in r.options) o.id];
      expect(ids.where((i) => i!.startsWith('act_walk@')).length, greaterThanOrEqualTo(2));
      expect(ids.any((i) => i!.startsWith('act_bike@sidewalk')), true);
    });

    test('a place with no sentence is skipped', () {
      final c = TownContent.parse(_raw, 'ru');
      final q = QuizMaker(c, Random(1), weight: (_) => 1, box: (_) => 9);
      expect(q.doing('walk', places: ['nowhere', 'park'])!.right.id, 'act_walk@park');
      expect(q.doing('walk', places: ['nowhere'])!.right.id, 'act_walk');
    });

    test('a question that is not due is not asked', () {
      final c = TownContent.parse(_raw, 'es');
      final q = QuizMaker(c, Random(1), weight: (k) => k == 'doing:fish' ? 0 : 1);
      expect(q.doing('fish'), isNull);
      expect(q.doing('walk'), isNotNull);
      final none = QuizMaker(c, Random(1), weight: (_) => 0);
      expect(none.heard(), isNull);
      expect(none.where('kitchen'), isNull);
      expect(none.howMuch(), isNull);
    });

    test('forms for a man or a woman', () {
      final ru = TownContent.parse(_raw, 'ru');
      final m = ru.phrase('past_water').text;
      ru.female = true;
      final f = ru.phrase('past_water').text;
      expect(m, isNot(f));
      expect(m, contains('поли́л '));
      expect(f, contains('полила́ '));
      final es = TownContent.parse(_raw, 'es');
      expect(es.phrase('act_sit').text, 'Estoy sentado.');
      es.female = true;
      expect(es.phrase('act_sit').text, 'Estoy sentada.');
      for (final lang in _langs) {
        for (final female in [false, true]) {
          final c = TownContent.parse(_raw, lang)..female = female;
          for (final id in c.phrases.keys) {
            final t = c.phrase(id).text;
            expect(t.contains('{') && t.contains('/'), false, reason: '$lang $id: $t');
          }
        }
      }
    });

    test('Japanese gets the reading of the whole sentence', () {
      final c = TownContent.parse(_raw, 'ja');
      final l = c.actLine('act', 'walk', place: 'sidewalk')!;
      expect(l.text, '歩道を歩いています。');
      expect(l.reading, 'ほどうをあるいています。');
      final w = c.actLine('will', 'water', place: 'red')!;
      expect(w.text, startsWith('これから'));
    });
  });

  group('the engine and the day', () {
    test('doing something is remembered, with where', () {
      final e = base.make(lang: 'es');
      e.debugDid('pet');
      expect(e.save.done['pet'], 1);
      expect(e.save.todayDone, contains('pet'));
      expect(e.lastDone!.act, 'pet');
      e.debugDid('nonsense');
      expect(e.save.done.containsKey('nonsense'), false);
    });

    test('a new day empties what was done today and plans afresh', () {
      var now = DateTime(2026, 12, 4, 23, 0);
      final e = base.make(plan: true, clock: () => now, tweak: (s) => s.tools.addAll(['fishing_rod']));
      expect(e.save.plan.length, 3);
      e.debugDid('pet');
      expect(e.save.todayDone, isNotEmpty);
      now = DateTime(2026, 12, 5, 8);
      base.run(e, 35);
      expect(e.save.todayDone, isEmpty);
      expect(e.save.planDay, e.save.day);
      expect(e.save.plan.length, 3);
    });

    test('the plan is three different things that can be done', () {
      for (var seed = 1; seed < 12; seed++) {
        final e = base.make(plan: true, seed: seed, tweak: (s) => s.tools.addAll(['broom', 'watering_can', 'fishing_rod']));
        expect(e.save.plan.toSet().length, 3);
        for (final a in e.save.plan) {
          expect(e.doableActs, contains(a));
        }
      }
    });

    test('doing the plan pays, and finishing it pays a bonus once', () {
      final e = base.make(plan: true, seed: 3, tweak: (s) => s.tools.addAll(['broom', 'watering_can', 'fishing_rod']));
      final plan = [...e.save.plan];
      final money = e.save.money;
      e.debugDid(plan[0]);
      expect(e.save.money, money + 3);
      expect(e.nextPlanAct, plan[1]);
      e.debugDid(plan[0]);
      expect(e.save.money, money + 3, reason: 'the same thing twice counts once');
      e.debugDid(plan[1]);
      e.debugDid(plan[2]);
      expect(e.nextPlanAct, isNull);
      expect(e.save.money, money + 3 * 3 + 10);
      expect(e.banner!.line.id, 'plan_done');
      e.debugDid(plan[2]);
      expect(e.save.money, money + 3 * 3 + 10);
    });

    test('an answer is graded: right goes later, wrong comes back in half a minute', () {
      final e = base.make(seed: 3);
      e.quizRate = QuizRate.often;
      var t = 0.0;
      while (e.prompt?.kind != PromptKind.quiz && t < 600) {
        e.update(0.1);
        t += 0.1;
      }
      final q = e.currentQuiz!;
      expect(q.key, isNotNull);
      final now = DateTime(2026, 12, 4, 10).millisecondsSinceEpoch;
      e.answerQuiz((q.correct + 1) % 3);
      expect(e.save.srs.cards[q.key]!.due - now, 30000);
      expect(e.save.srs.box(q.key!), 0);
      e.advance();
      t = 0;
      while (e.prompt?.kind != PromptKind.quiz && t < 600) {
        e.update(0.1);
        t += 0.1;
      }
      final q2 = e.currentQuiz!;
      e.answerQuiz(q2.correct);
      expect(e.save.srs.box(q2.key!), 1);
    });

    test('what has been answered right is not asked again straight away', () {
      final e = base.make(seed: 9);
      e.quizRate = QuizRate.often;
      final seen = <String>[];
      for (var i = 0; i < 25; i++) {
        var t = 0.0;
        while (e.prompt?.kind != PromptKind.quiz && t < 600) {
          e.update(0.1);
          t += 0.1;
        }
        if (e.prompt?.kind != PromptKind.quiz) break;
        final q = e.currentQuiz!;
        seen.add(q.key!);
        e.answerQuiz(q.correct);
        e.advance();
      }
      expect(seen.length, greaterThan(5));
      expect(seen.toSet().length, seen.length, reason: 'with the clock standing still nothing is due twice: $seen');
    });
  });
}
