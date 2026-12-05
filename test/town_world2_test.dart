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

/// An engine standing on [mapId]'s spawn point.
TownEngine _at(String mapId, {String lang = 'es', void Function(dynamic s)? tweak}) {
  final def = _world.maps[mapId]!;
  final e = base.make(lang: lang, seed: 3, tweak: (s) {
    s.map = mapId;
    s.x = def.spawnX;
    s.y = def.spawnY;
    s.money = 50;
    tweak?.call(s);
  });
  e.quizRate = QuizRate.off; // a question popping up would take the next button press
  return e;
}

ObjInst _object(TownEngine e, String act) => e.rt.objects.firstWhere((o) => o.kind.act == act);

void _use(TownEngine e, ObjInst o) {
  base.standBeside(e, o.x, o.y);
  e.pressA();
  base.run(e, 3);
}

void main() {
  group('the new places', () {
    test('the school, café and trail are on the map and joined to the town', () {
      for (final id in ['school', 'cafe', 'trail']) {
        expect(_world.maps[id], isNotNull, reason: id);
      }
      final town = _world.maps['town']!;
      for (final to in ['school', 'cafe', 'trail']) {
        expect(town.portals.any((p) => p.to == to), true, reason: to);
        expect(_world.maps[to]!.portals.any((p) => p.to == 'town'), true, reason: 'way back from $to');
      }
    });

    for (final lang in _langs) {
      test('every zone has a name and a sentence ($lang)', () {
        final c = TownContent.parse(_raw, lang);
        for (final id in ['street_school', 'schoolyard', 'field', 'hallway', 'classroom', 'library', 'art_room',
          'cafeteria', 'gym', 'cafe', 'trail', 'bridge', 'forest', 'lake', 'lookout']) {
          expect(c.zones[id], isNotNull, reason: id);
        }
      });
    }

    test('every place is somewhere the where-are-we question knows', () {
      final doc = json.decode(_raw) as Map<String, dynamic>;
      final zones = (doc['zones'] as Map).keys.toSet();
      for (final def in _world.maps.values) {
        for (final z in def.zones) {
          expect(zones, contains(z.id), reason: '${def.id}: ${z.id}');
        }
      }
    });

    test('the people have their own conversations to rotate through', () {
      final c = TownContent.parse(_raw, 'ru');
      for (final id in ['newsagent', 'pupil', 'coach', 'teacher', 'librarian', 'barista', 'hiker']) {
        expect(c.npc(id), isNotNull, reason: id);
        final own = c.topics.keys.where((k) => RegExp('^$id\\d*\$').hasMatch(k)).length;
        expect(own, greaterThanOrEqualTo(3), reason: id);
      }
      expect(c.topics.keys.where((k) => k.startsWith('chat_')).length, greaterThanOrEqualTo(8));
    });
  });

  group('lessons', () {
    test('the arithmetic is right', () {
      final doc = json.decode(_raw) as Map<String, dynamic>;
      final topics = doc['topics'] as Map<String, dynamic>;
      final rx = RegExp(r'^ls_(add|sub|mul)_(\d+)_(\d+)$');
      var checked = 0;
      for (final name in ['teacher4', 'teacher5', 'teacher6', 'teacher7']) {
        for (final step in topics[name] as List) {
          final q = (step as Map)['q'] as String?;
          if (q == null) continue;
          final m = rx.firstMatch(q)!;
          final a = int.parse(m[2]!), b = int.parse(m[3]!);
          final r = switch (m[1]) { 'add' => a + b, 'sub' => a - b, _ => a * b };
          expect(step['ok'], ['ls_n_$r'], reason: q);
          expect(step['bad'], isNot(contains('ls_n_$r')), reason: q);
          checked++;
        }
      }
      expect(checked, 16);
    });

    test('weekday questions point at the following and the previous day', () {
      final doc = json.decode(_raw) as Map<String, dynamic>;
      const days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'];
      for (final step in (doc['topics']['teacher8'] as List)) {
        final q = (step as Map)['q'] as String?;
        if (q == null) continue;
        final m = RegExp(r'^ls_(tom|yes)_(\w+)$').firstMatch(q)!;
        final i = days.indexOf(m[2]!);
        final right = days[(i + (m[1] == 'tom' ? 1 : 6)) % 7];
        expect(step['ok'], ['ans_$right'], reason: q);
      }
    });

    test('opposites answer with the opposite word', () {
      final doc = json.decode(_raw) as Map<String, dynamic>;
      const pairs = {
        'big': 'small', 'hot': 'cold', 'old': 'new', 'fast': 'slow', 'tall': 'short',
        'happy': 'sad', 'clean': 'dirty', 'full': 'empty', 'heavy': 'light',
      };
      final both = {...pairs, for (final e in pairs.entries) e.value: e.key};
      for (final name in ['teacher9', 'teacher10']) {
        for (final step in (doc['topics'][name] as List)) {
          final q = (step as Map)['q'] as String?;
          if (q == null) continue;
          final w = q.substring('opp_q_'.length);
          expect(step['ok'], ['ans_${both[w]}'], reason: q);
        }
      }
    });
  });

  group('doing things in the new places', () {
    test('the café: you pay for a cup first, then you can drink it', () {
      final e = _at('cafe');
      final drink = _object(e, 'do:drink');
      _use(e, drink);
      expect(e.toast!.line.id, 'need_order', reason: 'nothing bought yet');
      expect(e.save.cups, 0);

      final menu = _object(e, 'do:order');
      _use(e, menu);
      expect(e.save.cups, 1);
      expect(e.save.money, 47);

      base.run(e, 3);
      _use(e, drink);
      expect(e.save.cups, 0);
      expect(e.save.todayDone, contains('drink'));
    });

    test('with no money there is no coffee', () {
      final e = _at('cafe', tweak: (s) => s.money = 1);
      _use(e, _object(e, 'do:order'));
      expect(e.save.cups, 0);
      expect(e.save.money, 1);
      expect(e.toast!.line.id, 'no_money');
    });

    test('a berry bush gives its berries once a day', () {
      final e = _at('trail');
      final bush = _object(e, 'do:pick');
      _use(e, bush);
      expect(e.save.todayDone, contains('pick'));
      base.run(e, 3);
      e.save.todayDone.clear();
      _use(e, bush);
      expect(e.toast!.line.id, 'already_picked');
      expect(e.save.todayDone, isEmpty);
    });

    test('the sports and school things can all be used', () {
      for (final entry in {'town': ['do:soccer', 'do:basketball', 'do:news'], 'school': ['do:write', 'do:study', 'do:draw', 'do:sing', 'do:eat', 'do:piano']}.entries) {
        for (final act in entry.value) {
          final e = _at(entry.key);
          _use(e, _object(e, act));
          expect(e.save.todayDone, contains(act.substring(3)), reason: act);
        }
      }
    });

    test('the bike works on the trail', () {
      final e = _at('trail', tweak: (s) => s.tools.add('bike'));
      e.toggleBike();
      expect(e.save.bikeOn, true);
    });
  });

  group('conversations rotate', () {
    test('someone you know does not repeat a topic until the others have had a turn', () {
      final e = _at('town');
      final seen = <String>{};
      for (var day = 2; day < 12; day++) {
        e.save.day = day;
        final m = e.rt.mobs.firstWhere((m) => m.npcId == 'grandma');
        base.standBeside(e, m.tx, m.ty);
        e.save.met.add('grandma');
        final before = Set<String>.from(e.save.topicDay.keys);
        e.pressA();
        base.drive(e);
        if (e.mode != TownMode.world) e.closePanel();
        final fresh = e.save.topicDay.keys.where((k) => !before.contains(k) && k.startsWith('grandma|'));
        seen.addAll(fresh);
      }
      expect(seen.length, greaterThanOrEqualTo(8), reason: 'ten days of visits touched many topics: $seen');
    });
  });
}
