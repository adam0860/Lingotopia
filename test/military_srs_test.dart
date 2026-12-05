import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/data/models.dart';
import 'package:lingotopia/military/military_models.dart';
import 'package:lingotopia/military/military_repository.dart';
import 'package:lingotopia/military/military_srs.dart';
import 'package:shared_preferences/shared_preferences.dart';

const base = Deck(
  id: 'ru_core',
  name: 'Russian',
  language: 'ru',
  languageName: 'Russian',
  targetVoice: 'ru-RU-DmitryNeural',
  cards: [],
);

MilitaryData load() =>
    MilitaryData.parse(File('assets/military/ru_military.json').readAsStringSync());

void main() {
  final data = load();

  group('military cards', () {
    test('every section becomes a deck of unique cards under the military id', () {
      for (final s in data.sections) {
        final d = MilitarySrs.sectionDeck(s, base);
        expect(d.id, MilitarySrs.deckId);
        expect(d.cards, isNotEmpty, reason: s.id);
        expect(d.cards.map((c) => c.id).toSet().length, d.cards.length, reason: s.id);
        expect(d.cards.first.rank, 1);
        expect(d.cards.last.rank, d.cards.length);
      }
    });

    test('the all deck holds every distinct word and acronym once', () {
      final all = MilitarySrs.allDeck(data, base);
      final keys = <String>{
        for (final s in data.sections) for (final t in s.terms) t.key,
        for (final a in data.acronyms) a.key,
      };
      expect(all.cards.length, keys.length);
      expect(all.cards.map((c) => c.id).toSet().length, all.cards.length);
      expect(all.cards.length, greaterThan(4000));
    });

    test('a word studied in its section is the same card in the all deck', () {
      final all = MilitarySrs.allDeck(data, base).cards.map((c) => c.id).toSet();
      for (final s in data.sections) {
        for (final c in MilitarySrs.sectionDeck(s, base).cards) {
          expect(all.contains(c.id), isTrue, reason: '${s.id} ${c.lemma}');
        }
      }
    });

    test('the acronym deck matches the data', () {
      final d = MilitarySrs.acronymDeck(data, base);
      expect(d.cards.length, data.acronyms.map((a) => a.key).toSet().length);
    });

    test('term cards show the stress mark and speak the plain form', () {
      final t = data.section('artillery')!.terms.firstWhere((t) => t.ru != t.plain);
      final c = MilitarySrs.termCard(t, where: 'x', rank: 1);
      expect(c.displayLemma, t.ru);
      expect(c.speakableLemma, t.plain);
      expect(c.id, 'mil_${t.key}');
      expect(c.gloss.startsWith(t.en), isTrue);
    });

    test('acronym cards speak the letters one by one and carry the expansion', () {
      final a = data.acronyms.firstWhere((a) => a.abbr == 'БМП');
      final c = MilitarySrs.acronymCard(a, where: 'x', rank: 1);
      expect(c.lemma, 'БМП');
      expect(c.speakableLemma, a.speakable);
      expect(c.speakableLemma.contains('-'), isFalse);
      expect(c.gloss, contains(a.en));
      expect(c.gloss, contains(a.full));
      expect(c.id.startsWith('mil_a'), isTrue);
    });

    test('ordinary cards still speak their lemma', () {
      const c = VocabCard(
          id: 'x_1', rank: 1, lemma: 'дом', pos: 'n', posName: 'noun', gloss: 'house', sentences: []);
      expect(c.speakableLemma, 'дом');
    });
  });

  group('daily allowance for new military cards', () {
    setUp(() => SharedPreferences.setMockInitialValues({}));

    Future<MilitaryRepository> repo() async =>
        MilitaryRepository(await SharedPreferences.getInstance());

    test('counts new cards today and what is left', () async {
      final r = await repo();
      final day = DateTime(2026, 12, 4, 9);
      expect(r.newToday(at: day), 0);
      expect(r.newRemaining(20, at: day), 20);
      for (var i = 0; i < 5; i++) {
        await r.addNewToday(at: day);
      }
      expect(r.newToday(at: day), 5);
      expect(r.newRemaining(20, at: day), 15);
      expect(r.newRemaining(3, at: day), 0);
    });

    test('resets the next day, and a negative limit means unlimited', () async {
      final r = await repo();
      final day = DateTime(2026, 12, 4, 23);
      await r.addNewToday(at: day);
      expect(r.newToday(at: DateTime(2026, 12, 5, 0, 1)), 0);
      expect(r.newRemaining(-1, at: day), -1);
    });

    test('survives a restart', () async {
      final r = await repo();
      final day = DateTime(2026, 12, 4, 9);
      await r.addNewToday(at: day);
      final again = await repo();
      expect(again.newToday(at: day), 1);
    });

    test('remembers that the one-time seeding is done', () async {
      final r = await repo();
      expect(r.srsSeeded, isFalse);
      await r.markSrsSeeded();
      expect((await repo()).srsSeeded, isTrue);
    });

    test('exposes the known keys for seeding', () async {
      final r = await repo();
      await r.setKnown(['a', 'b'], true);
      expect(r.knownKeys, {'a', 'b'});
    });
  });
}
