import 'dart:async';
import 'dart:convert';
import 'dart:typed_data';
import 'dart:ui' as ui;


/// The town's pixel art, decoded once into GPU images.
///
/// The art is stored as small palette strings (see tools/town/pix.py), not as
/// image files, which keeps the whole game's art near 150 KB. Right-facing
/// people, left-facing animals and cars driving the other way are not stored;
/// the mirrored copies are made here.
class TownSprites {
  TownSprites._(this._images);

  final Map<String, ui.Image> _images;

  static const String _chars =
      '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';

  /// The animals whose `<name>_0` / `<name>_1` frames get a mirrored copy; sprites.json lists them under
  /// "animals" (this fallback is the original eight).
  static Set<String> _animals = {'dog', 'cat', 'chicken', 'duck', 'bird', 'rabbit', 'deer', 'squirrel'};

  ui.Image? operator [](String name) => _images[name];

  bool has(String name) => _images.containsKey(name);

  /// The name of the mirror image of [name], or null when it has none.
  static String? mirrorName(String name) {
    final person = RegExp(r'^(.+)_l([0-2])$').firstMatch(name);
    if (person != null) return '${person.group(1)}_r${person.group(2)}';
    if (name.startsWith('car_')) return '${name}_flip';
    final animal = RegExp(r'^([a-z_]+)_([01])$').firstMatch(name);
    if (animal != null && _animals.contains(animal.group(1))) return '${name}_flip';
    return null;
  }

  static Future<TownSprites> load(String raw) async {
    final root = json.decode(raw) as Map<String, dynamic>;
    final listed = root['animals'];
    if (listed is List && listed.isNotEmpty) _animals = listed.cast<String>().toSet();
    final sprites = root['s'] as Map<String, dynamic>;
    final images = <String, ui.Image>{};
    final pending = <Future<void>>[];

    sprites.forEach((name, v) {
      final spec = v as Map<String, dynamic>;
      final w = spec['w'] as int;
      final h = spec['h'] as int;
      final palette = (spec['p'] as List).cast<String>();
      final rows = (spec['r'] as List).cast<String>();

      pending.add(_decode(_pixels(w, h, palette, rows, false), w, h)
          .then((img) => images[name] = img));

      final mirror = mirrorName(name);
      if (mirror != null) {
        pending.add(_decode(_pixels(w, h, palette, rows, true), w, h)
            .then((img) => images[mirror] = img));
      }
    });

    await Future.wait(pending);
    return TownSprites._(images);
  }

  static Uint8List _pixels(
      int w, int h, List<String> palette, List<String> rows, bool flip) {
    final colors = <List<int>>[];
    for (final hex in palette) {
      final r = int.parse(hex.substring(0, 2), radix: 16);
      final g = int.parse(hex.substring(2, 4), radix: 16);
      final b = int.parse(hex.substring(4, 6), radix: 16);
      final a = hex.length >= 8 ? int.parse(hex.substring(6, 8), radix: 16) : 255;
      // The engine takes premultiplied pixels.
      colors.add([(r * a / 255).round(), (g * a / 255).round(), (b * a / 255).round(), a]);
    }
    final out = Uint8List(w * h * 4);
    for (var y = 0; y < h; y++) {
      final row = rows[y];
      for (var x = 0; x < w; x++) {
        final ch = row[x];
        if (ch == '.') continue;
        final idx = _chars.indexOf(ch);
        if (idx < 0 || idx >= colors.length) continue;
        final c = colors[idx];
        final ox = flip ? w - 1 - x : x;
        final o = (y * w + ox) * 4;
        out[o] = c[0];
        out[o + 1] = c[1];
        out[o + 2] = c[2];
        out[o + 3] = c[3];
      }
    }
    return out;
  }

  static Future<ui.Image> _decode(Uint8List pixels, int w, int h) {
    final done = Completer<ui.Image>();
    ui.decodeImageFromPixels(pixels, w, h, ui.PixelFormat.rgba8888, done.complete);
    return done.future;
  }

  void dispose() {
    for (final i in _images.values) {
      i.dispose();
    }
    _images.clear();
  }
}
