import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

import '../data/app_settings.dart';
import '../data/models.dart';
import '../theme/app_theme.dart';
import '../ui/app_card.dart';
import 'town_assets.dart';
import 'town_hud.dart';
import 'town_save.dart';
import 'town_screen.dart';

/// The door to Lingo Town: start a town, or carry on with the one you have.
class TownLobbyScreen extends StatefulWidget {
  const TownLobbyScreen({super.key, required this.deck});

  final Deck deck;

  @override
  State<TownLobbyScreen> createState() => _TownLobbyScreenState();
}

class _TownLobbyScreenState extends State<TownLobbyScreen> {
  TownAssets? _assets;
  TownSave? _existing;
  bool _loading = true;
  String? _error;

  late final TextEditingController _name;
  int _look = 0;
  bool _female = false;

  String get _lang => widget.deck.language;
  bool get _supported => TownAssets.supports(_lang);

  static const Map<String, String> _names = {
    'ru': 'Russian',
    'es': 'Spanish',
    'ar': 'Arabic',
    'ja': 'Japanese',
  };

  @override
  void initState() {
    super.initState();
    final saved = context.read<AppSettings>().displayName;
    _name = TextEditingController(text: saved.isEmpty ? '' : saved);
    if (_supported) {
      _load();
    } else {
      _loading = false;
    }
  }

  @override
  void dispose() {
    _name.dispose();
    _assets?.dispose();
    super.dispose();
  }

  Future<void> _load() async {
    try {
      final assets = _assets ?? await TownAssets.load(_lang);
      final existing = await TownStore.load(_lang);
      if (!mounted) {
        assets.dispose();
        return;
      }
      setState(() {
        _assets = assets;
        _existing = existing;
        _loading = false;
        _error = null;
      });
    } catch (e) {
      if (!mounted) return;
      setState(() {
        _loading = false;
        _error = 'The town could not be loaded: $e';
      });
    }
  }

  Future<void> _open(TownSave save) async {
    final assets = _assets;
    if (assets == null) return;
    await Navigator.of(context).push(MaterialPageRoute<void>(
      builder: (_) => TownScreen(assets: assets, save: save, deckId: widget.deck.id),
    ));
    if (mounted) _load();
  }

  Future<void> _start() async {
    final name = _name.text.trim().isEmpty ? 'Alex' : _name.text.trim();
    final save = TownSave()
      ..name = name
      ..look = _look
      ..female = _female;
    await TownStore.save(_lang, save);
    await _open(save);
  }

  Future<void> _continue() async {
    final save = await TownStore.load(_lang);
    if (save != null) await _open(save);
  }

  Future<void> _startOver() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Start a new town?'),
        content: const Text('The town you have now, with its house, money, friends and word progress, will be erased.'),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(false), child: const Text('Cancel')),
          FilledButton(onPressed: () => Navigator.of(ctx).pop(true), child: const Text('Erase it')),
        ],
      ),
    );
    if (ok != true) return;
    await TownStore.erase(_lang);
    if (mounted) _load();
  }

  @override
  Widget build(BuildContext context) {
    final c = context.lingo;
    final text = Theme.of(context).textTheme;
    return Scaffold(
      appBar: AppBar(title: const Text('Lingo Town')),
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 640),
            child: ListView(
              padding: const EdgeInsets.fromLTRB(20, 8, 20, 32),
              children: [
                Text(
                  'Walk around a little town, talk to the people who live there, shop, work, '
                  'make friends and fill your house. All of it in ${_names[_lang] ?? widget.deck.languageName}.',
                  style: text.bodyLarge,
                ),
                const SizedBox(height: 16),
                if (!_supported) _notYet(context) else if (_loading) const Padding(
                  padding: EdgeInsets.all(40),
                  child: Center(child: CircularProgressIndicator()),
                ) else if (_error != null) AppCard(child: Text(_error!)) else ..._body(context),
                const SizedBox(height: 18),
                Text(
                  'Written so far for Russian, Spanish, Arabic and Japanese. The other languages '
                  'follow once these feel finished.',
                  style: text.bodySmall?.copyWith(color: c.inkMuted),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _notYet(BuildContext context) {
    final text = Theme.of(context).textTheme;
    return AppCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('Not in ${widget.deck.languageName} yet', style: text.titleMedium),
          const SizedBox(height: 6),
          const Text('Lingo Town is open in Russian, Spanish, Arabic and Japanese. Change your language on '
              'the Learn tab to play it.'),
        ],
      ),
    );
  }

  List<Widget> _body(BuildContext context) {
    final c = context.lingo;
    final text = Theme.of(context).textTheme;
    final assets = _assets!;
    final ex = _existing;
    final children = <Widget>[];
    if (ex != null) {
      children.addAll([
        AppCard(
          child: Row(
            children: [
              TownImage(assets.sprites, 'player${ex.look}_d0', scale: 3),
              const SizedBox(width: 16),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(ex.name, style: text.titleMedium),
                    const SizedBox(height: 2),
                    Text(
                      'Day ${ex.day}  ·  ${ex.money} coins  ·  house ${ex.houseLevel}',
                      style: text.bodySmall,
                    ),
                    Text(
                      '${ex.wordsKnown} words known, ${ex.wordsMet} met',
                      style: text.bodySmall?.copyWith(color: c.inkMuted),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
        const SizedBox(height: 14),
        FilledButton.icon(
          onPressed: _continue,
          icon: const Icon(Icons.play_arrow_rounded),
          label: const Text('Continue'),
          style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
        ),
        const SizedBox(height: 10),
        OutlinedButton(
          onPressed: _startOver,
          style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(46)),
          child: const Text('Start a new town'),
        ),
      ]);
      return children;
    }

    children.addAll([
      AppCard(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Your name', style: text.titleSmall),
            const SizedBox(height: 8),
            TextField(
              controller: _name,
              maxLength: 14,
              textCapitalization: TextCapitalization.words,
              decoration: const InputDecoration(hintText: 'Alex', counterText: ''),
            ),
            const SizedBox(height: 14),
            Text('Your look', style: text.titleSmall),
            const SizedBox(height: 8),
            Row(
              children: [
                for (var i = 0; i < 3; i++)
                  Padding(
                    padding: const EdgeInsets.only(right: 12),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(14),
                      onTap: () => setState(() => _look = i),
                      child: Container(
                        padding: const EdgeInsets.all(10),
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(14),
                          color: _look == i ? c.accent.withValues(alpha: 0.14) : c.raised,
                          border: Border.all(color: _look == i ? c.accent : c.hairline, width: _look == i ? 2 : 1),
                        ),
                        child: TownImage(assets.sprites, 'player${i}_d0', scale: 3.5),
                      ),
                    ),
                  ),
              ],
            ),
            const SizedBox(height: 14),
            Text('How you talk about yourself', style: text.titleSmall),
            const SizedBox(height: 8),
            SegmentedButton<bool>(
              segments: const [
                ButtonSegment(value: false, label: Text('As a man')),
                ButtonSegment(value: true, label: Text('As a woman')),
              ],
              selected: {_female},
              onSelectionChanged: (v) => setState(() => _female = v.first),
            ),
            const SizedBox(height: 4),
            Text(
              'In Russian "I did" is different for a man and a woman, and Spanish and Arabic have '
              'such forms too. You can change this later in Settings.',
              style: text.bodySmall?.copyWith(color: c.inkMuted),
            ),
          ],
        ),
      ),
      const SizedBox(height: 14),
      FilledButton.icon(
        onPressed: _start,
        icon: const Icon(Icons.home_rounded),
        label: const Text('Move in'),
        style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
      ),
    ]);
    return children;
  }
}
