import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/srs/study_timer.dart';

void main() {
  group('StudyTimer', () {
    test('starts off, and an off timer never alerts', () {
      final t = StudyTimer();
      expect(t.enabled, isFalse);
      expect(t.hasGoal, isFalse);
      expect(t.setting, 0);
      t.tick(10000);
      expect(t.goalReached, isFalse);
      expect(t.consumeAlert(), isFalse);
      expect(t.remainingSeconds, isNull);
    });

    test('a countdown counts down and alerts exactly once', () {
      final t = StudyTimer(setting: 5);
      expect(t.enabled, isTrue);
      expect(t.remainingSeconds, 300);
      t.tick(299);
      expect(t.consumeAlert(), isFalse);
      expect(t.remainingSeconds, 1);
      t.tick();
      expect(t.goalReached, isTrue);
      expect(t.remainingSeconds, 0);
      expect(t.consumeAlert(), isTrue);
      expect(t.consumeAlert(), isFalse);
      t.tick(60);
      expect(t.remainingSeconds, 0);
      expect(t.elapsedSeconds, 360);
    });

    test('a timer set mid-session counts from the moment it is set', () {
      final t = StudyTimer();
      t.tick(30 * 60);
      t.setGoal(20);
      expect(t.goalReached, isFalse);
      expect(t.remainingSeconds, 20 * 60);
      t.tick(20 * 60);
      expect(t.consumeAlert(), isTrue);
    });

    test('adding more time re-arms the alert', () {
      final t = StudyTimer(setting: 5);
      t.tick(300);
      expect(t.consumeAlert(), isTrue);
      t.setGoal(5);
      expect(t.goalReached, isFalse);
      t.tick(300);
      expect(t.consumeAlert(), isTrue);
    });

    test('the stopwatch tracks time with no countdown or alert', () {
      final t = StudyTimer(setting: StudyTimer.stopwatch);
      expect(t.enabled, isTrue);
      expect(t.hasGoal, isFalse);
      expect(t.setting, StudyTimer.stopwatch);
      t.tick(5000);
      expect(t.goalReached, isFalse);
      expect(t.consumeAlert(), isFalse);
    });

    test('turning it off keeps the elapsed time but stops alerts', () {
      final t = StudyTimer(setting: 5);
      t.tick(100);
      t.setGoal(0);
      expect(t.enabled, isFalse);
      expect(t.elapsedSeconds, 100);
      t.tick(1000);
      expect(t.consumeAlert(), isFalse);
    });

    test('restart zeroes the clock and restarts a countdown at full length', () {
      final t = StudyTimer(setting: 10);
      t.tick(400);
      t.restart();
      expect(t.elapsedSeconds, 0);
      expect(t.remainingSeconds, 600);
      expect(t.setting, 10);
      final s = StudyTimer(setting: StudyTimer.stopwatch)..tick(50);
      s.restart();
      expect(s.elapsedSeconds, 0);
      expect(s.setting, StudyTimer.stopwatch);
    });

    test('the settings value round-trips', () {
      for (final v in [0, StudyTimer.stopwatch, ...StudyTimer.presets]) {
        expect(StudyTimer(setting: v).setting, v);
      }
    });

    test('presets include the ones asked for', () {
      expect(StudyTimer.presets, containsAll([5, 20, 30]));
    });

    test('formatting', () {
      expect(StudyTimer.format(0), '0:00');
      expect(StudyTimer.format(65), '1:05');
      expect(StudyTimer.format(1800), '30:00');
      expect(StudyTimer.format(3725), '1:02:05');
      expect(StudyTimer.format(-4), '0:00');
      expect(StudyTimer.label(0), 'Off');
      expect(StudyTimer.label(StudyTimer.stopwatch), 'Stopwatch');
      expect(StudyTimer.label(30), '30 min');
      expect(StudyTimer.label(60), '1 hour');
      expect(StudyTimer.spoken(1), '1 second');
      expect(StudyTimer.spoken(45), '45 seconds');
      expect(StudyTimer.spoken(60), '1 minute');
      expect(StudyTimer.spoken(20 * 60), '20 minutes');
      expect(StudyTimer.spoken(3600), '1 hour');
      expect(StudyTimer.spoken(5400), '1 hour 30 min');
    });
  });
}
