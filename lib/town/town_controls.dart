import 'package:flutter/material.dart';

import 'town_world.dart';

/// A directional pad you can slide a thumb around on: it follows the finger,
/// so there is no lifting and re-pressing to turn a corner.
class TownDPad extends StatefulWidget {
  const TownDPad({super.key, required this.onDir, this.size = 156});

  final void Function(Dir? dir) onDir;
  final double size;

  @override
  State<TownDPad> createState() => _TownDPadState();
}

class _TownDPadState extends State<TownDPad> {
  Dir? _cur;

  Dir _pick(Offset v, Dir? cur) {
    final ax = v.dx.abs();
    final ay = v.dy.abs();
    final bool horiz;
    if (cur == null) {
      horiz = ax >= ay;
    } else if (cur == Dir.left || cur == Dir.right) {
      horiz = ax * 1.35 >= ay;
    } else {
      horiz = ax > ay * 1.35;
    }
    return horiz ? (v.dx > 0 ? Dir.right : Dir.left) : (v.dy > 0 ? Dir.down : Dir.up);
  }

  void _touch(Offset local) {
    final s = widget.size;
    final v = local - Offset(s / 2, s / 2);
    final next = v.distance < s * 0.11 ? null : _pick(v, _cur);
    if (next != _cur) {
      setState(() => _cur = next);
      widget.onDir(next);
    }
  }

  void _release() {
    if (_cur != null) {
      setState(() => _cur = null);
      widget.onDir(null);
    }
  }

  @override
  void dispose() {
    if (_cur != null) widget.onDir(null);
    super.dispose();
  }

  Widget _arrow(Dir d, IconData icon, Alignment at) {
    final on = _cur == d;
    return Align(
      alignment: at,
      child: Padding(
        padding: const EdgeInsets.all(8),
        child: Icon(icon, size: 38, color: on ? Colors.white : Colors.white70),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final s = widget.size;
    return Listener(
      behavior: HitTestBehavior.opaque,
      onPointerDown: (e) => _touch(e.localPosition),
      onPointerMove: (e) => _touch(e.localPosition),
      onPointerUp: (_) => _release(),
      onPointerCancel: (_) => _release(),
      child: Container(
        width: s,
        height: s,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          color: const Color(0x66000000),
          border: Border.all(color: const Color(0x55FFFFFF), width: 2),
        ),
        child: Stack(
          children: [
            _arrow(Dir.up, Icons.keyboard_arrow_up_rounded, Alignment.topCenter),
            _arrow(Dir.down, Icons.keyboard_arrow_down_rounded, Alignment.bottomCenter),
            _arrow(Dir.left, Icons.keyboard_arrow_left_rounded, Alignment.centerLeft),
            _arrow(Dir.right, Icons.keyboard_arrow_right_rounded, Alignment.centerRight),
            Center(
              child: AnimatedContainer(
                duration: const Duration(milliseconds: 80),
                width: _cur == null ? 34 : 44,
                height: _cur == null ? 34 : 44,
                transform: Matrix4.translationValues(
                    (_cur?.dx ?? 0) * 12.0, (_cur?.dy ?? 0) * 12.0, 0),
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: _cur == null ? const Color(0x33FFFFFF) : const Color(0x88FFFFFF),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// A round action button that reacts the moment a finger lands.
class TownRoundButton extends StatefulWidget {
  const TownRoundButton({
    super.key,
    required this.label,
    required this.onPress,
    this.size = 76,
    this.color = const Color(0xFFE5534B),
  });

  final String label;
  final VoidCallback onPress;
  final double size;
  final Color color;

  @override
  State<TownRoundButton> createState() => _TownRoundButtonState();
}

class _TownRoundButtonState extends State<TownRoundButton> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    return Listener(
      behavior: HitTestBehavior.opaque,
      onPointerDown: (_) {
        setState(() => _down = true);
        widget.onPress();
      },
      onPointerUp: (_) => setState(() => _down = false),
      onPointerCancel: (_) => setState(() => _down = false),
      child: AnimatedScale(
        duration: const Duration(milliseconds: 60),
        scale: _down ? 0.92 : 1,
        child: Container(
          width: widget.size,
          height: widget.size,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            color: widget.color.withValues(alpha: _down ? 1 : 0.85),
            border: Border.all(color: Colors.white54, width: 2),
          ),
          child: Text(
            widget.label,
            style: TextStyle(
              color: Colors.white,
              fontSize: widget.size * 0.4,
              fontWeight: FontWeight.w900,
            ),
          ),
        ),
      ),
    );
  }
}

/// A small square button for the corner of the screen.
class TownChip extends StatelessWidget {
  const TownChip({
    super.key,
    required this.child,
    required this.onTap,
    this.active = false,
    this.tooltip,
  });

  final Widget child;
  final VoidCallback onTap;
  final bool active;
  final String? tooltip;

  @override
  Widget build(BuildContext context) {
    final w = Material(
      color: active ? const Color(0xCC2F9E64) : const Color(0x99000000),
      borderRadius: BorderRadius.circular(12),
      child: InkWell(
        borderRadius: BorderRadius.circular(12),
        onTap: onTap,
        child: Container(
          width: 46,
          height: 46,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: Colors.white30),
          ),
          child: DefaultTextStyle(
            style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w800, fontSize: 15),
            child: IconTheme(data: const IconThemeData(color: Colors.white, size: 24), child: child),
          ),
        ),
      ),
    );
    return tooltip == null ? w : Tooltip(message: tooltip!, child: w);
  }
}
