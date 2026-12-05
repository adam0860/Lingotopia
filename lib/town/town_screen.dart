import 'dart:async';
import 'dart:math';

import 'package:flutter/material.dart';
import 'package:flutter/scheduler.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';

import '../audio/tts_service.dart';
import '../data/app_settings.dart';
import '../feedback/feedback_service.dart';
import '../progress/progress_models.dart';
import '../progress/progress_service.dart';
import 'town_assets.dart';
import 'town_assist.dart';
import 'town_controls.dart';
import 'town_engine.dart';
import 'town_entities.dart';
import 'town_hud.dart';
import 'town_painter.dart';
import 'town_panels.dart';
import 'town_save.dart';
import 'town_sprites.dart';
import 'town_world.dart';

/// The town itself: the world, the controls and everything laid over them.
class TownScreen extends StatefulWidget {
  const TownScreen({super.key, required this.assets, required this.save, required this.deckId});

  final TownAssets assets;
  final TownSave save;
  final String deckId;

  @override
  State<TownScreen> createState() => _TownScreenState();
}

class _TownScreenState extends State<TownScreen> with SingleTickerProviderStateMixin, WidgetsBindingObserver {
  late final TownEngine engine;
  late final Ticker _ticker;
  late final AppSettings _settings;
  late final TtsService _tts;
  late final ProgressService _progress;
  late final FeedbackService _feedback;
  final FocusNode _focus = FocusNode();

  Duration _last = Duration.zero;
  int _zoom = 1;
  bool _erased = false;

  Timer? _rewardTimer;
  int _xp = 0;
  final Map<String, int> _counters = {};

  final List<Dir> _keysDown = [];

  static const List<double> _tileDp = [40, 52, 64];

