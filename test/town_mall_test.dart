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
final Map<String, dynamic> _sprites =
    (json.decode(File('assets/town/sprites.json').readAsStringSync()) as Map<String, dynamic>)['s'] as Map<String, dynamic>;
const _langs = ['ru', 'es', 'ar', 'ja'];

TownEngine _at(String mapId, {String lang = 'es', void Function(dynamic s)? tweak}) {
  final def = _world.maps[mapId]!;
  final e = base.make(lang: lang, seed: 3, tweak: (s) {
    s.map = mapId;
    s.x = def.spawnX;
    s.y = def.spawnY;
    s.money = 100;
    tweak?.call(s);
  });
  e.quizRate = QuizRate.off;
  return e;
}

/// Walks up to a clerk or cook, talks until the catalogue opens.
void _openShop(TownEngine e, String npc) {
  final m = e.rt.mobs.firstWhere((m) => m.npcId == npc);
  base.standBeside(e, m.tx, m.ty);
  e.save.met.add(npc);
  e.pressA();
  base.drive(e);
}

/// The restaurants of the Avenue are shops too, but they live on their own maps (town_places_test.dart).
const _dining = {'trattoria', 'steakhouse', 'bistro', 'curry', 'seafood', 'diner', 'mess'};

void main() {
  final doc = json.decode(_raw) as Map<String, dynamic>;
  final shops = Map<String, dynamic>.of(doc['shops'] as Map<String, dynamic>)..removeWhere((k, _) => _dining.contains(k));

  group('the mall: data', () {
    test('there are 20 shops and a lot to buy', () {
      expect(shops.length, 20);
      expect(shops.values.where((s) => (s as Map)['food'] == true).length, 8);
      var items = 0;
      for (final s in shops.values) {
        final list = (s as Map)['items'] as List;
        expect(list.length, greaterThanOrEqualTo(5), reason: '${s['concept']}');
        items += list.length;
      }
      expect(items, greaterThanOrEqualTo(130));
    });

    test('the floors, the escalators and the lift are joined up', () {
      final m1 = _world.maps['mall1']!, m2 = _world.maps['mall2']!;
      expect(_world.maps['town']!.portals.any((p) => p.to == 'mall1'), true);
      expect(m1.portals.any((p) => p.to == 'town'), true);
      expect(m1.portals.where((p) => p.via == 'escalator').length, 2);
      expect(m2.portals.where((p) => p.via == 'escalator').length, 2);
      expect(m1.portals.where((p) => p.via == 'elevator').length, 1);
      expect(m2.portals.where((p) => p.via == 'elevator').length, 1);
    });

    test('every shop has its person, counter, sign and pictures', () {
      for (final e in shops.entries) {
        final s = e.value as Map<String, dynamic>;
        final npc = s['npc'] as String;
        expect((doc['npcs'] as Map).containsKey(npc), true, reason: npc);
        expect(_sprites.containsKey('sign_${e.key}'), true, reason: 'sign ${e.key}');
        expect((doc['topics'] as Map).containsKey(npc), true, reason: 'topic $npc');
        final onMap = _world.maps.values.where((m) => m.npcs.any((n) => n.id == npc)).length;
        expect(onMap, 1, reason: npc);
        expect(_world.kinds.values.any((k) => k.act == 'npc:$npc'), true, reason: 'counter for $npc');
        for (final it in s['items'] as List) {
          expect(_sprites.containsKey(it['icon']), true, reason: it['icon']);
          expect(it['price'] as int, greaterThan(0));
        }
      }
    });

    for (final lang in _langs) {
      test('every item has a word, a price and a sentence ($lang)', () {
        final c = TownContent.parse(_raw, lang);
        for (final s in c.shops.values.where((s) => !_dining.contains(s.id))) {
          expect(c.concepts.containsKey(s.concept), true, reason: s.concept);
          expect(c.zones['shop_${s.id}'], isNotNull, reason: s.id);
          for (final it in s.items) {
            final w = c.concepts[it.id];
            expect(w, isNotNull, reason: it.id);
            expect(w!.text.trim(), isNotEmpty, reason: it.id);
            expect(c.moneyLine(it.price).text, isNot(matches(RegExp(r'^\d+$'))), reason: '${it.id} ${it.price}');
            final id = s.food ? 'want_${it.id}' : 'lf_${it.id}';
            expect(c.hasPhrase(id) || c.hasPhrase('want_${it.id}') || c.hasPhrase('lf_${it.id}'), true, reason: id);
          }
        }
        for (final id in ['dine', 'tryon', 'arcade', 'escalator', 'elevator']) {
          expect(c.actions.containsKey(id), true, reason: id);
          for (final t in ['act', 'past', 'will']) {
            expect(c.actLine(t, id), isNotNull, reason: '$t $id');
          }
        }
      });
    }

    test('Russian words of two or more vowels carry a stress mark', () {
      final c = TownContent.parse(_raw, 'ru');
      final vowels = RegExp('[аеёиоуыэюя]');
      for (final s in c.shops.values.where((s) => !_dining.contains(s.id))) {
        for (final it in s.items) {
          for (final w in c.concepts[it.id]!.text.split(RegExp(r'[ \-]'))) {
            if (vowels.allMatches(w).length >= 2 && !w.contains('\u0301') && !w.contains("'") && !w.contains('ё')) {
              fail('${it.id}: "$w" has no stress mark');
            }
          }
        }
      }
    });
  });

  group('the mall: playing', () {
    test('a clerk opens a catalogue; buying puts the goods in the bag', () {
      final e = _at('mall1');
      _openShop(e, 'clerk_clothes');
      expect(e.mode, TownMode.catalog);
      expect(e.catalogShop, 'clothes');
      final item = e.catalogItems.first;
      final money = e.save.money;
      e.buy(item.id);
      expect(e.save.bag[item.id], 1);
      expect(e.save.money, money - item.price);
      expect(e.toast!.line.id, 'bought_item');
      e.selectShopItem(item.id);
      expect(e.toast!.line.id, 'shop_price');
      e.leaveShop();
      expect(e.mode, TownMode.world);
      expect(e.toast!.line.id, 'sh_bye');
    });

    test('too poor to buy', () {
      final e = _at('mall1', tweak: (s) => s.money = 0);
      _openShop(e, 'clerk_electronics');
      final item = e.catalogItems.first;
      e.buy(item.id);
      expect(e.save.bag.containsKey(item.id), false);
      expect(e.toast!.line.id, 'shop_poor');
    });

    test('the food court: buy a meal, then eat it at a table', () {
      final e = _at('mall2');
      _openShop(e, 'cook_pizzeria');
      expect(e.mode, TownMode.catalog);
      final dish = e.catalogItems.first;
      e.buy(dish.id);
      e.closePanel();
      expect(e.save.bag[dish.id], 1);
      final table = e.rt.objects.firstWhere((o) => o.kind.act == 'do:dine');
      base.standBeside(e, table.x, table.y);
      e.pressA();
      base.run(e, 3);
      expect(e.save.bag.containsKey(dish.id), false);
      expect(e.toast!.line.id, anyOf('eat_item', 'drink_item'));
      expect(e.save.todayDone, contains('dine'));
      // nothing left: a table asks you to buy something first
      base.run(e, 3);
      e.pressA();
      base.run(e, 3);
      expect(e.toast!.line.id, 'need_food');
    });

    test('the escalator and the lift take you to the other floor and back', () {
      for (final via in ['escalator', 'elevator']) {
        final e = _at('mall1');
        final p = _world.maps['mall1']!.portals.firstWhere((p) => p.via == via);
        base.place(e, p.x, p.y + 1, Dir.up);
        e.setHeld(Dir.up);
        base.run(e, 1.5);
        e.setHeld(null);
        expect(e.rt.def.id, 'mall2', reason: via);
        expect(e.save.todayDone, contains(via));
        final back = _world.maps['mall2']!.portals.firstWhere((q) => q.via == via);
        base.place(e, back.x, back.y + 1, Dir.up);
        e.setHeld(Dir.up);
        base.run(e, 1.5);
        e.setHeld(null);
        expect(e.rt.def.id, 'mall1', reason: via);
      }
    });

    test('the town door leads into the mall and the mat back out', () {
      final e = _at('town');
      final p = _world.maps['town']!.portals.firstWhere((p) => p.to == 'mall1');
      base.place(e, p.x, p.y + 1, Dir.up);
      e.setHeld(Dir.up);
      base.run(e, 1.5);
      e.setHeld(null);
      expect(e.rt.def.id, 'mall1');
      final m = _world.maps['mall1']!;
      final out = m.portals.firstWhere((q) => q.to == 'town');
      base.place(e, out.x, out.y - 1, Dir.down);
      e.setHeld(Dir.down);
      base.run(e, 1.5);
      e.setHeld(null);
      expect(e.rt.def.id, 'town');
    });

    test('trying clothes on and playing the arcade count as doing things', () {
      for (final act in ['do:tryon', 'do:arcade']) {
        final e = _at('mall1');
        final o = e.rt.objects.firstWhere((o) => o.kind.act == act);
        base.standBeside(e, o.x, o.y);
        e.pressA();
        base.run(e, 3);
        expect(e.save.todayDone, contains(act.substring(3)), reason: act);
      }
    });

  });
}
