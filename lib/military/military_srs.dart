import '../data/models.dart';
import 'military_models.dart';

/// Turns the military vocabulary into ordinary flashcards, so it can be
/// studied with the same spaced-repetition scheduler as the main decks.
///
/// Every military card, whichever screen it is studied from, is stored under
/// one deck id ([deckId]) and one card id per term. So a word studied in its
/// section and again in the all-military deck is one card with one schedule.
/// Terms that appear in two sections with the same meaning are one card.
class MilitarySrs {
  MilitarySrs._();

  /// The id every military card's progress is stored under.
  static const String deckId = 'ru_mil';

  static const String _voice = 'ru-RU-DmitryNeural';

  /// Card id for a term or acronym. Keys already differ between the two kinds
  /// (acronym keys start with "a").
  static String cardId(String key) => 'mil_$key';

  static VocabCard termCard(MilTerm t, {required String where, required int rank}) =>
      VocabCard(
        id: cardId(t.key),
        rank: rank,
        lemma: t.plain,
        stressed: t.ru == t.plain ? null : t.ru,
        pos: '',
        posName: where,
        gloss: t.note == null || t.note!.trim().isEmpty ? t.en : '${t.en}\n${t.note}',
        sentences: const [],
      );

  static VocabCard acronymCard(Acronym a, {required String where, required int rank}) =>
      VocabCard(
        id: cardId(a.key),
        rank: rank,
        lemma: a.abbr,
        reading: a.reading,
        spoken: a.speakable,
        pos: '',
        posName: where,
        gloss: _acronymGloss(a),
        sentences: const [],
      );

  static String _acronymGloss(Acronym a) {
    final b = StringBuffer(a.en)..write('\n')..write(a.full);
    if (a.note != null && a.note!.trim().isNotEmpty) b..write('\n')..write(a.note);
    return b.toString();
  }

  static Deck _deck(String name, List<VocabCard> cards, Deck base) => Deck(
        id: deckId,
        name: name,
        language: base.language,
        languageName: base.languageName,
        targetVoice: base.targetVoice.isEmpty ? _voice : base.targetVoice,
        cards: cards,
      );

  /// The cards of one section, in the order the section lists them.
  static Deck sectionDeck(MilSection s, Deck base) {
    final seen = <String>{};
    final cards = <VocabCard>[];
    for (final g in s.groups) {
      for (final t in g.terms) {
        if (!seen.add(t.key)) continue;
        cards.add(termCard(t, where: s.en, rank: cards.length + 1));
      }
    }
    return _deck(s.en, cards, base);
  }

  /// Every acronym.
  static Deck acronymDeck(MilitaryData data, Deck base) {
    final seen = <String>{};
    final cards = <VocabCard>[];
    for (final g in data.acronymGroups) {
      for (final a in g.items) {
        if (!seen.add(a.key)) continue;
        cards.add(acronymCard(a, where: g.en, rank: cards.length + 1));
      }
    }
    return _deck('Acronyms', cards, base);
  }

  /// All military words in one deck, section by section, then the acronyms.
  /// A word that sits in several sections appears once, under the first.
  static Deck allDeck(MilitaryData data, Deck base, {bool acronyms = true}) {
    final seen = <String>{};
    final cards = <VocabCard>[];
    for (final s in data.sections) {
      for (final g in s.groups) {
        for (final t in g.terms) {
          if (!seen.add(t.key)) continue;
          cards.add(termCard(t, where: s.en, rank: cards.length + 1));
        }
      }
    }
    if (acronyms) {
      for (final g in data.acronymGroups) {
        for (final a in g.items) {
          if (!seen.add(a.key)) continue;
          cards.add(acronymCard(a, where: 'Acronyms · ${g.en}', rank: cards.length + 1));
        }
      }
    }
    return _deck('All Russian military', cards, base);
  }
}
