import 'package:flutter/services.dart' show rootBundle;

import 'town_content.dart';
import 'town_sprites.dart';
import 'town_world.dart';

/// Everything the town needs from the app bundle, for one language.
class TownAssets {
  TownAssets({required this.lang, required this.content, required this.world, required this.sprites});

  final String lang;
  final TownContent content;
  final WorldDef world;
  final TownSprites sprites;

  /// The languages the town has been written for so far.
  static const Set<String> languages = {'ru', 'es', 'ar', 'ja'};

  static bool supports(String lang) => languages.contains(lang);

  static Future<TownAssets> load(String lang) async {
    final raw = await Future.wait([
      rootBundle.loadString('assets/town/content.json'),
      rootBundle.loadString('assets/town/maps.json'),
      rootBundle.loadString('assets/town/sprites.json'),
    ]);
    final sprites = await TownSprites.load(raw[2]);
    return TownAssets(
      lang: lang,
      content: TownContent.parse(raw[0], lang),
      world: WorldDef.parse(raw[1]),
      sprites: sprites,
    );
  }

  void dispose() => sprites.dispose();
}
