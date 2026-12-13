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
    'uk_core': _Spec('ukrainian', 'uk', 'uk-UA-', false, 10000,
        RegExp("^[А-Яа-яЄєІіЇїҐґ'’ʼ-]+\$"), RegExp('[Ѐ-ӿ]')),
    'sv_core': _Spec('swedish', 'sv', 'sv-SE-', false, 9443,
        RegExp(r'^[a-zåäöéü]+(-[a-zåäöéü]+)?$'), RegExp(r'^[^Ѐ-ӿ؀-ۿऀ-ॿ฀-๿]+$')),
    'nl_core': _Spec('dutch', 'nl', 'nl-NL-', false, 10000,
        RegExp(r'^[a-zéèëïöüáóíúêôç]+(-[a-zéèëïöüáóíúêôç]+)?$'),
        RegExp(r'^[^Ѐ-ӿ؀-ۿऀ-ॿ฀-๿]+$')),
    'th_core': _Spec('thai', 'th', 'th-TH-', false, 8793, RegExp('^[ก-๎]+\$'),
        RegExp('[ก-๛]')),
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

  group('Ukrainian stress marks', () {
    final deck = Deck.fromJson(
        jsonDecode(File('assets/decks/ukrainian_core.json').readAsStringSync())
            as Map<String, dynamic>);
    test('a marked form is the headword plus an acute accent', () {
      var marked = 0;
      for (final c in deck.cards) {
        final st = c.stressed;
        if (st == null || st.isEmpty) continue;
        marked++;
        expect(st.replaceAll('\u0301', ''), c.lemma, reason: c.lemma);
        expect(st.contains('\u0301'), isTrue, reason: c.lemma);
      }
      expect(marked, greaterThan(8000));
    });
    test('no Russian-only letters', () {
      for (final c in deck.cards) {
        expect(RegExp('[ыэёъ]').hasMatch(c.lemma), isFalse, reason: c.lemma);
      }
    });
    test('the common words are where they should be', () {
      final top = deck.cards.take(80).map((c) => c.lemma).toSet();
      for (final w in ['бути', 'не', 'мати', 'я', 'ми']) {
        expect(top, contains(w));
      }
    });
  });

  group('Swedish, Dutch and Thai', () {
    Deck load(String f) => Deck.fromJson(
        jsonDecode(File('assets/decks/$f.json').readAsStringSync()) as Map<String, dynamic>);

    test('Swedish nouns say en or ett only when they say one of them', () {
      final deck = load('swedish_core');
      var gendered = 0;
      for (final c in deck.cards.where((c) => c.pos == 'n')) {
        if (c.posName == 'noun') continue;
        gendered++;
        expect(RegExp(r'^noun \((en|ett)\)$').hasMatch(c.posName), isTrue,
            reason: '${c.lemma}: ${c.posName}');
      }
      expect(gendered, greaterThan(2500));
      final by = {for (final c in deck.cards) c.lemma: c};
      expect(by['hus']!.posName, 'noun (ett)');
      expect(by['bil']!.posName, 'noun (en)');
      expect(by['barn']!.posName, 'noun (ett)');
      expect(by['dag']!.posName, 'noun (en)');
    });

    test('Dutch de/het labels agree with the word lists', () {
      final deck = load('dutch_core');
      final by = {for (final c in deck.cards) c.lemma: c};
      expect(by['huis']!.posName, 'noun (het)');
      expect(by['man']!.posName, 'noun (de)');
      expect(by['meisje']!.posName, 'noun (het)');
      expect(by['vriendin']!.posName, 'noun (de)');
      for (final c in deck.cards.where((c) => c.posName.startsWith('noun ('))) {
        expect(RegExp(r'^noun \((de|het)\)$').hasMatch(c.posName), isTrue,
            reason: '${c.lemma}: ${c.posName}');
      }
    });

    test('the common words are where they should be', () {
      final sv = load('swedish_core').cards.take(60).map((c) => c.lemma).toSet();
      for (final w in ['vara', 'jag', 'och', 'inte', 'ha']) {
        expect(sv, contains(w));
      }
      final nl = load('dutch_core').cards.take(60).map((c) => c.lemma).toSet();
      for (final w in ['zijn', 'ik', 'het', 'niet', 'hebben']) {
        expect(nl, contains(w));
      }
      final th = load('thai_core').cards.take(80).map((c) => c.lemma).toSet();
      for (final w in ['เป็น', 'ไม่', 'ได้', 'มี', 'ไป']) {
        expect(th, contains(w));
      }
    });

    test('Thai cards carry a romanization with tone marks for most words', () {
      final deck = load('thai_core');
      final with_ = deck.cards.where((c) => (c.reading ?? '').isNotEmpty).length;
      expect(with_ / deck.cards.length, greaterThan(0.9));
      final by = {for (final c in deck.cards) c.lemma: c};
      expect(by['ไม่']!.pos, 'adv');
      expect(by['เป็น']!.pos, 'v');
      expect(by['ต้อง']!.gloss, contains('must'));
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
