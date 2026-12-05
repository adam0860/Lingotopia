import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/data/models.dart';

/// Guards the German, Persian and Hindi decks against the mechanical mistakes a
/// generator can make. (Whether the glosses are *right* needs a reader of each
/// language; tools/generate_deck_new.py and the README describe how they were built.)
void main() {
  final specs = <String, _Spec>{
    'de_core': _Spec('german', 'de', 'de-DE-', false, 10000, RegExp(r'^[A-Za-zÄÖÜäöüß-]+$'),
        RegExp(r'^[^؀-ۿऀ-ॿ]+$')),
    'fa_core': _Spec('persian', 'fa', 'fa-IR-', true, 9860,
        RegExp('^[؀-ۿ‌]+\$'), RegExp('[؀-ۿ]')),
    'hi_core': _Spec('hindi', 'hi', 'hi-IN-', false, 10000, RegExp('^[ऀ-ॿ]+\$'),
        RegExp('[ऀ-ॿ]')),
  };

  for (final e in specs.entries) {
    final id = e.key;
    final s = e.value;
    final raw = jsonDecode(File('assets/decks/${s.file}_core.json').readAsStringSync())
        as Map<String, dynamic>;
    final deck = Deck.fromJson(raw);

    group('${s.file} deck', () {
      test('is registered in the language picker', () {
        final d = DeckDescriptor.byId(id);
        expect(d.id, id);
        expect(d.assetPath, 'assets/decks/${s.file}_core.json');
        expect(d.approxCards, s.count);
      });

      test('has the expected header', () {
        expect(deck.id, id);
        expect(deck.language, s.lang);
        expect(deck.rtl, s.rtl);
        expect(deck.targetVoice, startsWith(s.voice));
        expect(deck.cards.length, s.count);
      });

      test('ranks run 1..N and ids and headwords are unique', () {
        final ids = <String>{};
        final lemmas = <String>{};
        for (var i = 0; i < deck.cards.length; i++) {
          final c = deck.cards[i];
          expect(c.rank, i + 1, reason: c.id);
          expect(ids.add(c.id), isTrue, reason: 'duplicate id ${c.id}');
          expect(lemmas.add(c.lemma), isTrue, reason: 'duplicate ${c.lemma}');
          expect(s.word.hasMatch(c.lemma), isTrue, reason: c.lemma);
        }
      });

      test('every card has a real gloss and a part of speech', () {
        for (final c in deck.cards) {
          expect(c.gloss.trim(), isNotEmpty, reason: c.lemma);
          expect(c.gloss.contains('{{') || c.gloss.contains('}}'), isFalse,
              reason: c.lemma);
          expect(c.pos, isNotEmpty, reason: c.lemma);
          expect(c.posName, isNotEmpty, reason: c.lemma);
        }
      });

      test('sentences are in the language and have a translation', () {
        var sentences = 0;
        for (final c in deck.cards) {
          for (final t in c.sentences) {
            sentences++;
            expect(t.text.trim(), isNotEmpty, reason: t.id);
            expect(s.sentence.hasMatch(t.text), isTrue, reason: t.id);
            expect(t.translation.trim(), isNotEmpty, reason: t.id);
          }
        }
        expect(sentences, raw['sentenceCount']);
      });
    });
  }

  group('German nouns carry their gender', () {
    final deck = Deck.fromJson(
        jsonDecode(File('assets/decks/german_core.json').readAsStringSync())
            as Map<String, dynamic>);
    test('every noun shows an article', () {
      final nouns = deck.cards.where((c) => c.pos == 'n').toList();
      expect(nouns.length, greaterThan(4000));
      for (final c in nouns) {
        expect(RegExp(r'\((der|die|das)(/(der|die|das))*\)$').hasMatch(c.posName),
            isTrue, reason: '${c.lemma}: ${c.posName}');
        if (!c.lemma.contains('-')) {
          expect(c.lemma[0], c.lemma[0].toUpperCase(), reason: c.lemma);
        }
      }
    });

    test('the common words are where they should be', () {
      final top = deck.cards.take(60).map((c) => c.lemma).toSet();
      for (final w in ['sein', 'haben', 'ich', 'nicht', 'und', 'werden']) {
        expect(top, contains(w));
      }
    });
  });

  group('Hindi readings', () {
    final deck = Deck.fromJson(
        jsonDecode(File('assets/decks/hindi_core.json').readAsStringSync())
            as Map<String, dynamic>);
    test('almost every card has a Latin reading', () {
      final with_ = deck.cards.where((c) => (c.reading ?? '').isNotEmpty).length;
      expect(with_ / deck.cards.length, greaterThan(0.99));
    });
    test('a few known words', () {
      final byLemma = {for (final c in deck.cards) c.lemma: c};
      expect(byLemma['पानी']!.reading, 'pānī');
      expect(byLemma['समय']!.reading, 'samay');
      expect(byLemma['किताब']!.reading, 'kitāb');
    });
  });
}

class _Spec {
  _Spec(this.file, this.lang, this.voice, this.rtl, this.count, this.word, this.sentence);
  final String file, lang, voice;
  final bool rtl;
  final int count;
  final RegExp word, sentence;
}
