import 'package:flutter/material.dart';

import '../theme/app_theme.dart';
import 'town_assist.dart';
import 'town_content.dart';
import 'town_engine.dart';
import 'town_entities.dart';
import 'town_save.dart';
import 'town_sprites.dart';
import 'town_hud.dart';
import 'town_world.dart';

/// The card every menu sits on: dimmed world behind, a title and a close button.
class TownPanelFrame extends StatelessWidget {
  const TownPanelFrame({
    super.key,
    required this.title,
    required this.onClose,
    required this.child,
    this.trailing,
    this.dismissOnScrim = true,
  });

  final String title;
  final VoidCallback onClose;
  final Widget child;
  final Widget? trailing;
  final bool dismissOnScrim;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final h = MediaQuery.sizeOf(context).height;
    return Stack(
      children: [
        Positioned.fill(
          child: GestureDetector(
            onTap: dismissOnScrim ? onClose : null,
            child: const ColoredBox(color: Color(0x99000000)),
          ),
        ),
        SafeArea(
          child: Center(
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: ConstrainedBox(
                constraints: BoxConstraints(maxWidth: 560, maxHeight: h * 0.8),
                child: Material(
                  color: c.ground,
                  borderRadius: BorderRadius.circular(20),
                  clipBehavior: Clip.antiAlias,
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Padding(
                        padding: const EdgeInsets.fromLTRB(18, 10, 8, 4),
                        child: Row(
                          children: [
                            Expanded(
                              child: Text(title,
                                  style: Theme.of(context).textTheme.titleLarge),
                            ),
                            if (trailing != null) trailing!,
                            IconButton(
                              icon: const Icon(Icons.close_rounded),
                              onPressed: onClose,
                              tooltip: 'Close',
                            ),
                          ],
                        ),
                      ),
                      Divider(height: 1, color: c.hairline),
                      Flexible(child: child),
                    ],
                  ),
                ),
              ),
            ),
          ),
        ),
      ],
    );
  }
}

Widget _coinPill(BuildContext context, TownEngine engine, TownSprites sprites) {
  final c = context.lingo;
  return Container(
    margin: const EdgeInsets.only(right: 4),
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
    decoration: BoxDecoration(
      color: c.raised,
      borderRadius: BorderRadius.circular(14),
      border: Border.all(color: c.hairline),
    ),
    child: Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        TownImage(sprites, 'i_coin', scale: 1.5),
        const SizedBox(width: 6),
        Text('${engine.save.money}', style: const TextStyle(fontWeight: FontWeight.w900)),
      ],
    ),
  );
}

/// A word with its English under it, for lists (always shown: lists are for study).
class _WordRow extends StatelessWidget {
  const _WordRow({required this.engine, required this.line, this.size = 17});

  final TownEngine engine;
  final Line line;
  final double size;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final rtl = engine.lang == 'ar';
    final reading = engine.showReading && line.reading.isNotEmpty && line.reading != line.text;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      mainAxisSize: MainAxisSize.min,
      children: [
        if (reading) Text(line.reading, style: TextStyle(fontSize: size * 0.6, color: c.inkMuted)),
        Align(
          alignment: rtl ? Alignment.centerRight : Alignment.centerLeft,
          child: Directionality(
            textDirection: rtl ? TextDirection.rtl : TextDirection.ltr,
            child: Text(line.text,
                style: TextStyle(fontSize: size, fontWeight: FontWeight.w800, color: c.ink)),
          ),
        ),
        if (engine.showEnglish(line))
          Text(line.en,
              style: TextStyle(fontSize: size * 0.65, color: c.inkMuted, fontStyle: FontStyle.italic)),
      ],
    );
  }
}

// =================================================================================================
// Menu

class TownMenuPanel extends StatelessWidget {
  const TownMenuPanel({
    super.key,
    required this.engine,
    required this.onHelp,
    required this.onLeave,
  });

