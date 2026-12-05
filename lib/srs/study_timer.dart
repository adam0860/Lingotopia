/// The clock behind the study timer on the flashcard screen.
///
/// Two things are tracked. [elapsedSeconds] is how long the current session
/// has been going. The optional timer is a countdown the learner sets (5, 20,
/// 30 minutes and so on) that starts when it is set, so choosing "20 minutes"
/// half an hour into a session means twenty more minutes, not "already over".
///
/// Pure Dart with no clock of its own: the screen calls [tick] once a second
/// while the session is on screen and the app is in the foreground.
class StudyTimer {
  StudyTimer({int setting = 0}) {
    setGoal(setting);
  }

  /// The choices offered, in minutes. 0 means off, and [stopwatch] means
  /// "just keep track of the time, with no countdown".
  static const List<int> presets = [5, 10, 15, 20, 30, 45, 60];
  static const int stopwatch = -1;

  int _elapsed = 0;
  int _goalMinutes = 0;
  bool _enabled = false;

  /// Elapsed second at which the timer ends, or null when it is off.
  int? _endsAt;
  bool _alerted = false;

  int get elapsedSeconds => _elapsed;

  /// Whether the learner has the timer on at all (a countdown or just the
  /// stopwatch). When off, nothing is shown and no alert is raised.
  bool get enabled => _enabled;

  /// The countdown length in minutes; 0 when there is none.
  int get goalMinutes => _goalMinutes;

  /// What to store in settings for the current choice.
  int get setting => !_enabled ? 0 : (_endsAt == null ? stopwatch : _goalMinutes);

  bool get hasGoal => _endsAt != null;

  /// Seconds left on the timer, never below zero; null when it is off.
  int? get remainingSeconds =>
      _endsAt == null ? null : (_endsAt! - _elapsed).clamp(0, 1 << 30);

  bool get goalReached => _endsAt != null && _elapsed >= _endsAt!;

  /// True exactly once, on the tick that crosses the end of the timer, so the
  /// screen can show its "time is up" note a single time.
  bool consumeAlert() {
    if (_alerted || !goalReached) return false;
    _alerted = true;
    return true;
  }

  void tick([int seconds = 1]) => _elapsed += seconds;

  /// Sets the timer: [minutes] from now, [stopwatch] to only track the time,
  /// or 0 to turn it off.
  void setGoal(int minutes) {
    if (minutes == 0) {
      _enabled = false;
      _goalMinutes = 0;
      _endsAt = null;
    } else if (minutes < 0) {
      _enabled = true;
      _goalMinutes = 0;
      _endsAt = null;
    } else {
      _enabled = true;
      _goalMinutes = minutes;
      _endsAt = _elapsed + minutes * 60;
    }
    _alerted = false;
  }

  /// Starts the session clock again from zero. A countdown that was running
  /// is restarted for its full length.
  void restart() {
    _elapsed = 0;
    setGoal(setting);
  }

  /// "7:05", or "1:02:09" past an hour.
  static String format(int seconds) {
    final s = seconds < 0 ? 0 : seconds;
    final h = s ~/ 3600;
    final m = (s % 3600) ~/ 60;
    final sec = s % 60;
    final ss = sec.toString().padLeft(2, '0');
    if (h > 0) return '$h:${m.toString().padLeft(2, '0')}:$ss';
    return '$m:$ss';
  }

  /// "5 min", "1 hour".
  static String label(int minutes) {
    if (minutes == 0) return 'Off';
    if (minutes < 0) return 'Stopwatch';
    if (minutes == 60) return '1 hour';
    return '$minutes min';
  }

  /// "12 minutes", "1 minute", "45 seconds" for the done screen.
  static String spoken(int seconds) {
    if (seconds < 60) return '$seconds ${seconds == 1 ? 'second' : 'seconds'}';
    final m = (seconds / 60).round();
    if (m < 60) return '$m ${m == 1 ? 'minute' : 'minutes'}';
    final h = m ~/ 60;
    final r = m % 60;
    final hs = '$h ${h == 1 ? 'hour' : 'hours'}';
    return r == 0 ? hs : '$hs $r min';
  }
}
