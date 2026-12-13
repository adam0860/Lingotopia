import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/town/town_assist.dart';
import 'package:lingotopia/town/town_content.dart';
import 'package:lingotopia/town/town_engine.dart';
import 'package:lingotopia/town/town_entities.dart';
import 'package:lingotopia/town/town_world.dart';

import 'town_engine_test.dart' as base;

final String _raw = File('assets/town/content.json').readAsStringSync();
final WorldDef _world = WorldDef.parse(File('assets/town/maps.json').readAsStringSync());
const _langs = ['ru', 'es', 'ar', 'ja'];
const _restaurants = ['trattoria', 'steakhouse', 'bistro', 'curry', 'seafood', 'diner'];
const _newActs = [
  'feed', 'watch', 'salute', 'march', 'shoot', 'clean', 'drive', 'climb', 'fly', 'radio', 'flag', 'exercise', 'guard',
  'camp', 'roast', 'row', 'swim', 'picnic', 'ride', 'pray', 'candle', 'bell', 'organ', 'menu', 'pay', 'tip',
];

TownEngine _at(String mapId, {String lang = 'es'}) {
  final def = _world.maps[mapId]!;
  final e = base.make(lang: lang, seed: 3, tweak: (s) {
    s.map = mapId;
    s.x = def.spawnX;
    s.y = def.spawnY;
    s.money = 100;
  });
  e.quizRate = QuizRate.off;
  return e;
}

void main() {
  final doc = json.decode(_raw) as Map<String, dynamic>;
  final concepts = (doc['concepts'] as List).cast<Map<String, dynamic>>();

  group('the Avenue: the words', () {
    test('a lot of new animals, weapons, church words and places', () {
      int kind(String k) => concepts.where((c) => c['kind'] == k).length;
      expect(kind('animal'), greaterThanOrEqualTo(85));
      expect(kind('military'), greaterThanOrEqualTo(60));
      expect(kind('church'), greaterThanOrEqualTo(10));
      expect(concepts.length, greaterThanOrEqualTo(700));
    });

    test('the animals in the maps all have pictures', () {
      final sprites = (json.decode(File('assets/town/sprites.json').readAsStringSync()) as Map)['s'] as Map;
      final names = (json.decode(File('assets/town/sprites.json').readAsStringSync()) as Map)['animals'] as List;
      final seen = <String>{};
      for (final m in _world.maps.values) {
        for (final a in m.animals) {
          seen.add(a.kind);
          expect(sprites, contains('${a.kind}_0'), reason: a.kind);
          expect(names, contains(a.kind), reason: 'mirrored ${a.kind}');
        }
      }
      expect(seen.length, greaterThanOrEqualTo(80));
    });

    test('the armory shows every piece of kit with its word', () {
      final ex = _world.kinds.values.where((k) => k.id.startsWith('ex_')).toList();
      expect(ex.length, 26);
      for (final k in ex) {
        expect(k.concept, isNotNull, reason: k.id);
      }
      expect(_world.maps['armory']!.objects.where((o) => o.kind.startsWith('ex_')).length, 26);
    });

    for (final lang in _langs) {
      test('the new actions have all three tenses and the places have names ($lang)', () {
        final c = TownContent.parse(_raw, lang);
        for (final id in _newActs) {
          expect(c.actions.containsKey(id), true, reason: id);
          for (final t in ['act', 'past', 'will']) {
            expect(c.actLine(t, id), isNotNull, reason: '$t $id');
          }
        }
        for (final z in ['avenue', 'base', 'zoo', 'wild', 'church', 'row', ..._restaurants]) {
          expect(c.zones, contains(z), reason: z);
        }
      });
    }
  });

  group('the Avenue: the places', () {
    test('everything is joined up both ways', () {
      bool joined(String a, String b) =>
          _world.maps[a]!.portals.any((p) => p.to == b) && _world.maps[b]!.portals.any((p) => p.to == a);
      expect(joined('town', 'avenue'), true);
      for (final m in ['zoo', 'church', 'base', 'wild', 'row']) {
        expect(joined('avenue', m), true, reason: m);
      }
      expect(joined('zoo', 'aquarium'), true);
      for (final m in ['barracks', 'armory', 'mess']) {
        expect(joined('base', m), true, reason: m);
      }
      for (final r in _restaurants) {
        expect(joined('row', 'r_$r'), true, reason: r);
      }
    });

    test('every restaurant has a waiter, a chef and a real menu', () {
      final shops = doc['shops'] as Map<String, dynamic>;
      for (final r in [..._restaurants, 'mess']) {
        final s = shops[r] as Map<String, dynamic>;
        expect(s['food'], true, reason: r);
        expect((s['items'] as List).length, greaterThanOrEqualTo(8), reason: r);
        final npc = s['npc'] as String;
        expect((doc['topics'] as Map).containsKey(npc), true, reason: npc);
        if (r != 'mess') expect((doc['npcs'] as Map).containsKey('chef_$r'), true, reason: r);
      }
    });
  });

  group('the Avenue: playing', () {
    test('in the zoo you feed an animal', () {
      final e = _at('zoo');
      final m = e.rt.mobs.firstWhere((m) => m.animal == 'lion');
      base.standBeside(e, m.tx, m.ty);
      e.pressA();
      base.run(e, 3);
      expect(e.save.done['feed'], 1);
    });

    test('in the aquarium you watch the fish', () {
      final e = _at('aquarium');
      final m = e.rt.mobs.firstWhere((m) => m.animal == 'shark');
      base.standBeside(e, m.tx, m.ty);
      e.pressA();
      base.run(e, 3);
      expect(e.save.done['watch'], 1);
    });

    test('a restaurant: order from the waiter, then eat at a table', () {
      final e = _at('r_trattoria');
      final m = e.rt.mobs.firstWhere((m) => m.npcId == 'waiter_trattoria');
      base.standBeside(e, m.tx, m.ty);
      e.save.met.add('waiter_trattoria');
      e.pressA();
      base.drive(e);
      expect(e.mode, TownMode.catalog);
      final dish = e.catalogItems.first;
      e.buy(dish.id);
      e.closePanel();
      final table = e.rt.objects.firstWhere((o) => o.kind.act == 'do:dine');
      base.standBeside(e, table.x, table.y);
      e.pressA();
      base.run(e, 3);
      expect(e.save.bag.containsKey(dish.id), false);
      expect(e.save.todayDone, contains('dine'));
    });

    test('the base has things to do', () {
      final acts = {
        for (final m in ['base', 'church', 'wild', 'zoo'])
          for (final o in _world.maps[m]!.objects)
            if (_world.kinds[o.kind]!.act?.startsWith('do:') ?? false) _world.kinds[o.kind]!.act!.substring(3),
      };
      expect(acts, containsAll(['drive', 'fly', 'shoot', 'climb', 'march', 'salute', 'flag', 'pray', 'candle', 'bell',
        'organ', 'camp', 'roast', 'row', 'picnic', 'feed', 'watch', 'ride']));
    });
  });
}