  final TownEngine engine;
  final VoidCallback onHelp;
  final VoidCallback onLeave;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final s = engine.save;
    Widget tile(IconData icon, String label, VoidCallback onTap, {String? sub}) => ListTile(
          leading: Icon(icon, color: c.accent),
          title: Text(label, style: const TextStyle(fontWeight: FontWeight.w700)),
          subtitle: sub == null ? null : Text(sub),
          trailing: const Icon(Icons.chevron_right_rounded),
          onTap: onTap,
        );
    return TownPanelFrame(
      title: s.name,
      onClose: engine.closePanel,
      child: ListView(
        shrinkWrap: true,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(18, 10, 18, 6),
            child: Text(
              'Day ${s.day}  ·  ${s.money} coins  ·  ${s.wordsKnown} words known, ${s.wordsMet} met',
              style: TextStyle(color: c.inkMuted),
            ),
          ),
          tile(Icons.checklist_rounded, 'My day', () => engine.openPanel(TownMode.plan),
              sub: 'Today\'s plan and what you did'),
          tile(Icons.backpack_outlined, 'Bag', () => engine.openPanel(TownMode.bag),
              sub: 'Food, fish and tools'),
          tile(Icons.menu_book_outlined, 'Word book', () => engine.openPanel(TownMode.words),
              sub: 'Every word you have met in town'),
          tile(Icons.favorite_border_rounded, 'Friends', () => engine.openPanel(TownMode.friends),
              sub: 'Who you know, and how well'),
          if (engine.inHouse)
            tile(Icons.chair_outlined, 'Decorate', () => engine.openPanel(TownMode.decorate),
                sub: 'Put your furniture where you like'),
          tile(Icons.tune_rounded, 'Settings', () => engine.openPanel(TownMode.settings),
              sub: 'English help, questions, zoom'),
          tile(Icons.help_outline_rounded, 'How to play', onHelp),
          tile(Icons.logout_rounded, 'Leave town', onLeave, sub: 'Your game is saved'),
        ],
      ),
    );
  }
}

// =================================================================================================
// Shop

class TownShopPanel extends StatelessWidget {
  const TownShopPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  static const List<String> _tabs = ['Food', 'Tools', 'Furniture', 'Sell'];

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final tab = engine.shopTab;
    return TownPanelFrame(
      title: 'Store',
      onClose: engine.leaveShop,
      dismissOnScrim: false,
      trailing: _coinPill(context, engine, sprites),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 8, 12, 4),
            child: Row(
              children: [
                for (var i = 0; i < _tabs.length; i++)
                  Expanded(
                    child: Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 3),
                      child: ChoiceChip(
                        label: SizedBox(
                          width: double.infinity,
                          child: Text(_tabs[i], textAlign: TextAlign.center),
                        ),
                        selected: tab == i,
                        onSelected: (_) => engine.setShopTab(i),
                      ),
                    ),
                  ),
              ],
            ),
          ),
          Flexible(
            child: ListView(
              shrinkWrap: true,
              padding: const EdgeInsets.fromLTRB(12, 4, 12, 8),
              children: switch (tab) {
                0 => [for (final g in engine.content.groceries) _buyRow(context, g.id, g.icon, g.price)],
                1 => [for (final t in engine.content.tools) _buyRow(context, t.id, t.icon, t.price, tool: true)],
                2 => [
                    for (final f in engine.content.furniture)
                      _buyRow(context, f.id, f.sprite, f.price, furniture: true),
                  ],
                _ => _sellRows(context),
              },
            ),
          ),
          Divider(height: 1, color: c.hairline),
          Padding(
            padding: const EdgeInsets.all(12),
            child: Row(
              children: [
                Expanded(
                  child: FilledButton.icon(
                    onPressed: engine.startCounterJob,
                    icon: const Icon(Icons.work_outline_rounded),
                    label: Text('Work at the counter  (${engine.save.ordersDone}/6 today)'),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _buyRow(BuildContext context, String id, String icon, int price,
      {bool tool = false, bool furniture = false}) {
    final c = context.lingo;
    final selected = engine.shopSelected == id;
    final owned = tool && engine.owns(id);
    final have = furniture ? (engine.save.furniture[id] ?? 0) : 0;
    final canAfford = engine.save.money >= price;
    return Padding(
      padding: const EdgeInsets.only(top: 6),
      child: Material(
        color: selected ? c.accent.withValues(alpha: 0.14) : c.raised,
        borderRadius: BorderRadius.circular(14),
        child: InkWell(
          borderRadius: BorderRadius.circular(14),
          onTap: () => engine.selectShopItem(id),
          child: Container(
            padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: selected ? c.accent : c.hairline, width: selected ? 2 : 1),
            ),
            child: Row(
              children: [
                SizedBox(width: 56, child: Center(child: TownImage(sprites, icon, scale: furniture ? 1.5 : 2.5))),
                const SizedBox(width: 8),
                Expanded(child: _WordRow(engine: engine, line: engine.content.word(id))),
                if (have > 0)
                  Padding(
                    padding: const EdgeInsets.only(right: 8),
                    child: Text('×$have', style: TextStyle(color: c.inkMuted, fontWeight: FontWeight.w700)),
                  ),
                if (owned)
                  Icon(Icons.check_circle_rounded, color: c.success)
                else if (selected)
                  FilledButton(
                    onPressed: canAfford ? engine.buySelected : null,
                    child: Row(mainAxisSize: MainAxisSize.min, children: [
                      TownImage(sprites, 'i_coin', scale: 1),
                      const SizedBox(width: 4),
                      Text('$price'),
                    ]),
                  )
                else
                  Row(mainAxisSize: MainAxisSize.min, children: [
                    TownImage(sprites, 'i_coin', scale: 1),
                    const SizedBox(width: 4),
                    Text('$price', style: const TextStyle(fontWeight: FontWeight.w800)),
                  ]),
              ],
            ),
          ),
        ),
      ),
    );
  }

  List<Widget> _sellRows(BuildContext context) {
    final c = context.lingo;
    final items = engine.sellable;
    if (items.isEmpty) {
      return [
        Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            children: [
              Text(engine.content.phrase('shop_nothing').text,
                  textAlign: TextAlign.center,
                  textDirection: engine.lang == 'ar' ? TextDirection.rtl : TextDirection.ltr,
                  style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800)),
              const SizedBox(height: 6),
              Text('Catch fish in the pond and sell them here.', style: TextStyle(color: c.inkMuted)),
            ],
          ),
        ),
      ];
    }
    return [
      for (final f in items)
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Container(
            padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
            decoration: BoxDecoration(
              color: c.raised,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: c.hairline),
            ),
            child: Row(
              children: [
                SizedBox(width: 56, child: Center(child: TownImage(sprites, f.icon, scale: 2.5))),
                const SizedBox(width: 8),
                Expanded(child: _WordRow(engine: engine, line: engine.content.word(f.id))),
                Text('×${engine.carried(f.id)}  ',
                    style: TextStyle(color: c.inkMuted, fontWeight: FontWeight.w700)),
                OutlinedButton(
                  onPressed: () => engine.sell(f.id),
                  child: Row(mainAxisSize: MainAxisSize.min, children: [
                    TownImage(sprites, 'i_coin', scale: 1),
                    const SizedBox(width: 4),
                    Text('${f.price}'),
                  ]),
                ),
                if (engine.carried(f.id) > 1)
                  Padding(
                    padding: const EdgeInsets.only(left: 6),
                    child: FilledButton(
                      onPressed: () => engine.sell(f.id, all: true),
                      child: const Text('All'),
                    ),
                  ),
              ],
            ),
          ),
        ),
    ];
  }
}

