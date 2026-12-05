import 'dart:convert';

/// Facing and movement directions.
enum Dir {
  up(0, -1, 'u'),
  down(0, 1, 'd'),
  left(-1, 0, 'l'),
  right(1, 0, 'r');

  const Dir(this.dx, this.dy, this.letter);

  final int dx;
  final int dy;
  final String letter;

  Dir get opposite => switch (this) {
        Dir.up => Dir.down,
        Dir.down => Dir.up,
        Dir.left => Dir.right,
        Dir.right => Dir.left,
      };

  static Dir fromLetter(String s) {
    for (final d in Dir.values) {
      if (d.letter == s) return d;
    }
    return Dir.down;
  }
}

/// A kind of thing that stands on the map.
class KindDef {
  const KindDef({
    required this.id,
    required this.sprite,
    required this.w,
    required this.h,
    required this.block,
    this.concept,
    this.act,
  });

  final String id;
  final String sprite;

  /// Size in tiles.
  final int w;
  final int h;

  /// Rows from the top; 'X' is solid.
  final List<String> block;
  final String? concept;

  /// sit, sleep, leaf, bed:<colour>, npc:<id>
  final String? act;

  bool solidAt(int col, int row) => block[row].codeUnitAt(col) == 0x58;
}

class ObjDef {
  const ObjDef(this.kind, this.x, this.y);

  final String kind;
  final int x;
  final int y;
}

class NpcDef {
  const NpcDef({
    this.id,
    this.visitor,
    required this.x,
    required this.y,
    required this.dir,
    required this.wander,
  });

  final String? id;
  final String? visitor;
  final int x;
  final int y;
  final Dir dir;
  final int wander;
}

class AnimalDef {
  const AnimalDef({
    required this.kind,
    required this.x,
    required this.y,
    required this.wander,
    required this.water,
  });

  final String kind;
  final int x;
  final int y;
  final int wander;
  final bool water;
}

class PortalDef {
  const PortalDef({
    required this.x,
    required this.y,
    required this.to,
    required this.tx,
    required this.ty,
    required this.dir,
    this.via,
  });

  final int x;
  final int y;
  final String to;
  final int tx;
  final int ty;
  final Dir dir;

  /// "escalator" or "elevator": how you travel through it, when it is not a plain door.
  final String? via;
}

class ZoneDef {
  const ZoneDef(this.id, this.x, this.y, this.w, this.h);

  final String id;
  final int x;
  final int y;
  final int w;
  final int h;

  bool contains(int px, int py) => px >= x && px < x + w && py >= y && py < y + h;
}

class SlotDef {
  const SlotDef(this.id, this.cat, this.x, this.y);

  final String id;

  /// floor, wide or wall
  final String cat;
  final int x;
  final int y;

  int get width => cat == 'wide' ? 2 : 1;
}

class CarDef {
  const CarDef(this.lane, this.dir, this.x, this.sprite, this.speed);

  final int lane;
  final int dir;
  final double x;
  final String sprite;
  final double speed;
}

class MapDef {
  const MapDef({
    required this.id,
    required this.w,
    required this.h,
    required this.rows,
    required this.objects,
    required this.npcs,
    required this.animals,
    required this.portals,
    required this.zones,
    required this.slots,
    required this.cars,
    required this.leaf,
    required this.spawnX,
    required this.spawnY,
    required this.spawnDir,
    required this.defaultZone,
  });

  final String id;
  final int w;
  final int h;
  final List<String> rows;
  final List<ObjDef> objects;
  final List<NpcDef> npcs;
  final List<AnimalDef> animals;
  final List<PortalDef> portals;
  final List<ZoneDef> zones;
  final List<SlotDef> slots;
  final List<CarDef> cars;
  final List<List<int>> leaf;
  final int spawnX;
  final int spawnY;
  final Dir spawnDir;
  final String defaultZone;

  String groundAt(int x, int y) => rows[y][x];

  /// The zone a tile belongs to: the last rectangle that holds it.
  String zoneAt(int x, int y) {
    var z = defaultZone;
    for (final r in zones) {
      if (r.contains(x, y)) z = r.id;
    }
    return z;
  }
}

/// All maps, the kinds of object, and the ground legend.
class WorldDef {
  const WorldDef({
    required this.ground,
    required this.solidGround,
    required this.kinds,
    required this.maps,
  });

