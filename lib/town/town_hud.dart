import 'dart:math';

import 'package:flutter/material.dart';

import 'town_content.dart';
import 'town_engine.dart';
import 'town_entities.dart';
import 'town_sprites.dart';

const Color _boxFill = Color(0xF2141A28);
const Color _boxLine = Color(0xFF3A4660);
const Color _ink = Color(0xFFF4F1E8);
const Color _muted = Color(0xFFA9B3C8);
const Color _good = Color(0xFF3FB67A);
const Color _bad = Color(0xFFE5534B);
const Color _accent = Color(0xFFFFC857);

/// A sprite from the town drawn crisply at a whole-number scale.
class TownImage extends StatelessWidget {
  const TownImage(this.sprites, this.name, {super.key, this.scale = 3});

  final TownSprites sprites;
  final String? name;
  final double scale;

  @override
  Widget build(BuildContext context) {
    final img = name == null ? null : sprites[name!];
    if (img == null) return SizedBox(width: 16 * scale, height: 16 * scale);
    return RawImage(
      image: img,
      width: img.width * scale,
      height: img.height * scale,
      filterQuality: FilterQuality.none,
      fit: BoxFit.fill,
    );
  }
}

/// A word or sentence in the target language, with its reading and the
/// English that the learner's settings allow.
class LineText extends StatelessWidget {
  const LineText(
    this.line, {
    super.key,
    required this.engine,
    this.peeked = false,
    this.size = 20,
    this.color = _ink,
    this.center = false,
    this.weight = FontWeight.w700,
  });

  final Line line;
  final TownEngine engine;
  final bool peeked;
  final double size;
  final Color color;
  final bool center;
  final FontWeight weight;

  @override
  Widget build(BuildContext context) {
    final rtl = engine.lang == 'ar';
    final reading = engine.showReading && line.reading.isNotEmpty && line.reading != line.text;
    final english = engine.showEnglish(line, peeked: peeked);
    final cross = center ? CrossAxisAlignment.center : CrossAxisAlignment.start;
    return Column(
      crossAxisAlignment: cross,
      mainAxisSize: MainAxisSize.min,
      children: [
        if (reading)
          Text(
            line.reading,
            textAlign: center ? TextAlign.center : TextAlign.start,
            style: TextStyle(color: _muted, fontSize: size * 0.62, height: 1.15),
          ),
        Align(
          alignment: center
              ? Alignment.center
              : (rtl ? Alignment.centerRight : Alignment.centerLeft),
          child: Directionality(
            textDirection: rtl ? TextDirection.rtl : TextDirection.ltr,
            child: Text(
              line.text,
              textAlign: center ? TextAlign.center : TextAlign.start,
              style: TextStyle(color: color, fontSize: size, fontWeight: weight, height: 1.25),
            ),
          ),
        ),
        if (english)
          Padding(
            padding: const EdgeInsets.only(top: 2),
            child: Text(
              line.en,
              textAlign: center ? TextAlign.center : TextAlign.start,
              style: TextStyle(
                color: _muted,
                fontSize: size * 0.62,
                fontStyle: FontStyle.italic,
                height: 1.2,
              ),
            ),
          ),
      ],
    );
  }
}

/// A speaker button and, when it would help, a "?" that shows the English.
class _LineTools extends StatelessWidget {
  const _LineTools({required this.engine, required this.line, required this.peeked});

  final TownEngine engine;
  final Line line;
  final bool peeked;

  @override
  Widget build(BuildContext context) {
    final canPeek = engine.assist.hasPeek &&
        line.en.isNotEmpty &&
        !engine.showEnglish(line, peeked: peeked);
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        _MiniButton(icon: Icons.volume_up_rounded, onTap: () => engine.say(line)),
        if (canPeek) ...[
          const SizedBox(height: 6),
          _MiniButton(label: '?', onTap: engine.peek),
        ],
      ],
    );
  }
}

class _MiniButton extends StatelessWidget {
  const _MiniButton({this.icon, this.label, required this.onTap});

  final IconData? icon;
  final String? label;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      borderRadius: BorderRadius.circular(18),
      onTap: onTap,
      child: Container(
        width: 36,
        height: 36,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          color: const Color(0x33FFFFFF),
          border: Border.all(color: Colors.white24),
        ),
        child: icon != null
            ? Icon(icon, color: _ink, size: 20)
            : Text(label!, style: const TextStyle(color: _ink, fontWeight: FontWeight.w900, fontSize: 17)),
      ),
    );
  }
}

/// The box at the bottom of the screen: someone talking, a question with
/// answers, or one of the town's quick quizzes.
class TownPromptBox extends StatelessWidget {
  const TownPromptBox({
    super.key,
    required this.engine,
    required this.sprites,
    this.compact = false,
    this.maxHeight,
  });

  final TownEngine engine;
  final TownSprites sprites;

  /// Short screens (a phone on its side): answers sit side by side and the
  /// type is a little smaller, so the box stays low.
  final bool compact;

  /// The most room the box may take; it scrolls when the words need more.
  final double? maxHeight;