// =================================================================================================

// ---------------------------------------------------------------------------
// A mall shop or restaurant

class TownCatalogPanel extends StatelessWidget {
  const TownCatalogPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final shop = engine.content.shops[engine.catalogShop];
    final rows = TownShopPanel(engine: engine, sprites: sprites);
    return TownPanelFrame(
      title: shop == null ? 'Shop' : (shop.food ? 'Menu' : 'Shop'),
      onClose: engine.leaveShop,
      dismissOnScrim: false,
      trailing: _coinPill(context, engine, sprites),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (shop != null)
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 0),
              child: _WordRow(engine: engine, line: engine.content.word(shop.concept)),
            ),
          Flexible(
            child: ListView(
              shrinkWrap: true,
              padding: const EdgeInsets.fromLTRB(12, 4, 12, 12),
              children: [
                for (final e in engine.catalogItems) rows._buyRow(context, e.id, e.icon, e.price),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

// The counter job

class TownCounterPanel extends StatelessWidget {
  const TownCounterPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final o = engine.order;
    final line = engine.orderLine;
    final hidden = engine.orderListening && !engine.orderPeeked;
    return TownPanelFrame(
      title: 'Counter  ${engine.save.ordersDone}/6',
      onClose: engine.leaveShop,
      dismissOnScrim: false,
      trailing: _coinPill(context, engine, sprites),
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: c.raised,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: c.hairline),
              ),
              child: Row(
                children: [
                  if (o != null) TownImage(sprites, '${o.customer}_d0', scale: 3.5),
                  const SizedBox(width: 12),
                  Expanded(
                    child: o == null || line == null
                        ? Text('…', style: TextStyle(fontSize: 26, color: c.inkMuted))
                        : hidden
                            ? Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text('Listen to the order', style: TextStyle(color: c.inkMuted)),
                                  const SizedBox(height: 6),
                                  Wrap(spacing: 8, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
                                    FilledButton.icon(
                                      onPressed: engine.repeatOrder,
                                      icon: const Icon(Icons.volume_up_rounded),
                                      label: const Text('Hear it again'),
                                    ),
                                    TextButton(onPressed: engine.peekOrder, child: const Text('Show words')),
                                  ]),
                                ],
                              )
                            : Row(
                                children: [
                                  Expanded(
                                    child: _OrderLine(engine: engine, line: line),
                                  ),
                                  IconButton(
                                    onPressed: engine.repeatOrder,
                                    icon: const Icon(Icons.volume_up_rounded),
                                  ),
                                ],
                              ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),
            Text('Tap what the customer asked for', style: TextStyle(color: c.inkMuted)),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final g in engine.content.groceries)
                  _Product(
                    engine: engine,
                    sprites: sprites,
                    id: g.id,
                    icon: g.icon,
                    picked: o?.picked.contains(g.id) ?? false,
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _OrderLine extends StatelessWidget {
  const _OrderLine({required this.engine, required this.line});

  final TownEngine engine;
  final Line line;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final rtl = engine.lang == 'ar';
    final english = engine.showEnglish(line);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        if (engine.showReading && line.reading.isNotEmpty && line.reading != line.text)
          Text(line.reading, style: TextStyle(color: c.inkMuted, fontSize: 12)),
        Align(
          alignment: rtl ? Alignment.centerRight : Alignment.centerLeft,
          child: Directionality(
            textDirection: rtl ? TextDirection.rtl : TextDirection.ltr,
            child: Text(line.text, style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w800)),
          ),
        ),
        if (english)
          Text(line.en, style: TextStyle(color: c.inkMuted, fontStyle: FontStyle.italic)),
      ],
    );
  }
}

