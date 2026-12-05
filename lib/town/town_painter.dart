import 'dart:math';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';

import 'town_engine.dart';
import 'town_entities.dart';
import 'town_sprites.dart';
import 'town_world.dart';

/// Draws the town: tiles, things, people, cars and the player, in integer
/// screen pixels so the pixel art stays sharp at any zoom.
class TownPainter extends CustomPainter {
  TownPainter({
    required this.engine,
    required this.sprites,
    required this.tileDp,
    required this.dpr,
  }) : super(repaint: engine.frame);

  final TownEngine engine;
  final TownSprites sprites;

  /// How big a tile should be on screen, roughly, in logical pixels.
  final double tileDp;
  final double dpr;

  static final Paint _px = Paint()
    ..filterQuality = FilterQuality.none
    ..isAntiAlias = false;

  /// Physical pixels per pixel of art.
  int get art => max(1, (tileDp * dpr / 16).round());

  @override
  void paint(Canvas canvas, Size size) {
    final a = art;
    final tile = 16 * a;
    final vw = (size.width * dpr).round();
    final vh = (size.height * dpr).round();
    final rt = engine.rt;
    final def = rt.def;

    canvas.save();
    canvas.clipRect(Rect.fromLTWH(0, 0, size.width, size.height));
    canvas.scale(1 / dpr);
    canvas.drawRect(Rect.fromLTWH(0, 0, vw.toDouble(), vh.toDouble()), Paint()..color = const Color(0xFF14171F));

    // camera, in physical pixels
    int cam(double focus, int view, int mapTiles) {
      final span = mapTiles * tile;
      if (span <= view) return ((view - span) / 2).round();
      final want = view / 2 - (focus + 0.5) * tile;
      return max(view - span, min(0, want.round()));
    }

    final camX = cam(engine.focusX, vw, def.w);
    // lifted: the player is centred in the part of the screen above the answers
    final camY = cam(engine.focusY, max(tile, vh - (engine.lift * dpr).round()), def.h);

    final x0 = max(0, (-camX / tile).floor());
    final y0 = max(0, (-camY / tile).floor());
    final x1 = min(def.w - 1, ((vw - camX) / tile).floor());
    final y1 = min(def.h - 1, ((vh - camY) / tile).floor());

    // ground
    final frameIdx = (engine.time * 2).floor() % 2;
    for (var y = y0; y <= y1; y++) {
      final row = def.rows[y];
      for (var x = x0; x <= x1; x++) {
        final ch = row[x];
        final names = engine.world.ground[ch];
        if (names == null) continue;
        final String name;
        if (names.length == 1) {
          name = names[0];
        } else if (WorldDef.animatedGround.contains(ch)) {
          name = names[frameIdx % names.length];
        } else {
          name = names[WorldDef.variant(x, y, names.length)];
        }
        final img = sprites[name];
        if (img == null) continue;
        _blit(canvas, img, camX + x * tile, camY + y * tile, a);
      }
    }

    // things that stand up, sorted from the back to the front
    final draws = <_Draw>[];

    for (final o in rt.objects) {
      final k = o.kind;
      final left = o.x;
      final top = o.y - (k.h - 1);
      if (left > x1 || left + k.w - 1 < x0 || top > y1 || top + k.h - 1 < y0) continue;
      var flat = true;
      for (final r in k.block) {
        if (r.contains('X')) {
          flat = false;
          break;
        }
      }
      final key = flat ? -1000.0 + o.y : o.y.toDouble();
      draws.add(_Draw(key, (c) {
        final img = sprites[k.sprite];
        if (img == null) return;
        _blit(c, img, camX + left * tile, camY + top * tile, a);
      }));
    }

    for (final m in rt.mobs) {
      final fx = m.fx;
      final fy = m.fy;
      if (fx < x0 - 2 || fx > x1 + 2 || fy < y0 - 2 || fy > y1 + 2) continue;
      draws.add(_Draw(fy + 0.01, (c) => _drawMob(c, m, camX, camY, tile, a)));
    }

    for (final car in rt.cars) {
      if (car.lane < y0 || car.lane > y1) continue;
      draws.add(_Draw(car.lane + 0.5, (c) {
        final name = car.dir < 0 ? '${car.sprite}_flip' : car.sprite;
        final img = sprites[name] ?? sprites[car.sprite];
        if (img == null) return;
        _blit(c, img, camX + (car.x * tile).round(), camY + car.lane * tile, a);
      }));
    }

    draws.add(_Draw(engine.player.fy + 0.02, (c) => _drawPlayer(c, camX, camY, tile, a)));

    draws.sort((p, q) => p.key.compareTo(q.key));
    for (final d in draws) {
      d.paint(canvas);
    }

    _overlays(canvas, camX, camY, tile, a);

    final dim = engine.mode == TownMode.sleeping ? 0.6 : 0.0;
    final fade = engine.fade;
    final shade = max(dim, fade);
    if (shade > 0) {
      canvas.drawRect(
        Rect.fromLTWH(0, 0, vw.toDouble(), vh.toDouble()),
        Paint()..color = Colors.black.withValues(alpha: shade.clamp(0.0, 1.0)),
      );
    }
    canvas.restore();
  }

