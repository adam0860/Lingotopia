/// How much English the game shows.
enum AssistMode {
  /// English under everything.
  always('Always', 'English under every word and sentence.'),

  /// English only for words and sentences you have not learned yet.
  unknown('Only what I don\'t know', 'English appears for new words and phrases, and goes away once you know them.'),

  /// English hidden, a ? button shows it for the line in front of you.
  tap('When I tap ?', 'Nothing in English until you tap the ? button.'),

  /// No English at all.
  never('Never', 'Everything in the language you are learning.');

  const AssistMode(this.label, this.help);

  final String label;
  final String help;
}

/// Decides whether the English for something is on screen.
class TownAssist {
  const TownAssist(this.mode);

  final AssistMode mode;

  /// [known] is whether the learner already knows it; [tapped] whether they
  /// asked for it with the ? button.
  bool show({required bool known, bool tapped = false}) {
    switch (mode) {
      case AssistMode.always:
        return true;
      case AssistMode.unknown:
        return !known || tapped;
      case AssistMode.tap:
        return tapped;
      case AssistMode.never:
        return false;
    }
  }

  /// Whether the ? button is worth showing.
  bool get hasPeek => mode == AssistMode.tap || mode == AssistMode.unknown;

  /// The next mode when the quick toggle is pressed: English on, then off.
  AssistMode get toggled =>
      mode == AssistMode.never ? AssistMode.always : AssistMode.never;
}

/// How often the game asks a question.
enum QuizRate {
  off('Off', 0),
  rare('Now and then', 150),
  normal('Regularly', 80),
  often('Often', 40);

  const QuizRate(this.label, this.seconds);

  final String label;

  /// Typical gap between questions, in seconds; 0 means none.
  final int seconds;
}
