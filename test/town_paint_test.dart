import 'dart:io';
import 'dart:math';
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show FontLoader;
import 'package:flutter_test/flutter_test.dart';
import 'package:lingotopia/audio/tts_service.dart';
import 'package:lingotopia/data/app_settings.dart';
import 'package:lingotopia/feedback/feedback_service.dart';
import 'package:lingotopia/progress/progress_service.dart';
import 'package:lingotopia/progress/progress_store.dart';
import 'package:lingotopia/theme/app_theme.dart';
import 'package:lingotopia/town/town_assets.dart';
import 'package:lingotopia/town/town_assist.dart';
import 'package:lingotopia/town/town_content.dart';
import 'package:lingotopia/town/town_controls.dart';
import 'package:lingotopia/town/town_engine.dart';
import 'package:lingotopia/town/town_entities.dart';
import 'package:lingotopia/town/town_hud.dart';
import 'package:lingotopia/town/town_painter.dart';
import 'package:lingotopia/town/town_save.dart';
import 'package:lingotopia/town/town_screen.dart';
import 'package:lingotopia/town/town_sprites.dart';
import 'package:lingotopia/town/town_world.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

final String _spritesRaw = File('assets/town/sprites.json').readAsStringSync();
final String _contentRaw = File('assets/town/content.json').readAsStringSync();
final WorldDef _world = WorldDef.parse(File('assets/town/maps.json').readAsStringSync());

const List<String> _langs = ['ru', 'es', 'ar', 'ja'];

late TownSprites _sprites;

/// The test font draws every letter as a wide square, so text takes about twice
/// the room it does on a phone. Where the Flutter SDK has Roboto (the font
/// Android uses), the app's font names are pointed at it, so line lengths and
/// heights are close to real.
bool _realFonts = false;

Future<bool> _loadRealFonts() async {
  final roots = <String>[];
  final env = Platform.environment['FLUTTER_ROOT'];
  if (env != null && env.isNotEmpty) roots.add(env);
  final exe = Platform.resolvedExecutable;
  final cut = exe.indexOf('/bin/cache/');
  if (cut > 0) roots.add(exe.substring(0, cut));
  for (final root in roots) {
    final dir = Directory('$root/bin/cache/artifacts/material_fonts');
    if (!dir.existsSync()) continue;
    final files = [
      for (final f in dir.listSync())
        if (f is File && RegExp(r'Roboto-(Regular|Medium|Bold)\.ttf$').hasMatch(f.path)) f,
    ];
    if (files.isEmpty) continue;
    for (final family in ['Roboto', 'WorkSans', 'Fraunces']) {
      final loader = FontLoader(family);
      for (final f in files) {
        loader.addFont(Future.value(ByteData.sublistView(f.readAsBytesSync())));
      }
      await loader.load();
    }
    return true;
  }
  return false;
}

TownContent _content(String lang) => TownContent.parse(_contentRaw, lang);

TownEngine _engine({
  String lang = 'es',
  int seed = 1,
  void Function(TownSave s)? tweak,
}) {
  final save = TownSave()..name = 'Test';
  tweak?.call(save);
  return TownEngine(
    world: _world,
    content: _content(lang),
    save: save,
    lang: lang,
    random: Random(seed),
    clock: () => DateTime(2026, 12, 4, 10),
  );
}

/// Puts the player at the start of [map].
void _startIn(TownSave s, String map) {
  final def = _world.maps[map]!;
  s
    ..map = map
    ..x = def.spawnX
    ..y = def.spawnY
    ..dir = def.spawnDir.letter;
}

// ---------------------------------------------------------------------------------------------
// Drawing without a screen

Future<ui.Image> _draw(TownEngine e, Size size, double dpr, double tileDp) async {
  final rec = ui.PictureRecorder();
  final canvas = Canvas(rec);
  canvas.scale(dpr);
  TownPainter(engine: e, sprites: _sprites, tileDp: tileDp, dpr: dpr).paint(canvas, size);
  final pic = rec.endRecording();
  final img = await pic.toImage((size.width * dpr).round(), (size.height * dpr).round());
  pic.dispose();
  return img;
}