  void _blit(Canvas c, ui.Image img, int left, int top, int a) {
    c.drawImageRect(
      img,
      Rect.fromLTWH(0, 0, img.width.toDouble(), img.height.toDouble()),
      Rect.fromLTWH(left.toDouble(), top.toDouble(), (img.width * a).toDouble(), (img.height * a).toDouble()),
      _px,
    );
  }

  void _drawMob(Canvas c, Mob m, int camX, int camY, int tile, int a) {
    final String name;
    final px = camX + (m.fx * tile).round();
    final py = camY + (m.fy * tile).round();
    if (m.animal != null) {
      final moving = m.moving;
      final f = moving ? ((engine.time * 5).floor() + m.homeX) % 2 : (((engine.time * 1.2).floor() + m.homeX) % 6 == 0 ? 1 : 0);
      final base = '${m.animal}_$f';
      name = m.flip ? '${base}_flip' : base;
      final img = sprites[name] ?? sprites[base];
      if (img != null) {
        // a little hop while walking
        final hop = moving ? (sin(m.t * pi) * 2 * a).round() : 0;
        _blit(c, img, px, py - hop, a);
      }
    } else {
      final base = m.npcId != null ? (engine.content.npc(m.npcId!)?.sprite ?? 'grandma') : (m.visitor ?? 'cust0');
      final d = m.dir == Dir.up ? 'u' : (m.dir == Dir.left ? 'l' : (m.dir == Dir.right ? 'r' : 'd'));
      final img = sprites['${base}_$d${m.frame}'] ?? sprites['${base}_${d}0'] ?? sprites['${base}_d0'];
      if (img != null) _blit(c, img, px, py + tile - img.height * a, a);
    }
    if (m.heart > 0) {
      final h = sprites['i_heart'];
      if (h != null) {
        final rise = ((1 - min(1.0, m.heart / 2.2)) * 6 * a).round();
        final top = py - (m.animal != null ? 0 : 8 * a) - 12 * a - rise;
        _blit(c, h, px, top, a);
      }
    }
  }

  void _drawPlayer(Canvas c, int camX, int camY, int tile, int a) {
    final p = engine.player;
    final px = camX + (p.fx * tile).round();
    final py = camY + (p.fy * tile).round();
    final d = p.dir == Dir.up ? 'u' : (p.dir == Dir.left ? 'l' : (p.dir == Dir.right ? 'r' : 'd'));
    final base = engine.playerSprite;
    final img = sprites['${base}_$d${p.frame}'] ?? sprites['${base}_d0'];
    if (img == null) return;

    if (engine.save.bikeOn && !engine.sitting) {
      final bike = sprites['i_bike'];
      if (bike != null) _blit(c, bike, px, py + 2 * a, a);
    }

    if (engine.sitting) {
      // seated: lower body hidden, lowered a little
      const keep = 17;
      final dst = Rect.fromLTWH(px.toDouble(), (py + tile - img.height * a + 4 * a).toDouble(),
          (img.width * a).toDouble(), (keep * a).toDouble());
      c.drawImageRect(img, Rect.fromLTWH(0, 0, img.width.toDouble(), keep.toDouble()), dst, _px);
    } else {
      final lift = engine.save.bikeOn ? 2 * a : 0;
      _blit(c, img, px, py + tile - img.height * a - lift, a);
    }
  }

