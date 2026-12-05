import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/app_settings.dart';
import '../data/deck_repository.dart';
import '../data/models.dart';
import '../screens/review_screen.dart';
import '../srs/scheduler.dart';
import '../theme/app_theme.dart';
import '../ui/app_card.dart';
import 'military_repository.dart';
import 'military_srs.dart';

/// Gives words the learner had already marked as known a starting review
/// schedule, once, the first time the military cards are opened. Without
/// this, everything marked "Got it" under the old flashcards would come back
/// as brand-new.
Future<void> ensureMilitarySeeded(BuildContext context) async {
  final mil = context.read<MilitaryRepository>();
  if (mil.srsSeeded) return;
  final repo = context.read<DeckRepository>();
  await repo.seedReviewStates(
    deckId: MilitarySrs.deckId,
    cardIds: [for (final k in mil.knownKeys) MilitarySrs.cardId(k)],
  );
  await mil.markSrsSeeded();
}

/// Opens the spaced-repetition flashcards over [milDeck]: the same scheduler,
/// grading buttons, sounds and timer as the main flashcards, with the cards'
/// own daily allowance of new words.
Future<void> openMilitaryStudy(
  BuildContext context, {
  required Deck milDeck,
  required Deck realDeck,
  required String title,
}) async {
  await ensureMilitarySeeded(context);
  if (!context.mounted) return;
  final mil = context.read<MilitaryRepository>();
  final settings = context.read<AppSettings>();
  await Navigator.of(context).push(MaterialPageRoute(
    builder: (_) => ReviewScreen(
      deck: milDeck,
      title: title,
      trackDifficult: false,
      progressDeckId: realDeck.id,
      newBudget: () => mil.newRemaining(settings.newCardsPerDay),
      onNewIntroduced: () => mil.addNewToday(),
      onAnswered: (item, grade, after) async {
        // Keep the "known" tick in step with the schedule: a card that has
        // graduated to review counts as known, one just failed does not.
        final key = item.card.id.substring('mil_'.length);
        if (grade == Grade.again) {
          await mil.setKnown([key], false);
        } else if (after.phase == CardPhase.review) {
          await mil.setKnown([key], true);
        }
      },
    ),
  ));
}

/// A summary of one military deck (counts of new, learning and due cards)
/// with a button to study it. Used for each section, the acronyms and the
/// all-military deck.
class MilStudyPanel extends StatefulWidget {
  const MilStudyPanel({
    super.key,
    required this.milDeck,
    required this.realDeck,
    required this.title,
    this.intro,
    this.compact = false,
  });

  final Deck milDeck;
  final Deck realDeck;
  final String title;
  final String? intro;

  /// A card-sized version for lists, instead of a full page.
  final bool compact;

  @override
  State<MilStudyPanel> createState() => _MilStudyPanelState();
}

class _MilStudyPanelState extends State<MilStudyPanel> {
  late Future<DeckStats> _stats = _load();

  Future<DeckStats> _load() async {
    await ensureMilitarySeeded(context);
    if (!mounted) return const DeckStats(total: 0, newCards: 0, learning: 0, dueForReview: 0);
    return context
        .read<DeckRepository>()
        .statsFor(MilitarySrs.deckId, widget.milDeck.cards);
  }

  Future<void> _study() async {
    await openMilitaryStudy(
      context,
      milDeck: widget.milDeck,
      realDeck: widget.realDeck,
      title: widget.title,
    );
    if (mounted) setState(() => _stats = _load());
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final t = Theme.of(context).textTheme;
    final settings = context.watch<AppSettings>();
    final mil = context.watch<MilitaryRepository>();
    final cards = widget.milDeck.cards;

    final body = FutureBuilder<DeckStats>(
      future: _stats,
      builder: (context, snap) {
        final s = snap.data;
        if (s == null) {
          return const Padding(
            padding: EdgeInsets.all(24),
            child: Center(child: CircularProgressIndicator()),
          );
        }
        final limit = settings.newCardsPerDay;
        final allowed = mil.newRemaining(limit);
        final newToday = allowed < 0 ? s.newCards : allowed.clamp(0, s.newCards);
        final ready = s.dueForReview + s.learning + newToday;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: [
                _Count('New', newToday, c.accent),
                _Count('Learning', s.learning, c.caution),
                _Count('Due', s.dueForReview, c.success),
              ],
            ),
            const SizedBox(height: 14),
            FilledButton(
              onPressed: cards.isEmpty ? null : _study,
              child: Text(ready == 0 ? 'Nothing due. Look again' : 'Study $ready'),
            ),
            if (s.newCards > newToday) ...[
              const SizedBox(height: 8),
              Text(
                '${s.newCards - newToday} more new cards wait for tomorrow. '
                'Raise the daily new-card limit in Settings to take more today.',
                style: t.bodySmall?.copyWith(color: c.inkMuted),
                textAlign: TextAlign.center,
              ),
            ],
          ],
        );
      },
    );

    if (widget.compact) {
      return AppCard(child: body);
    }

    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 560),
        child: ListView(
          padding: const EdgeInsets.all(20),
          children: [
            if (widget.intro != null) ...[
              Text(widget.intro!, style: t.bodyMedium),
              const SizedBox(height: 16),
            ],
            AppCard(child: body),
            const SizedBox(height: 14),
            Text(
              '${cards.length} cards. Each is scheduled with spaced repetition, '
              'like the main flashcards: grade a card Again, Hard, Good or Easy '
              'and it comes back sooner or later. A word that appears in more '
              'than one place is one card with one schedule, so studying it in '
              'the all-military deck or in its section counts for both. These '
              'cards have their own daily allowance of new words and do not '
              'use up your main deck\'s.',
              style: t.bodySmall?.copyWith(color: c.inkMuted, height: 1.4),
            ),
          ],
        ),
      ),
    );
  }
}

class _Count extends StatelessWidget {
  const _Count(this.label, this.n, this.color);

  final String label;
  final int n;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    return Column(
      children: [
        Text('$n',
            style: t.headlineSmall?.copyWith(color: color, fontWeight: FontWeight.w800)),
        Text(label, style: t.labelMedium),
      ],
    );
  }
}