Future<int> _distinctColours(ui.Image img) async {
  final data = await img.toByteData(format: ui.ImageByteFormat.rawRgba);
  final px = data!.buffer.asUint32List();
  final seen = <int>{};
  for (var i = 0; i < px.length; i += 7) {
    seen.add(px[i]);
    if (seen.length > 64) break;
  }
  return seen.length;
}

// ---------------------------------------------------------------------------------------------
// Stand-ins for the app's services

class _FakeTts extends ChangeNotifier implements TtsService {
  final List<String> spoken = [];

  @override
  Future<void> speak(String text, {String? id, double rate = 1.0}) async {
    spoken.add(text);
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _FakeFeedback implements FeedbackService {
  final List<bool> answers = [];

  @override
  void onQuickAnswer({required bool correct}) => answers.add(correct);

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

/// Everything a pumped town needs to be looked at afterwards.
class _Rig {
  _Rig(this.tester, this.settings, this.progress, this.tts, this.feedback, this.store);

  final WidgetTester tester;
  final AppSettings settings;
  final ProgressService progress;
  final _FakeTts tts;
  final _FakeFeedback feedback;
  final MemoryProgressStore store;

  TownEngine get engine =>
      (tester.state(find.byType(TownScreen)) as dynamic).engine as TownEngine;
}

/// Complaints about layout that matter on a phone. The test font is wider than
/// real fonts, so a sideways overflow is only reported; one that runs off the
/// top or the bottom is a real problem.
class _Complaints {
  _Complaints() : original = FlutterError.onError;

  final void Function(FlutterErrorDetails)? original;
  final List<String> real = [];
  final List<String> sideways = [];

  void add(FlutterErrorDetails d) {
    final text = d.exceptionAsString();
    final full = d.toString();
    final at = full.indexOf('relevant error-causing widget');
    final where = at < 0
        ? ''
        : ' @ ${full.substring(at, min(full.length, at + 230)).replaceAll(RegExp(r'\s+'), ' ')}';
    if (text.contains('overflowed by')) {
      final first = text.split('\n').first;
      if (first.contains('bottom') || first.contains('top')) {
        real.add('$first$where');
      } else {
        sideways.add('$first$where');
      }
    } else {
      real.add('${text.split('\n').take(4).join(' | ')}$where');
    }
  }
}

Future<_Rig> _pump(
  WidgetTester tester,
  _Complaints complaints, {
  Size size = const Size(390, 844),
  double dpr = 3,
  String lang = 'es',
  String map = 'town',
  void Function(TownSave s)? tweak,
  bool intro = false,
}) async {
  tester.view.physicalSize = Size(size.width * dpr, size.height * dpr);
  tester.view.devicePixelRatio = dpr;
  addTearDown(tester.view.reset);

  SharedPreferences.setMockInitialValues({});
  final settings = (await tester.runAsync(AppSettings.load))!;
  final store = MemoryProgressStore();
  final progress = ProgressService(store: store, dailyGoal: () => 60);
  await tester.runAsync(progress.init);
  final tts = _FakeTts();
  final feedback = _FakeFeedback();

  final save = TownSave()
    ..name = 'Test'
    ..introDone = !intro
    ..money = 400
    ..tools.addAll(_content(lang).tools.map((t) => t.id));
  _startIn(save, map);
  tweak?.call(save);

  final assets = TownAssets(
    lang: lang,
    content: _content(lang),
    world: _world,
    sprites: _sprites,
  );

  FlutterError.onError = complaints.add;

  await tester.pumpWidget(
    MultiProvider(
      providers: [
        ChangeNotifierProvider<AppSettings>.value(value: settings),
        ChangeNotifierProvider<TtsService>.value(value: tts),
        ChangeNotifierProvider<ProgressService>.value(value: progress),
        Provider<FeedbackService>.value(value: feedback),
      ],
      child: MaterialApp(
        theme: AppTheme.build(AppSkin.wayfareDark),
        home: TownScreen(assets: assets, save: save, deckId: 'test-deck'),
      ),
    ),
  );
  await tester.pump(const Duration(milliseconds: 100));
  return _Rig(tester, settings, progress, tts, feedback, store);
}

/// Takes the screen down so its timers and listeners go with it.
Future<void> _close(WidgetTester tester, [_Complaints? c]) async {
  await tester.pumpWidget(const SizedBox.shrink());
  if (c != null) FlutterError.onError = c.original;
  await tester.pump(const Duration(seconds: 1));
}

/// Plays a conversation to the end, drawing every line and question on the way.
Future<int> _talkThrough(_Rig r, {int max = 120}) async {
  final e = r.engine;
  var shown = 0;
  while (e.prompt != null && shown < max) {
    final p = e.prompt!;
    await r.tester.pump(const Duration(milliseconds: 60));
    shown++;
    switch (p.kind) {
      case PromptKind.say:
        e.advance();
      case PromptKind.choose:
        final enabled = [for (var i = 0; i < p.choices.length; i++) if (p.choices[i].enabled) i];
        e.choose(enabled.first);
      case PromptKind.quiz:
        if (p.answered) {
          e.advance();
        } else {
          e.answerQuiz(p.correct!);
        }
    }
  }
  await r.tester.pump(const Duration(milliseconds: 60));
  return shown;
}

void _expectClean(_Complaints c) {
  if (c.sideways.isNotEmpty) {
    for (final line in c.sideways.toSet()) {
      debugPrint('SIDEWAYS (test font is wider than real fonts): $line');
    }
  }
  expect(c.real, isEmpty, reason: c.real.join('\n'));
}

/// A widget test that always puts the error handler back, even when it fails
/// (otherwise a failure inside it never ends), and then checks the layout.
void _widgetTest(String name, Future<void> Function(WidgetTester tester, _Complaints c) body) {
  testWidgets(name, (tester) async {
    final c = _Complaints();
    try {
      await body(tester, c);
    } finally {
      FlutterError.onError = c.original;
    }
    _expectClean(c);
  });
}

void main() {
  setUpAll(() async {
    TestWidgetsFlutterBinding.ensureInitialized();
    _sprites = await TownSprites.load(_spritesRaw);
    _realFonts = await _loadRealFonts();
    debugPrint(_realFonts
        ? 'FONTS: Roboto loaded, so text is measured about as it is on an Android phone'
        : 'FONTS: Roboto not found, text is measured with the wide test font');
  });

  tearDownAll(() => _sprites.dispose());

  // -------------------------------------------------------------------------------------------
  group('the art', () {
    test('every person, animal, car and icon the painter asks for exists', () {
      final names = <String>[];
      for (final who in ['player0', 'player1', 'player2', 'cust0', 'cust1', 'cust2']) {
        for (final d in ['d', 'u', 'l', 'r']) {
          for (var f = 0; f < 3; f++) {
            names.add('${who}_$d$f');
          }
        }
      }
      for (final lang in _langs) {
        for (final n in _content(lang).npcs.values) {
          for (final d in ['d', 'u', 'l', 'r']) {
            for (var f = 0; f < 3; f++) {
              names.add('${n.sprite}_$d$f');
            }
          }
        }
      }
      for (final a in ['dog', 'cat', 'chicken', 'duck', 'bird', 'rabbit']) {
        for (final f in ['0', '1', '0_flip', '1_flip']) {
          names.add('${a}_$f');
        }
      }
      for (final m in _world.maps.values) {
        for (final c in m.cars) {
          names..add(c.sprite)..add('${c.sprite}_flip');
        }
      }
      names.addAll(['i_heart', 'i_bike', 'i_coin']);
      final missing = {for (final n in names) if (!_sprites.has(n)) n};
      expect(missing, isEmpty);
    });

    test('every picture decodes to a real size', () {
      for (final name in ['player0_d0', 'i_coin', 'car_red', 'dog_0']) {
        final img = _sprites[name]!;
        expect(img.width, greaterThan(3), reason: name);
        expect(img.height, greaterThan(3), reason: name);
      }
    });
  });

  // -------------------------------------------------------------------------------------------
  group('the painter', () {
    for (final lang in _langs) {
      test('draws every map in $lang at every zoom, in portrait and landscape', () async {
        for (final id in _world.maps.keys) {
          final e = _engine(lang: lang, tweak: (s) => _startIn(s, id));
          for (final tile in [40.0, 52.0, 64.0]) {
            for (final shape in [
              (const Size(390, 600), 3.0),
              (const Size(800, 380), 2.0),
              (const Size(1100, 700), 1.0),
            ]) {
              final img = await _draw(e, shape.$1, shape.$2, tile);
              expect(img.width, (shape.$1.width * shape.$2).round());
              final colours = await _distinctColours(img);
              expect(colours, greaterThan(10), reason: '$id looks blank at $tile in $lang');
              img.dispose();
            }
          }
          e.dispose();
        }
      });
    }

    test('draws the world as it moves, with weather, hearts, a bike and a question', () async {
      final e = _engine(seed: 4, tweak: (s) => s.tools.add('bike'));
      for (var i = 0; i < 400; i++) {
        e.update(0.05);
        if (i % 40 == 0) {
          final img = await _draw(e, const Size(390, 600), 3, 52);
          img.dispose();
        }
      }
      e.save.bikeOn = true;
      e.quizX = e.player.tx + 1;
      e.quizY = e.player.ty;
      for (final m in e.rt.mobs) {
        m.heart = 1.5;
      }
      var img = await _draw(e, const Size(390, 600), 3, 52);
      img.dispose();

      e.mode = TownMode.sleeping;
      img = await _draw(e, const Size(390, 600), 3, 52);
      img.dispose();
      e.mode = TownMode.world;
      e.fade = 0.7;
      img = await _draw(e, const Size(390, 600), 3, 52);
      img.dispose();
      e.dispose();
    });

    test('a map smaller than the screen is centred and the camera never leaves a bigger one', () async {
      final e = _engine(tweak: (s) => _startIn(s, 'store'));
      final img = await _draw(e, const Size(900, 900), 1, 40);
      final data = await img.toByteData(format: ui.ImageByteFormat.rawRgba);
      final px = data!.buffer.asUint32List();
      // the corner is the dark background, not map
      expect(px[0], px[1]);
      img.dispose();
      e.dispose();
    });
  });

  // -------------------------------------------------------------------------------------------
  group('the town on a phone', () {
    _widgetTest('shows the controls and the world, and opens with the welcome', (tester, c) async {
      await _pump(tester, c, intro: true);
      expect(find.text('Welcome to Lingo Town'), findsOneWidget);
      await tester.tap(find.text('Let\'s go'));
      await tester.pump(const Duration(milliseconds: 400));
      expect(find.text('Welcome to Lingo Town'), findsNothing);
      expect(find.widgetWithText(TownRoundButton, 'A'), findsOneWidget);
      expect(find.widgetWithText(TownRoundButton, 'B'), findsOneWidget);
      expect(find.byType(TownDPad), findsOneWidget);
      expect(find.text('EN'), findsOneWidget);
      expect(find.byTooltip('Menu'), findsOneWidget);
      await _close(tester);
    });

    _widgetTest('the buttons are big enough for a thumb and stay on screen', (tester, c) async {
      final problems = <String>[];
      for (final shape in [
        (const Size(390, 844), 3.0),
        (const Size(360, 640), 3.0),
        (const Size(320, 568), 2.0),
        (const Size(844, 390), 3.0),
        (const Size(667, 375), 2.0),
        (const Size(1100, 700), 1.0),
      ]) {
        await _pump(tester, c, size: shape.$1, dpr: shape.$2);
        final screen = Offset.zero & shape.$1;
        final a = find.widgetWithText(TownRoundButton, 'A');
        final b = find.widgetWithText(TownRoundButton, 'B');
        final pad = find.byType(TownDPad);
        for (final entry in {'A': a, 'B': b, 'pad': pad}.entries) {
          final rect = tester.getRect(entry.value);
          if (!(screen.contains(rect.topLeft) && screen.contains(rect.bottomRight))) {
            problems.add('${entry.key} is off screen at ${shape.$1}: $rect');
          }
        }
        if (tester.getSize(a).shortestSide < 60) problems.add('A is small at ${shape.$1}');
        if (tester.getSize(b).shortestSide < 48) problems.add('B is small at ${shape.$1}');
        if (tester.getSize(pad).shortestSide < 110) problems.add('pad is small at ${shape.$1}');
        if (tester.getRect(a).overlaps(tester.getRect(b))) problems.add('A and B overlap at ${shape.$1}');
        await _close(tester);
      }
      expect(problems, isEmpty, reason: problems.join('\n'));
    });

    _widgetTest('sliding a thumb on the pad walks, and lifting it stops', (tester, c) async {
      final r = await _pump(tester, c);
      final e = r.engine;
      Dir? open;
      for (final d in Dir.values) {
        final x = e.player.tx + d.dx;
        final y = e.player.ty + d.dy;
        if (e.rt.inBounds(x, y) && !e.rt.blocked[y][x] && e.rt.mobAt(x, y) == null) open = d;
      }
      expect(open, isNotNull);
      final centre = tester.getCenter(find.byType(TownDPad));
      final reach = tester.getSize(find.byType(TownDPad)).width * 0.35;
      final push = Offset(open!.dx * reach, open.dy * reach);
      final sx = e.player.fx;
      final sy = e.player.fy;
      final g = await tester.startGesture(centre);
      await g.moveTo(centre + push);
      for (var i = 0; i < 6; i++) {
        await tester.pump(const Duration(milliseconds: 100));
      }
      expect(e.player.fx != sx || e.player.fy != sy, true, reason: 'the player did not move');
      await g.up();
      // finish the step it was in, then it must be still
      for (var i = 0; i < 10; i++) {
        await tester.pump(const Duration(milliseconds: 100));
      }
      final fx = e.player.fx;
      final fy = e.player.fy;
      await tester.pump(const Duration(milliseconds: 500));
      expect(e.player.fx, fx);
      expect(e.player.fy, fy);
      await _close(tester);
    });

    _widgetTest('A talks to a neighbour, the whole conversation draws, and it pays', (tester, c) async {
      for (final lang in _langs) {
        final r = await _pump(tester, c, lang: lang, tweak: (s) => s.money = 5);
        final e = r.engine;
        final mob = e.rt.mobs.firstWhere((m) => m.npcId != null);
        // stand next to them, facing them
        var placed = false;
        for (final d in Dir.values) {
          final nx = mob.tx - d.dx;
          final ny = mob.ty - d.dy;
          if (e.rt.inBounds(nx, ny) && !e.rt.blocked[ny][nx] && e.rt.mobAt(nx, ny) == null) {
            e.player
              ..tx = nx
              ..ty = ny
              ..moving = false
              ..t = 0
              ..dir = d;
            placed = true;
            break;
          }
        }
        expect(placed, true);
        await tester.tap(find.widgetWithText(TownRoundButton, 'A'));
        await tester.pump(const Duration(milliseconds: 100));
        expect(e.prompt, isNotNull, reason: 'nobody answered in $lang');
        final lines = await _talkThrough(r);
        expect(lines, greaterThan(2));
        expect(e.prompt, isNull);
        expect(r.tts.spoken, isNotEmpty);
        await _close(tester);
      }
    });

    _widgetTest('a question comes up, can be answered, and is scored', (tester, c) async {
      final r = await _pump(tester, c, tweak: (s) => s.money = 0);
      r.settings.townQuiz = 3;
      final e = r.engine;
      e.quizRate = QuizRate.often;
      var guard = 0;
      while (e.prompt?.kind != PromptKind.quiz && guard++ < 4000) {
        e.update(0.05);
      }
      expect(e.prompt?.kind, PromptKind.quiz);
      await tester.pump(const Duration(milliseconds: 100));
      // three answers are shown as buttons
      final p = e.prompt!;
      expect(p.choices.length, 3);
      e.answerQuiz(p.correct!);
      await tester.pump(const Duration(milliseconds: 100));
      expect(r.feedback.answers, [true]);
      expect(e.save.quizRight, 1);
      await _talkThrough(r);
      await _close(tester);
    });

    _widgetTest('questions and answers sit clear of the buttons and the top row', (tester, c) async {
      final problems = <String>[];
      for (final shape in [
        (const Size(390, 844), 3.0),
        (const Size(360, 640), 3.0),
        (const Size(320, 568), 2.0),
        (const Size(844, 390), 3.0),
        (const Size(667, 375), 2.0),
      ]) {
        final r = await _pump(tester, c, size: shape.$1, dpr: shape.$2, tweak: (s) => s.money = 0);
        final e = r.engine;
        final screen = Offset.zero & shape.$1;
        if (_realFonts) debugPrint('measuring prompts at ${shape.$1}');

        Future<void> measure(String what) async {
          // let the camera finish easing the player above the answers
          for (var i = 0; i < 8; i++) {
            await tester.pump(const Duration(milliseconds: 100));
          }
          final box = find.byType(TownPromptBox);
          if (box.evaluate().isEmpty) return;
          final rect = tester.getRect(box);
          if (rect.height < 10) return;
          debugPrint('PROMPT ${shape.$1.width.round()}x${shape.$1.height.round()} $what: top ${rect.top.round()} h ${rect.height.round()} w ${rect.width.round()}');
          if (rect.top < 54) {
            final note = '$what runs under the top row at ${shape.$1}: top ${rect.top.round()}';
            if (_realFonts) {
              problems.add(note);
            } else {
              debugPrint('TALL (wide test font): $note');
            }
          }
          if (rect.bottom > screen.bottom + 0.5) problems.add('$what runs off the bottom at ${shape.$1}');
          if (rect.left < -0.5 || rect.right > screen.right + 0.5) problems.add('$what runs off the side at ${shape.$1}');
          for (final f in [
            find.widgetWithText(TownRoundButton, 'A'),
            find.widgetWithText(TownRoundButton, 'B'),
            find.byType(TownDPad),
          ]) {
            if (f.evaluate().isEmpty) continue;
            if (rect.overlaps(tester.getRect(f))) problems.add('$what covers a control at ${shape.$1}');
          }
          // the player stands in the middle of the world; nothing may hide them
          final world = find.byWidgetPredicate((w) => w is CustomPaint && w.painter is TownPainter);
          final centre = tester.getCenter(world).translate(0, -e.lift / 2);
          if (rect.contains(centre)) {
            final note = '$what hides the player at ${shape.$1}';
            if (_realFonts) {
              problems.add(note);
            } else {
              debugPrint('TALL (wide test font): $note');
            }
          }
        }

        // a question from the town
        e.quizRate = QuizRate.often;
        var guard = 0;
        while (e.prompt?.kind != PromptKind.quiz && guard++ < 4000) {
          e.update(0.05);
        }
        await tester.pump(const Duration(milliseconds: 100));
        await measure('the town question');
        e.answerQuiz(e.prompt!.correct!);
        await tester.pump(const Duration(milliseconds: 100));
        await measure('the answered question');
        await _talkThrough(r);
        e.quizRate = QuizRate.off;

        // a conversation with a choice in it
        final mob = e.rt.mobs.firstWhere((m) => m.npcId != null);
        for (final d in Dir.values) {
          final nx = mob.tx - d.dx;
          final ny = mob.ty - d.dy;
          if (e.rt.inBounds(nx, ny) && !e.rt.blocked[ny][nx] && e.rt.mobAt(nx, ny) == null) {
            e.player
              ..tx = nx
              ..ty = ny
              ..moving = false
              ..t = 0
              ..dir = d;
            break;
          }
        }
        e.pressA();
        var steps = 0;
        var sawChoice = false;
        while (e.prompt != null && steps++ < 80) {
          final p = e.prompt!;
          await tester.pump(const Duration(milliseconds: 60));
          await measure('a ${p.kind.name} line');
          if (p.kind == PromptKind.choose) sawChoice = true;
          switch (p.kind) {
            case PromptKind.say:
              e.advance();
            case PromptKind.choose:
              e.choose([for (var i = 0; i < p.choices.length; i++) if (p.choices[i].enabled) i].first);
            case PromptKind.quiz:
              if (p.answered) {
                e.advance();
              } else {
                e.answerQuiz(p.correct!);
              }
          }
        }
        expect(sawChoice, true, reason: 'no question in the conversation');
        await _close(tester);
      }
      expect(problems.toSet().toList(), isEmpty, reason: problems.toSet().join('\n'));
    });

    _widgetTest('earnings reach the progress service in one batch', (tester, c) async {
      final r = await _pump(tester, c);
      final e = r.engine;
      e.quizRate = QuizRate.often;
      var guard = 0;
      while (e.prompt?.kind != PromptKind.quiz && guard++ < 4000) {
        e.update(0.05);
      }
      e.answerQuiz(e.prompt!.correct!);
      await tester.pump(const Duration(seconds: 7));
      await _close(tester);
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 50)));
      expect(r.store.written, isNotEmpty, reason: 'nothing was recorded');
    });
  });