  void _overlays(Canvas c, int camX, int camY, int tile, int a) {
    final p = engine.player;

    // the question points at what it is about
    final qx = engine.quizX;
    final qy = engine.quizY;
    if (qx != null && qy != null) {
      final bob = (sin(engine.time * 6) * 2 * a).round();
      final cx = camX + qx * tile + tile ~/ 2;
      final top = camY + qy * tile - 6 * a + bob;
      final path = Path()
        ..moveTo(cx - 4 * a.toDouble(), top - 5 * a.toDouble())
        ..lineTo(cx + 4 * a.toDouble(), top - 5 * a.toDouble())
        ..lineTo(cx.toDouble(), top.toDouble())
        ..close();
      c.drawPath(path, Paint()..color = const Color(0xFFFFD43B));
      c.drawPath(
          path,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = a.toDouble()
            ..color = const Color(0xFF3B2F00));
    }

    // fishing: a float on the water, and an "!" when something bites
    if (engine.isFishing) {
      final wx = p.tx + p.dir.dx;
      final wy = p.ty + p.dir.dy;
      final cx = camX + wx * tile + tile ~/ 2;
      final cy = camY + wy * tile + tile ~/ 2;
      final bite = engine.fishBiting;
      final dip = bite ? (sin(engine.time * 30) * 2 * a).round() : (sin(engine.time * 2.5) * a).round();
      c.drawCircle(Offset(cx.toDouble(), (cy + dip).toDouble()), 2.5 * a, Paint()..color = const Color(0xFFE5534B));
      c.drawCircle(Offset(cx.toDouble(), (cy + dip - a).toDouble()), 1.2 * a, Paint()..color = Colors.white);
      if (bite) {
        final hx = camX + (p.fx * tile).round() + tile ~/ 2;
        final hy = camY + (p.fy * tile).round() - 14 * a;
        final r = Rect.fromCenter(center: Offset(hx.toDouble(), hy.toDouble()), width: 8.0 * a, height: 12.0 * a);
        c.drawRRect(RRect.fromRectAndRadius(r, Radius.circular(2.0 * a)), Paint()..color = const Color(0xFFE5534B));
        c.drawRect(Rect.fromCenter(center: Offset(hx.toDouble(), hy - 1.5 * a), width: 2.0 * a, height: 5.0 * a), Paint()..color = Colors.white);
        c.drawRect(Rect.fromCenter(center: Offset(hx.toDouble(), hy + 3.5 * a), width: 2.0 * a, height: 2.0 * a), Paint()..color = Colors.white);
      }
    }

    // asleep
    if (engine.mode == TownMode.sleeping) {
      final hx = camX + (p.fx * tile).round() + tile;
      final hy = camY + (p.fy * tile).round() - 4 * a;
      final tp = TextPainter(
        text: TextSpan(
          text: 'Z z z',
          style: TextStyle(
            color: Colors.white,
            fontSize: 7.0 * a,
            fontWeight: FontWeight.w800,
            letterSpacing: a.toDouble(),
          ),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
      tp.paint(c, Offset(hx.toDouble(), hy - (engine.time * 4 % 6) * a));
    }
  }

  @override
  bool shouldRepaint(TownPainter old) =>
      old.engine != engine || old.tileDp != tileDp || old.dpr != dpr || old.sprites != sprites;
}

class _Draw {
  _Draw(this.key, this.paint);

  final double key;
  final void Function(Canvas) paint;
}