  /// ground character -> sprite names (several: a variation, or animation frames)
  final Map<String, List<String>> ground;
  final Set<String> solidGround;
  final Map<String, KindDef> kinds;
  final Map<String, MapDef> maps;

  /// Ground characters whose sprites are animation frames, not variations.
  static const Set<String> animatedGround = {'W'};

  static WorldDef parse(String raw) {
    final j = json.decode(raw) as Map<String, dynamic>;

    final ground = <String, List<String>>{};
    (j['ground'] as Map<String, dynamic>).forEach((ch, v) {
      ground[ch] = v is List ? v.cast<String>() : <String>[v as String];
    });

    final kinds = <String, KindDef>{};
    (j['kinds'] as Map<String, dynamic>).forEach((id, v) {
      final m = v as Map<String, dynamic>;
      kinds[id] = KindDef(
        id: id,
        sprite: m['sprite'] as String,
        w: m['w'] as int,
        h: m['h'] as int,
        block: (m['block'] as List).cast<String>(),
        concept: m['concept'] as String?,
        act: m['act'] as String?,
      );
    });

    final maps = <String, MapDef>{};
    (j['maps'] as Map<String, dynamic>).forEach((id, v) {
      final m = v as Map<String, dynamic>;
      final spawn = (m['spawn'] as Map<String, dynamic>?) ?? const <String, dynamic>{};
      maps[id] = MapDef(
        id: id,
        w: m['w'] as int,
        h: m['h'] as int,
        rows: (m['rows'] as List).cast<String>(),
        objects: [
          for (final o in (m['objects'] as List? ?? const []))
            ObjDef((o as List)[0] as String, o[1] as int, o[2] as int),
        ],
        npcs: [
          for (final n in (m['npcs'] as List? ?? const []))
            NpcDef(
              id: (n as Map<String, dynamic>)['id'] as String?,
              visitor: n['visitor'] as String?,
              x: n['x'] as int,
              y: n['y'] as int,
              dir: Dir.fromLetter(n['d'] as String),
              wander: n['wander'] as int,
            ),
        ],
        animals: [
          for (final a in (m['animals'] as List? ?? const []))
            AnimalDef(
              kind: (a as Map<String, dynamic>)['a'] as String,
              x: a['x'] as int,
              y: a['y'] as int,
              wander: a['wander'] as int,
              water: a['water'] as bool,
            ),
        ],
        portals: [
          for (final p in (m['portals'] as List? ?? const []))
            PortalDef(
              x: (p as Map<String, dynamic>)['x'] as int,
              y: p['y'] as int,
              to: p['to'] as String,
              tx: p['tx'] as int,
              ty: p['ty'] as int,
              dir: Dir.fromLetter(p['d'] as String),
              via: p['via'] as String?,
            ),
        ],
        zones: [
          for (final z in (m['zones'] as List? ?? const []))
            ZoneDef((z as Map<String, dynamic>)['id'] as String, z['x'] as int, z['y'] as int,
                z['w'] as int, z['h'] as int),
        ],
        slots: [
          for (final s in (m['slots'] as List? ?? const []))
            SlotDef((s as Map<String, dynamic>)['id'] as String, s['cat'] as String, s['x'] as int,
                s['y'] as int),
        ],
        cars: [
          for (final c in (m['cars'] as List? ?? const []))
            CarDef((c as Map<String, dynamic>)['lane'] as int, c['dir'] as int,
                (c['x'] as num).toDouble(), c['sprite'] as String, (c['speed'] as num).toDouble()),
        ],
        leaf: [
          for (final l in (m['leaf'] as List? ?? const []))
            [(l as List)[0] as int, l[1] as int],
        ],
        spawnX: (spawn['x'] as int?) ?? 1,
        spawnY: (spawn['y'] as int?) ?? 1,
        spawnDir: Dir.fromLetter((spawn['d'] as String?) ?? 'd'),
        defaultZone: (m['defaultZone'] as String?) ?? 'home',
      );
    });

    return WorldDef(
      ground: ground,
      solidGround: (j['solid'] as String).split('').toSet(),
      kinds: kinds,
      maps: maps,
    );
  }

  /// A varied but fixed pick, so the same tile always looks the same.
  static int variant(int x, int y, int n) => ((x * 73 + y * 151) ^ (x * y)) % n;
}