  @override
  void initState() {
    super.initState();
    final a = widget.assets;
    _settings = context.read<AppSettings>();
    _tts = context.read<TtsService>();
    _progress = context.read<ProgressService>();
    _feedback = context.read<FeedbackService>();

    engine = TownEngine(world: a.world, content: a.content, save: widget.save, lang: a.lang);
    engine.assistMode = AssistMode.values[min(3, max(0, _settings.townAssist))];
    engine.quizRate = QuizRate.values[min(3, max(0, _settings.townQuiz))];
    engine.showReading = _settings.townReading;
    _zoom = min(2, max(0, _settings.townZoom));

    engine.onSpeak = (text, id) => unawaited(_tts.speak(text, id: id));
    engine.onReward = _onReward;
    engine.onSave = () => unawaited(TownStore.save(a.lang, widget.save));
    engine.onAnswerSound = (ok) => _feedback.onQuickAnswer(correct: ok);

    _ticker = createTicker(_tick)..start();
    WidgetsBinding.instance.addObserver(this);

    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted && !widget.save.introDone) {
        widget.save.introDone = true;
        engine.flush();
        _showHelp();
      }
    });
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    _ticker.dispose();
    _persistSettings();
    if (!_erased) {
      engine.onSave = null;
      unawaited(TownStore.save(widget.assets.lang, widget.save));
    }
    _flushRewards();
    _rewardTimer?.cancel();
    engine.dispose();
    _focus.dispose();
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed) {
      _ticker.muted = false;
      engine.setHeld(null);
    } else {
      engine.setHeld(null);
      if (!_erased) engine.flush();
      _flushRewards();
      _persistSettings();
      _ticker.muted = true;
    }
  }

  void _tick(Duration t) {
    final dt = (t - _last).inMicroseconds / 1e6;
    _last = t;
    engine.update(dt);
  }

  // ------------------------------------------------------------------ settings and progress

  void _persistSettings() {
    _settings.townAssist = engine.assistMode.index;
    _settings.townQuiz = engine.quizRate.index;
    _settings.townReading = engine.showReading;
    _settings.townZoom = _zoom;
  }

  void _onReward(TownReward r) {
    _xp += r.xp;
    r.counters.forEach((k, v) => _counters[k] = (_counters[k] ?? 0) + v);
    _rewardTimer ??= Timer(const Duration(seconds: 6), _flushRewards);
  }

  void _flushRewards() {
    _rewardTimer?.cancel();
    _rewardTimer = null;
    if (_xp == 0 && _counters.isEmpty) return;
    final xp = _xp;
    final counters = Map<String, int>.of(_counters);
    _xp = 0;
    _counters.clear();
    _progress.record(ProgressEvent.town(xp: xp, counters: counters, deckId: widget.deckId));
  }

  // ------------------------------------------------------------------ input

  Dir? _dirOf(LogicalKeyboardKey k) {
    if (k == LogicalKeyboardKey.arrowUp || k == LogicalKeyboardKey.keyW) return Dir.up;
    if (k == LogicalKeyboardKey.arrowDown || k == LogicalKeyboardKey.keyS) return Dir.down;
    if (k == LogicalKeyboardKey.arrowLeft || k == LogicalKeyboardKey.keyA) return Dir.left;
    if (k == LogicalKeyboardKey.arrowRight || k == LogicalKeyboardKey.keyD) return Dir.right;
    return null;
  }

  KeyEventResult _onKey(FocusNode node, KeyEvent e) {
    final d = _dirOf(e.logicalKey);
    if (d != null) {
      if (e is KeyUpEvent) {
        _keysDown.remove(d);
      } else if (e is KeyDownEvent) {
        _keysDown
          ..remove(d)
          ..add(d);
      }
      engine.setHeld(_keysDown.isEmpty ? null : _keysDown.last);
      return KeyEventResult.handled;
    }
    if (e is! KeyDownEvent) return KeyEventResult.ignored;
    final k = e.logicalKey;
    if (k == LogicalKeyboardKey.keyE || k == LogicalKeyboardKey.space || k == LogicalKeyboardKey.enter) {
      engine.pressA();
      return KeyEventResult.handled;
    }
    if (k == LogicalKeyboardKey.escape || k == LogicalKeyboardKey.keyQ || k == LogicalKeyboardKey.backspace) {
      engine.pressB();
      return KeyEventResult.handled;
    }
    final digits = [
      LogicalKeyboardKey.digit1,
      LogicalKeyboardKey.digit2,
      LogicalKeyboardKey.digit3,
      LogicalKeyboardKey.digit4,
    ];
    final n = digits.indexOf(k);
    if (n >= 0 && engine.prompt != null) {
      if (engine.prompt!.kind == PromptKind.quiz) {
        engine.answerQuiz(n);
      } else {
        engine.choose(n);
      }
      return KeyEventResult.handled;
    }
    return KeyEventResult.ignored;
  }

  // ------------------------------------------------------------------ dialogs

  void _showHelp() {
    showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Welcome to Lingo Town'),
        content: const SingleChildScrollView(
          child: Text(
            'Walk around, look at things and talk to people. Everything is in the language you are learning.\n\n'
            '• Slide your thumb on the pad to walk (arrow keys or WASD on a keyboard).\n'
            '• A talks to people and uses what is in front of you: a chair, a bed, a pond, the leaves, the flowers.\n'
            '• B opens the menu, or goes back.\n'
            '• EN turns English help on and off. In Settings you can choose to see English only for words you do not know yet.\n'
            '• Now and then the town asks a question, like "What are we doing?". Tap the right answer. You earn coins and learn faster.\n'
            '• Earn coins by sweeping leaves, watering flowers, working the store counter and selling fish. Spend them on tools, furniture, food, a bike and a bigger house.\n\n'
            'Tip: tap the speaker button to hear a line again.',
          ),
        ),
        actions: [
          FilledButton(onPressed: () => Navigator.of(ctx).pop(), child: const Text('Let\'s go')),
        ],
      ),
    );
  }

  Future<void> _confirmLeave() async {
    engine.closePanel();
    if (!mounted) return;
    engine.flush();
    _flushRewards();
    Navigator.of(context).pop();
  }

  Future<void> _confirmReset() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Start this town over?'),
        content: const Text('Your house, money, friends and word progress in this language will be erased.'),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(false), child: const Text('Cancel')),
          FilledButton(onPressed: () => Navigator.of(ctx).pop(true), child: const Text('Erase')),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    _erased = true;
    engine.onSave = null;
    await TownStore.erase(widget.assets.lang);
    if (!mounted) return;
    Navigator.of(context).pop();
  }

  // ------------------------------------------------------------------ layout

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) engine.pressB();
      },
      child: Focus(
        autofocus: true,
        focusNode: _focus,
        onKeyEvent: _onKey,
        child: Scaffold(
          backgroundColor: const Color(0xFF0B0E16),
          body: ListenableBuilder(
            listenable: engine,
            builder: (context, _) => _body(context),
          ),
        ),
      ),
    );
  }

  Widget _body(BuildContext context) {
    final sprites = widget.assets.sprites;
    return Stack(
      children: [
        SafeArea(
          child: LayoutBuilder(builder: (context, box) {
            final portrait = box.maxHeight > box.maxWidth * 1.05;
            final world = _viewport(context, box, portrait);
            if (portrait) {
              final controlsH = min(230.0, box.maxHeight * 0.32);
              final inner = controlsH - 16;
              final padSize = min(168.0, min(inner, (box.maxWidth - 36) * 0.5));
              // narrow phones: shrink the buttons rather than push them off the edge
              final spare = box.maxWidth - 36 - padSize;
              final scale = max(0.6, min(1.0, min(spare / 168, inner / 130)));
              final asking = engine.prompt != null && engine.prompt!.kind != PromptKind.say;
              return Column(
                children: [
                  Expanded(child: world),
                  if (asking)
                    // a question with answers is tapped, not walked: it takes the pad's room
                    // and the world stays in view above it
                    Container(
                      color: const Color(0xFF0B0E16),
                      padding: const EdgeInsets.fromLTRB(10, 4, 10, 10),
                      constraints: BoxConstraints(maxHeight: box.maxHeight * 0.62),
                      child: Center(
                        child: ConstrainedBox(
                          constraints: const BoxConstraints(maxWidth: 640),
                          child: TownPromptBox(
                            engine: engine,
                            sprites: sprites,
                            maxHeight: box.maxHeight * 0.6,
                          ),
                        ),
                      ),
                    )
                  else
                  Container(
                    height: controlsH,
                    color: const Color(0xFF0B0E16),
                    padding: const EdgeInsets.fromLTRB(18, 6, 18, 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      crossAxisAlignment: CrossAxisAlignment.center,
                      children: [
                        TownDPad(onDir: engine.setHeld, size: padSize),
                        _buttons(scale),
                      ],
                    ),
                  ),
                ],
              );
            }
            return Stack(
              children: [
                Positioned.fill(child: world),
                // while something is being said or asked the pad is not needed, and the
                // words get its room
                if (engine.prompt == null)
                  Positioned(
                    left: 22,
                    bottom: 18,
                    child: TownDPad(onDir: engine.setHeld, size: min(150.0, box.maxHeight * 0.42)),
                  ),
                Positioned(right: 22, bottom: 18, child: _buttons(1)),
              ],
            );
          }),
        ),
        _panel(sprites),
        if (engine.toast != null && engine.mode != TownMode.world && engine.mode != TownMode.sleeping)
          SafeArea(
            child: Align(
              alignment: Alignment.topCenter,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(12, 8, 12, 0),
                child: TownToastView(engine: engine, sprites: sprites),
              ),
            ),
          ),
      ],
    );
  }

  Widget _buttons(double scale) {
    return SizedBox(
      width: 168 * scale,
      height: 130 * scale,
      child: Stack(
        children: [
          Positioned(
            left: 0,
            bottom: 0,
            child: TownRoundButton(
              label: 'B',
              size: 62 * scale,
              color: const Color(0xFF3C6FD1),
              onPress: engine.pressB,
            ),
          ),
          Positioned(
            right: 0,
            top: 6 * scale,
            child: TownRoundButton(
              label: 'A',
              size: 84 * scale,
              onPress: engine.pressA,
            ),
          ),
        ],
      ),
    );
  }

  Widget _viewport(BuildContext context, BoxConstraints box, bool portrait) {
    final sprites = widget.assets.sprites;
    final dpr = MediaQuery.devicePixelRatioOf(context);
    final width = box.maxWidth;
    final promptMax = portrait ? 640.0 : min(640.0, width - 210);
    // on its side, a box of answers covers the lower half: lift the player above it
    final asking = engine.prompt != null && engine.prompt!.kind != PromptKind.say;
    engine.liftTarget = (!portrait && asking) ? min(box.maxHeight * 0.4, 170.0) : 0;
    return Stack(
      children: [
        Positioned.fill(
          child: RepaintBoundary(
            child: CustomPaint(
              painter: TownPainter(
                engine: engine,
                sprites: sprites,
                tileDp: _tileDp[_zoom],
                dpr: dpr,
              ),
            ),
          ),
        ),
        if (engine.mode == TownMode.sleeping)
          Positioned.fill(
            child: GestureDetector(
              behavior: HitTestBehavior.opaque,
              onTap: engine.pressA,
              child: const Align(
                alignment: Alignment(0, -0.5),
                child: Text(
                  'Tap to wake up',
                  style: TextStyle(color: Colors.white70, fontSize: 18, fontWeight: FontWeight.w700),
                ),
              ),
            ),
          ),
        Positioned(
          top: 8,
          left: 8,
          right: 8,
          child: Row(
            children: [
              TownCoins(engine: engine, sprites: sprites),
              const Spacer(),
              if (engine.save.tools.contains('bike') && engine.mode == TownMode.world) ...[
                TownChip(
                  active: engine.save.bikeOn,
                  tooltip: 'Bike',
                  onTap: engine.toggleBike,
                  child: const Icon(Icons.pedal_bike_rounded),
                ),
                const SizedBox(width: 8),
              ],
              TownChip(
                active: engine.assistMode != AssistMode.never,
                tooltip: 'English help on or off',
                onTap: engine.toggleEnglish,
                child: const Text('EN'),
              ),
              const SizedBox(width: 8),
              TownChip(
                tooltip: 'Menu',
                onTap: engine.pressB,
                child: const Icon(Icons.menu_rounded),
              ),
            ],
          ),
        ),
        Positioned(
          top: 62,
          left: 0,
          right: 0,
          child: Center(child: TownBannerView(engine: engine)),
        ),
        Positioned(
          left: 10,
          right: portrait ? 10 : 200,
          bottom: 10,
          child: Center(
            child: ConstrainedBox(
              constraints: BoxConstraints(maxWidth: promptMax),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  if (engine.toast != null && engine.mode == TownMode.world)
                    Padding(
                      padding: EdgeInsets.only(bottom: engine.prompt != null ? 8 : 0),
                      child: Center(child: TownToastView(engine: engine, sprites: sprites)),
                    ),
                  if (!(portrait && engine.prompt != null && engine.prompt!.kind != PromptKind.say))
                    TownPromptBox(
                      engine: engine,
                      sprites: sprites,
                      compact: !portrait,
                      maxHeight: portrait ? null : max(120.0, box.maxHeight - 70),
                    ),
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }

  Widget _panel(TownSprites sprites) {
    return switch (engine.mode) {
      TownMode.menu => TownMenuPanel(engine: engine, onHelp: _showHelp, onLeave: _confirmLeave),
      TownMode.shop => TownShopPanel(engine: engine, sprites: sprites),
      TownMode.catalog => TownCatalogPanel(engine: engine, sprites: sprites),
      TownMode.counter => TownCounterPanel(engine: engine, sprites: sprites),
      TownMode.bag => TownBagPanel(engine: engine, sprites: sprites),
      TownMode.words => TownWordsPanel(engine: engine, sprites: sprites),
      TownMode.friends => TownFriendsPanel(engine: engine, sprites: sprites),
      TownMode.settings => TownSettingsPanel(
          engine: engine,
          zoom: _zoom,
          onChanged: _persistSettings,
          onZoom: (z) {
            setState(() => _zoom = z);
            _persistSettings();
          },
          onReset: _confirmReset,
        ),
      TownMode.plan => TownPlanPanel(engine: engine, sprites: sprites),
      TownMode.decorate => TownDecoratePanel(engine: engine, sprites: sprites),
      _ => const SizedBox.shrink(),
    };
  }
}