class _Product extends StatelessWidget {
  const _Product({
    required this.engine,
    required this.sprites,
    required this.id,
    required this.icon,
    required this.picked,
  });

  final TownEngine engine;
  final TownSprites sprites;
  final String id;
  final String icon;
  final bool picked;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    return SizedBox(
      width: 96,
      child: Material(
        color: picked ? c.success.withValues(alpha: 0.2) : c.raised,
        borderRadius: BorderRadius.circular(14),
        child: InkWell(
          borderRadius: BorderRadius.circular(14),
          onTap: () => engine.counterPick(id),
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 4),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: picked ? c.success : c.hairline, width: picked ? 2 : 1),
            ),
            child: Column(
              children: [
                TownImage(sprites, icon, scale: 3),
                const SizedBox(height: 4),
                _WordRow(engine: engine, line: engine.content.word(id), size: 14),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

// =================================================================================================
// Bag

class TownBagPanel extends StatelessWidget {
  const TownBagPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final s = engine.save;
    final npc = engine.facedNpc;
    final canGive = npc != null && engine.canGiftTo(npc);
    final food = [
      for (final e in s.bag.entries)
        if (e.value > 0) e,
    ];
    final tools = [for (final t in engine.content.tools) if (s.tools.contains(t.id)) t];

    Widget row(String id, String icon, {int? count, bool gift = false}) => Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Container(
            padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
            decoration: BoxDecoration(
              color: c.raised,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: c.hairline),
            ),
            child: Row(
              children: [
                SizedBox(width: 52, child: Center(child: TownImage(sprites, icon, scale: 2.5))),
                const SizedBox(width: 8),
                Expanded(child: _WordRow(engine: engine, line: engine.content.word(id))),
                if (count != null)
                  Text('×$count', style: TextStyle(color: c.inkMuted, fontWeight: FontWeight.w800)),
                if (gift && canGive)
                  Padding(
                    padding: const EdgeInsets.only(left: 8),
                    child: FilledButton.icon(
                      onPressed: () => engine.giveGift(id),
                      icon: const Icon(Icons.card_giftcard_rounded, size: 18),
                      label: const Text('Give'),
                    ),
                  ),
              ],
            ),
          ),
        );

    return TownPanelFrame(
      title: 'Bag',
      onClose: () => engine.openPanel(TownMode.menu),
      child: ListView(
        shrinkWrap: true,
        padding: const EdgeInsets.fromLTRB(12, 6, 12, 14),
        children: [
          if (npc != null)
            Padding(
              padding: const EdgeInsets.only(top: 4, bottom: 2),
              child: Text(
                canGive
                    ? 'You are facing ${engine.content.nameLine(npc.npcId!).text}. Give something as a gift.'
                    : 'You already gave ${engine.content.nameLine(npc.npcId!).text} a gift today.',
                style: TextStyle(color: c.inkMuted),
              ),
            ),
          if (tools.isEmpty && food.isEmpty)
            Padding(
              padding: const EdgeInsets.all(24),
              child: Text('Nothing here yet. Buy things at the store or catch fish in the pond.',
                  textAlign: TextAlign.center, style: TextStyle(color: c.inkMuted)),
            ),
          if (tools.isNotEmpty) ...[
            const Padding(
              padding: EdgeInsets.only(top: 8),
              child: Text('Tools', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
            for (final t in tools) row(t.id, t.icon),
          ],
          if (food.isNotEmpty) ...[
            const Padding(
              padding: EdgeInsets.only(top: 12),
              child: Text('Food and fish', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
            for (final e in food)
              row(e.key, engine.content.iconOf(e.key) ?? 'i_apple', count: e.value, gift: true),
          ],
        ],
      ),
    );
  }
}

// =================================================================================================
// Word book

class TownWordsPanel extends StatefulWidget {
  const TownWordsPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  State<TownWordsPanel> createState() => _TownWordsPanelState();
}

class _TownWordsPanelState extends State<TownWordsPanel> {
  int _filter = 0; // 0 all, 1 learning, 2 known, 3 not met

  static const Map<String, String> _kinds = {
    'place': 'Places',
    'household': 'At home',
    'garden': 'Garden',
    'food': 'Food',
    'fish': 'Fish',
    'animal': 'Animals',
    'military': 'Military',
    'church': 'Church',
    'zoo': 'Zoo',
    'dining': 'Restaurants',
    'meal': 'Meals',
    'nature': 'Nature',
    'person': 'People',
    'tool': 'Tools',
    'thing': 'Things',
    'color': 'Colors',
  };

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final engine = widget.engine;
    final s = engine.save;
    final all = engine.content.concepts.values.toList();
    bool keep(Concept k) {
      final sc = s.concepts[k.id] ?? 0;
      return switch (_filter) {
        1 => sc > 0 && sc < TownSave.knownScore,
        2 => sc >= TownSave.knownScore,
        3 => sc == 0,
        _ => true,
      };
    }

    final byKind = <String, List<Concept>>{};
    for (final k in all) {
      if (keep(k)) byKind.putIfAbsent(k.kind, () => []).add(k);
    }
    final rows = <Widget>[];
    for (final kind in [..._kinds.keys, ...byKind.keys.where((k) => !_kinds.containsKey(k))]) {
      final list = byKind[kind];
      if (list == null || list.isEmpty) continue;
      rows.add(Padding(
        padding: const EdgeInsets.fromLTRB(6, 14, 6, 4),
        child: Text(_kinds[kind] ?? kind,
            style: TextStyle(fontWeight: FontWeight.w800, color: c.inkMuted)),
      ));
      for (final k in list) {
        final sc = s.concepts[k.id] ?? 0;
        final line = engine.content.word(k.id);
        rows.add(InkWell(
          onTap: () => engine.say(line),
          borderRadius: BorderRadius.circular(12),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 7),
            child: Row(
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      _WordRow(engine: engine, line: Line(line.text, reading: line.reading, id: k.id)),
                      Text(k.en, style: TextStyle(fontSize: 12, color: c.inkMuted)),
                    ],
                  ),
                ),
                for (var i = 0; i < 5; i++)
                  Padding(
                    padding: const EdgeInsets.only(left: 3),
                    child: Icon(
                      Icons.circle,
                      size: 9,
                      color: i < (sc + 1) ~/ 2
                          ? (sc >= TownSave.knownScore ? c.success : c.caution)
                          : c.track,
                    ),
                  ),
              ],
            ),
          ),
        ));
      }
    }

    return TownPanelFrame(
      title: 'Word book',
      onClose: () => engine.openPanel(TownMode.menu),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(18, 8, 18, 0),
            child: Row(
              children: [
                Expanded(
                  child: Text(
                    '${s.wordsKnown} known  ·  ${s.wordsMet} met  ·  ${all.length} in town',
                    style: TextStyle(color: c.inkMuted),
                  ),
                ),
              ],
            ),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 8, 12, 0),
            child: Wrap(
              spacing: 6,
              children: [
                for (final e in ['All', 'Learning', 'Known', 'Not met'].indexed)
                  ChoiceChip(
                    label: Text(e.$2),
                    selected: _filter == e.$1,
                    onSelected: (_) => setState(() => _filter = e.$1),
                  ),
              ],
            ),
          ),
          Flexible(
            child: ListView(
              shrinkWrap: true,
              padding: const EdgeInsets.fromLTRB(12, 0, 12, 14),
              children: rows,
            ),
          ),
        ],
      ),
    );
  }
}