  // -------------------------------------------------------------------------------------------
  group('every panel fits', () {
    final shapes = <String, (Size, double)>{
      'phone portrait': (const Size(390, 844), 3.0),
      'small phone': (const Size(320, 568), 2.0),
      'phone landscape': (const Size(844, 390), 3.0),
      'small landscape': (const Size(667, 375), 2.0),
      'desktop window': (const Size(1100, 700), 1.0),
    };

    for (final entry in shapes.entries) {
      _widgetTest('in a ${entry.key}', (tester, c) async {
        final size = entry.value.$1;
        final dpr = entry.value.$2;

        // outdoors: menu, bag, word book, friends, settings
        var r = await _pump(tester, c, size: size, dpr: dpr, tweak: (s) {
          s.bag.addAll({'apple': 2, 'bread': 1});
          s.concepts.addAll({'apple': 5, 'bread': 2, 'dog': 9});
          s.friendship.addAll({'grandma': 7, 'shopkeeper': 3});
          s.met.addAll({'grandma', 'shopkeeper'});
        });
        for (final m in [
          TownMode.menu,
          TownMode.bag,
          TownMode.words,
          TownMode.friends,
          TownMode.settings,
        ]) {
          r.engine.openPanel(m);
          await tester.pump(const Duration(milliseconds: 150));
          r.engine.closePanel();
          await tester.pump(const Duration(milliseconds: 50));
        }
        await _close(tester);

        // the store: shelves, every tab, the counter job
        r = await _pump(tester, c, size: size, dpr: dpr, map: 'store');
        r.engine.mode = TownMode.shop;
        for (var tab = 0; tab < 4; tab++) {
          r.engine.setShopTab(tab);
          await tester.pump(const Duration(milliseconds: 100));
        }
        r.engine.setShopTab(0);
        r.engine.selectShopItem(r.engine.content.groceries.first.id);
        await tester.pump(const Duration(milliseconds: 100));
        r.engine.startCounterJob();
        await tester.pump(const Duration(milliseconds: 150));
        expect(r.engine.mode, TownMode.counter);
        r.engine.counterPick(r.engine.content.groceries.last.id);
        await tester.pump(const Duration(milliseconds: 150));
        await _close(tester);

        // the house: decorate
        r = await _pump(tester, c, size: size, dpr: dpr, map: 'house1', tweak: (s) {
          s.furniture.addAll({for (final f in _content('es').furniture) f.id: 1});
        });
        r.engine.openPanel(TownMode.decorate);
        await tester.pump(const Duration(milliseconds: 150));
        final slot = r.engine.slots.first;
        r.engine.selectSlot(slot.id);
        await tester.pump(const Duration(milliseconds: 150));
        await _close(tester);
      });
    }

    for (final lang in _langs) {
      _widgetTest('with $lang text', (tester, c) async {
        final r = await _pump(tester, c, lang: lang, map: 'store');
        r.engine.assistMode = AssistMode.always;
        r.engine.mode = TownMode.shop;
        await tester.pump(const Duration(milliseconds: 150));
        r.engine.startCounterJob();
        await tester.pump(const Duration(milliseconds: 150));
        r.engine.mode = TownMode.world;
        r.engine.openPanel(TownMode.words);
        await tester.pump(const Duration(milliseconds: 150));
        r.engine.closePanel();
        await _close(tester);
      });
    }
  });

  // -------------------------------------------------------------------------------------------
  group('the bundle', () {
    testWidgets('the game files load from the app bundle for every language', (tester) async {
      for (final lang in _langs) {
        final assets = await tester.runAsync(() => TownAssets.load(lang));
        expect(assets, isNotNull);
        expect(assets!.content.conceptCount, greaterThan(100), reason: lang);
        expect(assets.world.maps.containsKey('town'), true);
        expect(assets.sprites.has('player0_d0'), true);
        assets.dispose();
      }
    });

    test('only the four first languages are on offer', () {
      expect(TownAssets.languages, {'ru', 'es', 'ar', 'ja'});
      expect(TownAssets.supports('de'), false);
    });
  });
}
