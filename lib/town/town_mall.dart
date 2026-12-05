part of 'town_engine.dart';

/// The mall: shop and restaurant catalogues, eating at the food court, escalators and the lift.
extension TownMall on TownEngine {
  /// A clerk or cook has finished greeting you: the catalogue opens.
  void _openCatalog(MallShop shop) {
    mode = TownMode.catalog;
    catalogShop = shop.id;
    shopSelected = null;
    _changed();
  }

  /// The things for sale in the open catalogue.
  List<ShopEntry> get catalogItems => content.shops[catalogShop]?.items ?? const [];

  /// The price of [id] where you are standing: in a catalogue, that shop's own price.
  int? _priceHere(String id) {
    if (mode == TownMode.catalog) {
      final e = content.mallEntry(id, shop: catalogShop);
      if (e != null) return e.price;
    }
    return content.priceOf(id);
  }

  void _closeCatalog() {
    mode = TownMode.world;
    catalogShop = null;
    shopSelected = null;
    _toastPhrase('sh_bye');
    _changed();
  }

  /// The item name in the form a sentence like "I bought ..." needs.
  Line _objectWord(String id) => content.word(id, forOrder: true);

  void _boughtToast(String id) {
    _toastPhrase('bought_item', subs: {'item': _objectWord(id)}, icon: content.iconOf(id));
  }

  static const Set<String> _drinkItems = {
    'soda', 'milkshake', 'lemonade', 'smoothie', 'green_tea', 'kvass', 'coffee', 'juice', 'tea', 'water',
    'milk',
  };

  /// Eating at a food court table: uses up one meal from the bag. Returns false when there is none.
  bool _dine() {
    String? meal;
    for (final e in save.bag.entries) {
      if (e.value > 0 && content.isMeal(e.key)) {
        meal = e.key;
        break;
      }
    }
    if (meal == null) {
      _toastPhrase('need_food');
      return false;
    }
    final left = (save.bag[meal] ?? 1) - 1;
    if (left <= 0) {
      save.bag.remove(meal);
    } else {
      save.bag[meal] = left;
    }
    _bumpConcept(meal, 2);
    _toastPhrase(_drinkItems.contains(meal) ? 'drink_item' : 'eat_item',
        subs: {'item': _objectWord(meal)}, icon: content.iconOf(meal));
    _dirty();
    return true;
  }

  /// You have just come out of an escalator or the lift on the other floor.
  void _rideThrough(String via) {
    if (via == 'elevator') {
      _toastPhrase('elevator_say');
    } else {
      final line = content.actLine('act', 'escalator');
      if (line != null) _toastLine(line);
    }
    _afterAction(via);
  }
}