  @override
  Widget build(BuildContext context) {
    final p = engine.prompt;
    if (p == null) return const SizedBox.shrink();
    return switch (p.kind) {
      PromptKind.say => _say(p),
      PromptKind.choose => _choose(p),
      PromptKind.quiz => _quiz(p),
    };
  }

  BoxDecoration _deco({Color line = _boxLine}) => BoxDecoration(
        color: _boxFill,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: line, width: 2),
        boxShadow: const [BoxShadow(color: Color(0x66000000), blurRadius: 12, offset: Offset(0, 4))],
      );

  Widget _face(Prompt p) {
    if (p.sprite == null) return const SizedBox.shrink();
    return Padding(
      padding: const EdgeInsets.only(right: 12),
      child: Container(
        padding: const EdgeInsets.all(4),
        decoration: BoxDecoration(
          color: const Color(0xFF223049),
          borderRadius: BorderRadius.circular(10),
        ),
        child: TownImage(sprites, p.sprite, scale: 2.5),
      ),
    );
  }

  Widget _say(Prompt p) {
    final line = p.line!;
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: engine.advance,
      child: Container(
        padding: const EdgeInsets.fromLTRB(12, 10, 10, 10),
        decoration: _deco(line: p.player ? _accent : _boxLine),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            _face(p),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisSize: MainAxisSize.min,
                children: [
                  if (p.speaker != null)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 3),
                      child: Text(
                        p.speaker!,
                        textDirection: engine.lang == 'ar' ? TextDirection.rtl : TextDirection.ltr,
                        style: TextStyle(
                          color: p.player ? _accent : const Color(0xFF8FD3FF),
                          fontWeight: FontWeight.w800,
                          fontSize: 13,
                        ),
                      ),
                    ),
                  LineText(line, engine: engine, peeked: p.peeked, size: 21),
                ],
              ),
            ),
            const SizedBox(width: 8),
            Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                _LineTools(engine: engine, line: line, peeked: p.peeked),
                if (!p.player) const Padding(
                  padding: EdgeInsets.only(top: 6),
                  child: Icon(Icons.arrow_drop_down_rounded, color: _accent, size: 26),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _choices(Prompt p, {int? picked, int? correct}) {
    if (compact && p.choices.length > 1) {
      // two or three answers in a row, four as two rows of two
      final perRow = p.choices.length <= 3 ? p.choices.length : 2;
      final rows = <Widget>[];
      for (var start = 0; start < p.choices.length; start += perRow) {
        final end = min(start + perRow, p.choices.length);
        rows.add(Padding(
          padding: const EdgeInsets.only(top: 8),
          child: IntrinsicHeight(
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                for (var i = start; i < end; i++) ...[
                  if (i > start) const SizedBox(width: 8),
                  Expanded(child: _choiceButton(p, i, picked: picked, correct: correct)),
                ],
              ],
            ),
          ),
        ));
      }
      return Column(mainAxisSize: MainAxisSize.min, children: rows);
    }
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 0; i < p.choices.length; i++)
          Padding(
            padding: const EdgeInsets.only(top: 8),
            child: _choiceButton(p, i, picked: picked, correct: correct),
          ),
      ],
    );
  }

  Widget _choiceButton(Prompt p, int i, {int? picked, int? correct}) {
    final c = p.choices[i];
    Color fill = const Color(0xFF223049);
    Color edge = _boxLine;
    if (picked != null) {
      if (i == correct) {
        fill = const Color(0xFF1D5A3E);
        edge = _good;
      } else if (i == picked) {
        fill = const Color(0xFF5E2425);
        edge = _bad;
      }
    }
    return Opacity(
      opacity: c.enabled ? 1 : 0.38,
      child: Material(
        color: fill,
        borderRadius: BorderRadius.circular(12),
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: !c.enabled || picked != null
              ? null
              : () => p.kind == PromptKind.quiz ? engine.answerQuiz(i) : engine.choose(i),
          child: Container(
            width: double.infinity,
            padding: EdgeInsets.symmetric(horizontal: compact ? 10 : 14, vertical: compact ? 8 : 11),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: edge, width: 2),
            ),
            child: Row(
              children: [
                if (c.icon != null) ...[
                  TownImage(sprites, c.icon, scale: 2),
                  const SizedBox(width: 10),
                ],
                Expanded(
                  child: LineText(c.line, engine: engine, peeked: p.peeked, size: 18, center: true),
                ),
                if (p.kind == PromptKind.quiz || p.kind == PromptKind.choose)
                  Text('${i + 1}',
                      style: const TextStyle(color: Color(0x55FFFFFF), fontWeight: FontWeight.w800)),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _choose(Prompt p) {
    final ask = p.line;
    return Container(
      padding: const EdgeInsets.fromLTRB(12, 10, 12, 12),
      decoration: _deco(),
      child: ConstrainedBox(
        constraints: BoxConstraints(maxHeight: maxHeight ?? 360),
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (ask != null)
                Row(
                  children: [
                    _face(p),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          if (p.speaker != null)
                            Padding(
                              padding: const EdgeInsets.only(bottom: 3),
                              child: Text(p.speaker!,
                                  textDirection:
                                      engine.lang == 'ar' ? TextDirection.rtl : TextDirection.ltr,
                                  style: const TextStyle(
                                      color: Color(0xFF8FD3FF),
                                      fontWeight: FontWeight.w800,
                                      fontSize: 13)),
                            ),
                          LineText(ask, engine: engine, peeked: p.peeked, size: compact ? 18 : 21),
                        ],
                      ),
                    ),
                    const SizedBox(width: 8),
                    _LineTools(engine: engine, line: ask, peeked: p.peeked),
                  ],
                ),
              _choices(p),
            ],
          ),
        ),
      ),
    );
  }

  Widget _quiz(Prompt p) {
    final q = p.line!;
    final done = p.answered;
    final good = done && p.picked == p.correct;
    return Container(
      padding: const EdgeInsets.fromLTRB(12, 10, 12, 12),
      decoration: _deco(line: done ? (good ? _good : _bad) : _accent),
      child: ConstrainedBox(
        constraints: BoxConstraints(maxHeight: maxHeight ?? 380),
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  if (p.icon != null) ...[
                    TownImage(sprites, p.icon, scale: 3),
                    const SizedBox(width: 10),
                  ],
                  Expanded(
                    child: LineText(q, engine: engine, peeked: p.peeked, size: compact ? 18 : 21),
                  ),
                  const SizedBox(width: 8),
                  Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      _MiniButton(icon: Icons.volume_up_rounded, onTap: engine.replayQuiz),
                      if (!done && engine.assist.hasPeek && q.en.isNotEmpty &&
                          !engine.showEnglish(q, peeked: p.peeked)) ...[
                        const SizedBox(height: 6),
                        _MiniButton(label: '?', onTap: engine.peek),
                      ],
                    ],
                  ),
                ],
              ),
              _choices(p, picked: p.picked, correct: p.correct),
              if (done && engine.quizFeedback != null)
                GestureDetector(
                  behavior: HitTestBehavior.opaque,
                  onTap: engine.advance,
                  child: Padding(
                    padding: const EdgeInsets.only(top: 10),
                    child: Row(
                      children: [
                        Icon(good ? Icons.check_circle_rounded : Icons.info_rounded,
                            color: good ? _good : _bad),
                        const SizedBox(width: 8),
                        Expanded(
                          child: LineText(engine.quizFeedback!,
                              engine: engine,
                              peeked: true,
                              size: 17,
                              color: good ? _good : const Color(0xFFFFB4AE)),
                        ),
                        if (good)
                          const Row(children: [
                            Icon(Icons.monetization_on_rounded, color: _accent, size: 18),
                            Text(' +2',
                                style: TextStyle(color: _accent, fontWeight: FontWeight.w800)),
                          ]),
                        const Icon(Icons.arrow_drop_down_rounded, color: _accent, size: 26),
                      ],
                    ),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}

/// A word or phrase that appears over the world for a few seconds.
class TownToastView extends StatelessWidget {
  const TownToastView({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final t = engine.toast;
    if (t == null) return const SizedBox.shrink();
    final reward = t.kind == ToastKind.reward;
    return GestureDetector(
      onTap: () {
        engine.say(t.line);
        engine.peek();
      },
      child: Container(
        constraints: const BoxConstraints(maxWidth: 440),
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
        decoration: BoxDecoration(
          color: const Color(0xEE141A28),
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: reward ? _accent : _boxLine, width: 2),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            if (t.icon != null) ...[
              TownImage(sprites, t.icon, scale: 2),
              const SizedBox(width: 10),
            ],
            Flexible(child: LineText(t.line, engine: engine, peeked: t.peeked, size: 19)),
          ],
        ),
      ),
    );
  }
}

/// The name of the place just entered.
class TownBannerView extends StatelessWidget {
  const TownBannerView({super.key, required this.engine});

  final TownEngine engine;

  @override
  Widget build(BuildContext context) {
    final b = engine.banner;
    if (b == null) return const SizedBox.shrink();
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 8),
      decoration: BoxDecoration(
        color: const Color(0xDD141A28),
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: _accent, width: 2),
      ),
      child: LineText(b.line, engine: engine, peeked: b.peeked, size: 20, center: true),
    );
  }
}

/// The coin counter, with a "+6" that floats beside it when money comes in.
class TownCoins extends StatelessWidget {
  const TownCoins({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 46,
      padding: const EdgeInsets.symmetric(horizontal: 10),
      decoration: BoxDecoration(
        color: const Color(0x99000000),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: Colors.white30),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          TownImage(sprites, 'i_coin', scale: 2),
          const SizedBox(width: 6),
          Text('${engine.save.money}',
              style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 18)),
          if (engine.coinPop > 0)
            Padding(
              padding: const EdgeInsets.only(left: 6),
              child: Text('+${engine.coinPop}',
                  style: const TextStyle(color: _accent, fontWeight: FontWeight.w900, fontSize: 16)),
            ),
        ],
      ),
    );
  }
}