// =================================================================================================
// Friends

class TownFriendsPanel extends StatelessWidget {
  const TownFriendsPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final s = engine.save;
    return TownPanelFrame(
      title: 'Friends',
      onClose: () => engine.openPanel(TownMode.menu),
      child: ListView(
        shrinkWrap: true,
        padding: const EdgeInsets.fromLTRB(12, 8, 12, 14),
        children: [
          for (final n in engine.content.npcs.values)
            Padding(
              padding: const EdgeInsets.only(top: 6),
              child: Container(
                padding: const EdgeInsets.all(10),
                decoration: BoxDecoration(
                  color: c.raised,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: c.hairline),
                ),
                child: Row(
                  children: [
                    s.met.contains(n.id)
                        ? TownImage(sprites, '${n.sprite}_d0', scale: 2.2)
                        : Opacity(opacity: 0.35, child: TownImage(sprites, '${n.sprite}_d0', scale: 2.2)),
                    const SizedBox(width: 12),
                    Expanded(
                      child: s.met.contains(n.id)
                          ? Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                _WordRow(
                                    engine: engine,
                                    line: Line(n.name, reading: n.nameReading),
                                    size: 18),
                                _WordRow(engine: engine, line: engine.content.word(n.concept), size: 14),
                              ],
                            )
                          : Text('Not met yet', style: TextStyle(color: c.inkMuted)),
                    ),
                    Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        for (var i = 0; i < 5; i++)
                          Icon(
                            i < TownEngine.heartsFor(s.friendship[n.id] ?? 0)
                                ? Icons.favorite_rounded
                                : Icons.favorite_border_rounded,
                            size: 20,
                            color: i < TownEngine.heartsFor(s.friendship[n.id] ?? 0)
                                ? const Color(0xFFE5534B)
                                : c.inkMuted,
                          ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }
}

// =================================================================================================
// My day: the plan, what was done, and how the questions are going

class TownPlanPanel extends StatelessWidget {
  const TownPlanPanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final s = engine.save;
    final content = engine.content;
    final now = DateTime.now().millisecondsSinceEpoch;
    Widget heading(String t) => Padding(
          padding: const EdgeInsets.fromLTRB(4, 14, 4, 4),
          child: Text(t, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
        );
    Widget row(Line? line, {required bool done}) {
      if (line == null) return const SizedBox.shrink();
      return Padding(
        padding: const EdgeInsets.only(top: 6),
        child: InkWell(
          borderRadius: BorderRadius.circular(14),
          onTap: () => engine.say(line),
          child: Container(
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              color: c.raised,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: c.hairline),
            ),
            child: Row(
              children: [
                Icon(done ? Icons.check_circle_rounded : Icons.radio_button_unchecked_rounded,
                    color: done ? const Color(0xFF3BA55D) : c.inkMuted),
                const SizedBox(width: 12),
                Expanded(child: _WordRow(engine: engine, line: line, size: 17)),
                Icon(Icons.volume_up_rounded, size: 20, color: c.inkMuted),
              ],
            ),
          ),
        ),
      );
    }

    final todayDone = [for (final a in content.teach) if (s.todayDone.contains(a)) a];
    return TownPanelFrame(
      title: 'My day',
      onClose: () => engine.openPanel(TownMode.menu),
      child: ListView(
        shrinkWrap: true,
        padding: const EdgeInsets.fromLTRB(12, 0, 12, 16),
        children: [
          heading('Day ${s.day}'),
          _WordRow(engine: engine, line: content.phrase('plan_title'), size: 20),
          for (final item in engine.planItems)
            row(content.actLine(item.done ? 'past' : 'will', item.act), done: item.done),
          if (engine.planItems.isEmpty)
            Text('Nothing planned yet.', style: TextStyle(color: c.inkMuted)),
          heading('What I did today'),
          if (todayDone.isEmpty)
            Text('Nothing yet. Go and do something!', style: TextStyle(color: c.inkMuted)),
          for (final a in todayDone) row(content.actLine('past', a), done: true),
          heading('Your questions'),
          Text(
            '${s.srs.knownCount} known for good, ${s.srs.total - s.srs.knownCount} being learned, '
            '${s.srs.dueCount(now)} due now.',
            style: TextStyle(color: c.inkMuted),
          ),
          const SizedBox(height: 4),
          Text(
            'A question you answer right comes back later and later: after a minute, then five '
            'minutes, an hour, a day, a week. A mistake brings it back soon.',
            style: TextStyle(color: c.inkMuted, fontSize: 12.5),
          ),
        ],
      ),
    );
  }
}

// =================================================================================================
// Settings

class TownSettingsPanel extends StatefulWidget {
  const TownSettingsPanel({
    super.key,
    required this.engine,
    required this.zoom,
    required this.onChanged,
    required this.onZoom,
    required this.onReset,
  });

  final TownEngine engine;
  final int zoom;

  /// Called after the English help, questions or readings were changed.
  final VoidCallback onChanged;
  final void Function(int zoom) onZoom;
  final VoidCallback onReset;

  @override
  State<TownSettingsPanel> createState() => _TownSettingsPanelState();
}

class _TownSettingsPanelState extends State<TownSettingsPanel> {
  late int _zoom = widget.zoom;

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final e = widget.engine;
    Widget heading(String t) => Padding(
          padding: const EdgeInsets.fromLTRB(6, 16, 6, 4),
          child: Text(t, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 15)),
        );
    return TownPanelFrame(
      title: 'Settings',
      onClose: () => e.openPanel(TownMode.menu),
      child: ListView(
        shrinkWrap: true,
        padding: const EdgeInsets.fromLTRB(12, 0, 12, 16),
        children: [
          heading('English help'),
          for (final m in AssistMode.values)
            RadioListTile<AssistMode>(
              dense: true,
              contentPadding: EdgeInsets.zero,
              value: m,
              groupValue: e.assistMode,
              title: Text(m.label, style: const TextStyle(fontWeight: FontWeight.w700)),
              subtitle: Text(m.help),
              onChanged: (v) {
                if (v == null) return;
                setState(() => e.assistMode = v);
                widget.onChanged();
              },
            ),
          Text(
            'The EN button in the corner of the game turns English on and off at any time.',
            style: TextStyle(color: c.inkMuted, fontSize: 12.5),
          ),
          heading('Questions while you play'),
          for (final r in QuizRate.values)
            RadioListTile<QuizRate>(
              dense: true,
              contentPadding: EdgeInsets.zero,
              value: r,
              groupValue: e.quizRate,
              title: Text(r.label, style: const TextStyle(fontWeight: FontWeight.w700)),
              onChanged: (v) {
                if (v == null) return;
                setState(() => e.quizRate = v);
                widget.onChanged();
              },
            ),
          heading('You'),
          SegmentedButton<bool>(
            segments: const [
              ButtonSegment(value: false, label: Text('I am a man')),
              ButtonSegment(value: true, label: Text('I am a woman')),
            ],
            selected: {e.save.female},
            onSelectionChanged: (v) {
              setState(() => e.setFemale(v.first));
              widget.onChanged();
            },
          ),
          Padding(
            padding: const EdgeInsets.only(top: 4),
            child: Text(
              'Some languages say things differently about a man and a woman, such as "I did" in '
              'Russian. This picks the forms the game uses for you.',
              style: TextStyle(color: c.inkMuted, fontSize: 12.5),
            ),
          ),
          heading('Zoom'),
          SegmentedButton<int>(
            segments: const [
              ButtonSegment(value: 0, label: Text('Small')),
              ButtonSegment(value: 1, label: Text('Medium')),
              ButtonSegment(value: 2, label: Text('Large')),
            ],
            selected: {_zoom},
            onSelectionChanged: (v) {
              setState(() => _zoom = v.first);
              widget.onZoom(v.first);
            },
          ),
          if (e.lang == 'ja') ...[
            heading('Japanese'),
            SwitchListTile(
              dense: true,
              contentPadding: EdgeInsets.zero,
              title: const Text('Show readings'),
              subtitle: const Text('Kana above words that use kanji.'),
              value: e.showReading,
              onChanged: (v) {
                setState(() => e.showReading = v);
                widget.onChanged();
              },
            ),
          ],
          heading('Your town'),
          OutlinedButton.icon(
            onPressed: widget.onReset,
            icon: const Icon(Icons.delete_outline_rounded),
            label: const Text('Start this town over'),
            style: OutlinedButton.styleFrom(foregroundColor: const Color(0xFFE5534B)),
          ),
        ],
      ),
    );
  }
}

