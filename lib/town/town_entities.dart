import 'town_content.dart';
import 'town_world.dart';

/// Something that moves tile by tile: the player, people and animals.
class Mover {
  Mover(this.tx, this.ty, this.dir);

  /// The tile it stands on, or is leaving.
  int tx;
  int ty;

  /// The tile it is moving into.
  int nx = 0;
  int ny = 0;

  /// 0 to 1 along the way from (tx, ty) to (nx, ny).
  double t = 0;
  bool moving = false;
  Dir dir;

  double get fx => moving ? tx + (nx - tx) * t : tx.toDouble();
  double get fy => moving ? ty + (ny - ty) * t : ty.toDouble();

  /// The tile that counts as "here" for what is in front of it.
  int get cx => moving && t >= 0.5 ? nx : tx;
  int get cy => moving && t >= 0.5 ? ny : ty;

  /// 0 standing, 1 or 2 the two steps.
  int get frame => !moving ? 0 : (t < 0.5 ? 1 : 2);

  bool occupies(int x, int y) => (tx == x && ty == y) || (moving && nx == x && ny == y);
}

/// A person or an animal in the world.
class Mob extends Mover {
  Mob({
    required int x,
    required int y,
    required Dir dir,
    required this.wander,
    this.npcId,
    this.visitor,
    this.animal,
    this.water = false,
  })  : homeX = x,
        homeY = y,
        super(x, y, dir);

  final String? npcId;

  /// A sprite name for ambient people (cust0 ...).
  final String? visitor;

  /// dog, cat, chicken, duck, bird, rabbit, deer, squirrel.
  final String? animal;
  final bool water;
  final int wander;
  final int homeX;
  final int homeY;

  /// Seconds until it next considers moving.
  double idle = 1;

  /// Seconds it stays still because the player is talking to it or petting it.
  double hold = 0;

  /// Time left showing a heart.
  double heart = 0;

  bool get isPerson => npcId != null || visitor != null;

  /// Which way an animal faces sideways (its art looks right).
  bool flip = false;
}

/// A car on the road.
class Car {
  Car(this.lane, this.dir, this.x, this.sprite, this.speed);

  final int lane;
  final int dir;
  double x;
  String sprite;
  final double speed;
  bool waiting = false;
}

/// One placed object: a kind, a position, and where it came from.
class ObjInst {
  ObjInst(this.kind, this.x, this.y, {this.slot, this.spot});

  final KindDef kind;
  final int x;
  final int y;

  /// The furniture slot it fills, if it is placed furniture.
  final String? slot;

  /// "x,y" of a pile of leaves.
  final String? spot;

  /// The tile of the cell at ([col], [row]) of the sprite grid.
  int cellX(int col) => x + col;
  int cellY(int row) => y - (kind.h - 1) + row;

  bool covers(int px, int py) {
    final col = px - x;
    final row = py - (y - (kind.h - 1));
    return col >= 0 && col < kind.w && row >= 0 && row < kind.h;
  }

  bool solidAtTile(int px, int py) {
    if (!covers(px, py)) return false;
    return kind.solidAt(px - x, py - (y - (kind.h - 1)));
  }

  /// Draw order: the bottom row of the sprite.
  int get sortY => y;
}

/// A map as it is right now.
class MapRuntime {
  MapRuntime(this.def);

  final MapDef def;
  final List<ObjInst> objects = [];
  final List<Mob> mobs = [];
  final List<Car> cars = [];
  late List<List<bool>> blocked;

  /// Tiles held by objects alone (ducks swim where the ground is water).
  late List<List<bool>> objectSolid;

  /// Rebuilds which tiles cannot be walked on.
  void rebuild(WorldDef world) {
    blocked = [
      for (var y = 0; y < def.h; y++)
        [for (var x = 0; x < def.w; x++) world.solidGround.contains(def.rows[y][x])],
    ];
    objectSolid = [
      for (var y = 0; y < def.h; y++) [for (var x = 0; x < def.w; x++) false],
    ];
    for (final o in objects) {
      for (var row = 0; row < o.kind.h; row++) {
        for (var col = 0; col < o.kind.w; col++) {
          if (!o.kind.solidAt(col, row)) continue;
          final px = o.cellX(col);
          final py = o.cellY(row);
          if (px >= 0 && py >= 0 && px < def.w && py < def.h) {
            blocked[py][px] = true;
            objectSolid[py][px] = true;
          }
        }
      }
    }
  }

  bool inBounds(int x, int y) => x >= 0 && y >= 0 && x < def.w && y < def.h;

  ObjInst? objectAt(int x, int y) {
    ObjInst? found;
    for (final o in objects) {
      if (!o.covers(x, y)) continue;
      final solid = o.solidAtTile(x, y);
      final acts = o.kind.act != null;
      if (!solid && !acts) continue;
      // An object you can use beats scenery on the same tile.
      if (found == null || (acts && found.kind.act == null)) found = o;
    }
    return found;
  }

  Mob? mobAt(int x, int y) {
    for (final m in mobs) {
      if (m.occupies(x, y)) return m;
    }
    return null;
  }

  PortalDef? portalAt(int x, int y) {
    for (final p in def.portals) {
      if (p.x == x && p.y == y) return p;
    }
    return null;
  }
}

// ---------------------------------------------------------------------------------------------
// What the interface shows

/// What the player is looking at. A [Prompt] can sit on top of any of these.
enum TownMode {
  world,
  shop,
  catalog,
  counter,
  menu,
  bag,
  words,
  friends,
  settings,
  plan,
  decorate,
  sleeping,
}

/// What the player is doing, as the "what are we doing?" question sees it.
enum PlayerAct { idle, walk, cross, bike, sit, sleep, fish, sweep, water, pet, use }

enum PromptKind { say, choose, quiz }

class PromptChoice {
  const PromptChoice(this.line, {this.enabled = true, this.icon});

  final Line line;
  final bool enabled;

  /// A sprite shown beside the text.
  final String? icon;
}

/// The box at the bottom: someone speaking, a question with answers, or a quiz.
class Prompt {
  Prompt({
    required this.kind,
    this.speaker,
    this.sprite,
    this.line,
    this.choices = const [],
    this.correct,
    this.icon,
    this.player = false,
  });

  final PromptKind kind;

  /// Display name of who is speaking.
  final String? speaker;

  /// Sprite name of their face (e.g. grandma_d0).
  final String? sprite;
  final Line? line;
  final List<PromptChoice> choices;

  /// For a quiz: the right answer.
  final int? correct;
  final String? icon;

  /// True when the line is the player's own.
  final bool player;

  /// For a quiz: the answer picked, once picked.
  int? picked;

  /// Whether the learner has asked for the English with the ? button.
  bool peeked = false;

  bool get answered => picked != null;
}

/// A short message over the world: a word, a reward, a place name.
class Toast {
  Toast(this.line, {this.icon, this.seconds = 2.6, this.kind = ToastKind.word, this.extra});

  final Line line;
  final String? icon;
  double seconds;
  final ToastKind kind;

  /// A second line (the reading of a place, a price ...).
  final Line? extra;
  bool peeked = false;
}

enum ToastKind { word, say, reward, place }

/// Something the game wants recorded as progress.
class TownReward {
  const TownReward(this.xp, {this.counters = const {}});

  final int xp;
  final Map<String, int> counters;
}
