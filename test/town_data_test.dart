import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/town/town_content.dart';
import 'package:lingotopia/town/town_save.dart';
import 'package:lingotopia/town/town_world.dart';

const langs = ['ru', 'es', 'ar', 'ja'];

String contentRaw() => File('assets/town/content.json').readAsStringSync();
WorldDef world() => WorldDef.parse(File('assets/town/maps.json').readAsStringSync());
Set<String> spriteNames() {
  final j = json.decode(File('assets/town/sprites.json').readAsStringSync()) as Map<String, dynamic>;
  return (j['s'] as Map<String, dynamic>).keys.toSet();
}

void main() {
  final w = world();
  final sprites = spriteNames();

  group('town world', () {
    test('every ground, kind and portal points at something that exists', () {
      for (final names in w.ground.values) {
        for (final n in names) {
          expect(sprites, contains(n), reason: 'ground sprite $n');
        }
      }
      for (final k in w.kinds.values) {
        expect(sprites, contains(k.sprite), reason: 'kind ${k.id}');
        expect(k.block.length, k.h, reason: 'block rows of ${k.id}');
        for (final r in k.block) {
          expect(r.length, k.w, reason: 'block width of ${k.id}');
        }
      }
      for (final m in w.maps.values) {
        expect(m.rows.length, m.h, reason: '${m.id} height');
        for (final r in m.rows) {
          expect(r.length, m.w, reason: '${m.id} width');
          for (final ch in r.split('')) {
            expect(w.ground, contains(ch), reason: '${m.id} ground "$ch"');
          }
        }
        for (final o in m.objects) {
          expect(w.kinds, contains(o.kind), reason: '${m.id} object ${o.kind}');
        }
        for (final p in m.portals) {
          final target = p.to == 'house' ? w.maps['house1'] : w.maps[p.to];
          expect(target, isNotNull, reason: '${m.id} portal to ${p.to}');
          expect(p.tx >= 0 && p.ty >= 0 && p.tx < target!.w && p.ty < target.h, true);
        }
      }
    });

    test('every house level has the slots of the one before', () {
      Set<String> ids(String m) => {for (final s in w.maps[m]!.slots) s.id};
      expect(ids('house2'), containsAll(ids('house1')));
      expect(ids('house3'), containsAll(ids('house2')));
    });
  });

  for (final lang in langs) {
    group('town content ($lang)', () {
      final c = TownContent.parse(contentRaw(), lang);

      test('every sentence and word has text', () {
        for (final p in c.phrases.values) {
          expect(p.text.trim(), isNotEmpty, reason: 'phrase ${p.id}');
        }
        for (final k in c.concepts.values) {
          expect(k.text.trim(), isNotEmpty, reason: 'concept ${k.id}');
        }
      });

      test('topics only use sentences that exist and always have a right answer', () {
        for (final e in c.topics.entries) {
          for (final s in e.value) {
            if (s.give != null) {
              expect(c.concepts, contains(s.give), reason: '${e.key} gives ${s.give}');
              continue;
            }
            if (s.say != null) {
              expect(c.phrases, contains(s.say), reason: '${e.key} says ${s.say}');
              continue;
            }
            expect(c.phrases, contains(s.question), reason: '${e.key} question');
            expect(s.ok, isNotEmpty);
            expect(s.bad.length, greaterThanOrEqualTo(2), reason: '${e.key} needs two wrong answers');
            for (final id in [...s.ok, ...s.bad, ...s.reactions.values, if (s.reactionOk != null) s.reactionOk!]) {
              expect(c.phrases, contains(id), reason: '${e.key}: $id');
            }
            for (final id in s.ok) {
              expect(s.bad, isNot(contains(id)), reason: '${e.key}: $id both right and wrong');
            }
          }
        }
        for (final id in [...c.npcs.keys, 'meet', 'howare']) {
          expect(c.topics, contains(id), reason: 'topic for $id');
        }
      });

      test('the town, its people and its zones are all named', () {
        for (final m in w.maps.values) {
          for (final n in m.npcs) {
            if (n.id != null) expect(c.npcs, contains(n.id), reason: '${m.id} npc ${n.id}');
          }
          for (final z in m.zones) {
            expect(c.zones, contains(z.id), reason: 'zone ${z.id}');
          }
          expect(c.zones, contains(m.defaultZone));
        }
        for (final z in c.zones.values) {
          expect(c.concepts, contains(z.concept));
          expect(c.phrases, contains(z.where));
        }
        for (final k in w.kinds.values) {
          if (k.concept != null) expect(c.concepts, contains(k.concept), reason: 'kind ${k.id}');
        }
        for (final n in c.npcs.values) {
          expect(c.concepts, contains(n.concept));
          expect(sprites, contains('${n.sprite}_d0'));
        }
      });

      test('everything for sale has a name, an icon and a spoken price', () {
        for (final g in [...c.groceries, ...c.tools, ...c.fish]) {
          expect(c.concepts, contains(g.id), reason: g.id);
          expect(sprites, contains(g.icon), reason: g.icon);
        }
        for (final g in c.groceries) {
          expect(c.money, contains(g.price), reason: 'price of ${g.id}');
        }
        for (final f in c.furniture) {
          expect(c.concepts, contains(f.id));
          expect(w.kinds, contains(f.sprite));
          expect(c.money, contains(f.price));
        }
        for (final p in [...c.tools.map((t) => t.price), ...c.housePrices.values, ...c.pay.values]) {
          expect(c.money, contains(p), reason: 'amount $p');
        }
        for (final n in c.zones.keys) {
          expect(c.phrases, contains(c.zones[n]!.where));
        }
        for (final id in ['shop_price', 'shop_pay', 'job_pay', 'fish_caught', 'order_customer']) {
          expect(c.phrases[id]!.text, contains('{'), reason: '$id keeps its blanks');
        }
        final line = c.phrase('shop_price', subs: {'item': c.word('apple'), 'price': c.moneyLine(3)});
        expect(line.text, isNot(contains('{')));
        expect(c.orderList(['apple', 'bread']).text, isNotEmpty);
      });

      test('word and sentence ids never collide', () {
        expect(c.concepts.keys.toSet().intersection(c.phrases.keys.toSet()), isEmpty);
      });
    });
  }

  group('town save', () {
    test('survives a round trip through json', () {
      final s = TownSave()
        ..name = 'Zoë'
        ..look = 2
        ..money = 123
        ..houseLevel = 2
        ..day = 9
        ..dayKey = '2026-12-04'
        ..waterColor = 'red';
      s.tools.addAll(['broom', 'bike']);
      s.bag['apple'] = 3;
      s.furniture['lamp'] = 1;
      s.placed['f1'] = 'lamp';
      s.friendship['grandma'] = 5;
      s.concepts['house'] = 7;
      s.phrases['hello'] = 2;
      s.met.add('grandma');
      s.sweptSpots.add('3,4');
      final back = TownSave.fromJson(json.decode(json.encode(s.toJson())) as Map<String, dynamic>);
      expect(back.toJson(), s.toJson());
      expect(back.conceptKnown('house'), true);
      expect(back.phraseKnown('hello'), false);
    });

    test('an empty or damaged save still loads', () {
      final s = TownSave.fromJson(<String, dynamic>{'look': 99, 'houseLevel': 0, 'bag': 'nonsense'});
      expect(s.look, 2);
      expect(s.houseLevel, 1);
      expect(s.bag, isEmpty);
    });
  });
}