// =================================================================================================
// Decorate

/// A sheet at the bottom of the screen for placing furniture. The world stays
/// visible above it, looking at the spot being edited.
class TownDecoratePanel extends StatelessWidget {
  const TownDecoratePanel({super.key, required this.engine, required this.sprites});

  final TownEngine engine;
  final TownSprites sprites;

  static String _slotLabel(String cat) => switch (cat) {
        'wide' => 'Wide',
        'wall' => 'Wall',
        _ => 'Floor',
      };

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final slots = engine.slots;
    final sel = engine.decorSlot;
    final selSlot = [for (final s in slots) if (s.id == sel) s].firstOrNull;
    final owned = [
      for (final f in engine.content.furniture)
        if ((engine.save.furniture[f.id] ?? 0) > 0) f,
    ];
    final h = MediaQuery.sizeOf(context).height;
    return Align(
      alignment: Alignment.bottomCenter,
      child: SafeArea(
        top: false,
        child: Container(
          constraints: BoxConstraints(maxWidth: 640, maxHeight: h * 0.46),
          margin: const EdgeInsets.all(8),
          decoration: BoxDecoration(
            color: c.ground,
            borderRadius: BorderRadius.circular(20),
            border: Border.all(color: c.hairline),
            boxShadow: const [BoxShadow(color: Color(0x66000000), blurRadius: 16)],
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 8, 8, 0),
                child: Row(
                  children: [
                    const Expanded(
                      child: Text('Decorate', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 18)),
                    ),
                    TextButton(onPressed: engine.closePanel, child: const Text('Done')),
                  ],
                ),
              ),
              if (slots.isEmpty)
                const Padding(
                  padding: EdgeInsets.all(20),
                  child: Text('Go inside your house to decorate it.'),
                )
              else ...[
                SizedBox(
                  height: 44,
                  child: ListView(
                    scrollDirection: Axis.horizontal,
                    padding: const EdgeInsets.symmetric(horizontal: 10),
                    children: [
                      for (final e in slots.indexed)
                        Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 3),
                          child: ChoiceChip(
                            avatar: engine.save.placed.containsKey(e.$2.id)
                                ? const Icon(Icons.check_rounded, size: 16)
                                : null,
                            label: Text('${_slotLabel(e.$2.cat)} ${e.$1 + 1}'),
                            selected: sel == e.$2.id,
                            onSelected: (_) => engine.selectSlot(e.$2.id),
                          ),
                        ),
                    ],
                  ),
                ),
                Flexible(
                  child: selSlot == null
                      ? Padding(
                          padding: const EdgeInsets.all(18),
                          child: Text('Pick a spot, then pick a piece of furniture for it.',
                              style: TextStyle(color: c.inkMuted)),
                        )
                      : ListView(
                          shrinkWrap: true,
                          padding: const EdgeInsets.fromLTRB(12, 4, 12, 12),
                          children: [
                            if (engine.save.placed.containsKey(selSlot.id))
                              Padding(
                                padding: const EdgeInsets.only(top: 4),
                                child: OutlinedButton.icon(
                                  onPressed: () => engine.removeFurniture(selSlot.id),
                                  icon: const Icon(Icons.undo_rounded),
                                  label: const Text('Take it away'),
                                ),
                              ),
                            if (owned.isEmpty)
                              Padding(
                                padding: const EdgeInsets.all(14),
                                child: Text('You have no furniture yet. Buy some at the store.',
                                    style: TextStyle(color: c.inkMuted)),
                              ),
                            for (final f in owned)
                              _furnitureRow(context, f, selSlot),
                          ],
                        ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }

  Widget _furnitureRow(BuildContext context, FurnitureDef f, SlotDef slot) {
    final c = context.lingo;
    final fits = f.slot == slot.cat;
    final free = engine.freeFurniture(f.id);
    final can = fits && free > 0;
    return Padding(
      padding: const EdgeInsets.only(top: 6),
      child: Opacity(
        opacity: fits ? 1 : 0.45,
        child: Container(
          padding: const EdgeInsets.all(8),
          decoration: BoxDecoration(
            color: c.raised,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: c.hairline),
          ),
          child: Row(
            children: [
              SizedBox(width: 60, child: Center(child: TownImage(sprites, f.sprite, scale: 1.5))),
              const SizedBox(width: 8),
              Expanded(child: _WordRow(engine: engine, line: engine.content.word(f.id))),
              Text('×$free  ', style: TextStyle(color: c.inkMuted, fontWeight: FontWeight.w700)),
              FilledButton(
                onPressed: can ? () => engine.placeFurniture(slot.id, f.id) : null,
                child: Text(fits ? 'Place' : _slotLabel(f.slot)),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
