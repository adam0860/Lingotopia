part of 'town_engine.dart';

/// How a conversation topic is going.
class _TopicRun {
  int wrong = 0;
}

/// Conversations, the shop and the jobs that are done by talking.
extension TownTalk on TownEngine {
  // ================================================================== the script runner

  void _play(List<_Step> steps) {
    _script
      ..clear()
      ..addAll(steps);
    _runNext();
  }

  void _insertSteps(List<_Step> steps) => _script.insertAll(0, steps);

  void _runNext() {
    _autoTimer = 0;
    while (true) {
      if (_script.isEmpty) {
        _finishScript();
        return;
      }
      final s = _script.removeAt(0);
      if (s is _DoStep) {
        s.run();
      } else if (s is _SayStep) {
        _showSay(s);
        return;
      } else if (s is _ChooseStep) {
        _showChoose(s);
        return;
      }
    }
  }

  void _finishScript() {
    _script.clear();
    _choose = null;
    prompt = null;
    _autoTimer = 0;
    final m = _talkingTo;
    if (m != null) {
      m.hold = 1.5;
      _talkingTo = null;
    }
    _changed();
  }

  ({String? speaker, String? sprite}) _faceOf(Mob? m, {bool player = false}) {
    if (player) return (speaker: save.name, sprite: '${playerSprite}_d0');
    final id = m?.npcId;
    final npc = id == null ? null : content.npc(id);
    if (npc != null) return (speaker: npc.name, sprite: '${npc.sprite}_d0');
    final v = m?.visitor;
    if (v != null) return (speaker: null, sprite: '${v}_d0');
    return (speaker: null, sprite: null);
  }

  void _showSay(_SayStep s) {
    final f = _faceOf(s.mob, player: s.player);
    prompt = Prompt(
      kind: PromptKind.say,
      speaker: f.speaker,
      sprite: f.sprite,
      line: s.line,
      player: s.player,
    );
    _hear(s.line);
    _speak(s.line);
    _autoTimer = s.auto;
    _changed();
  }

  void _showChoose(_ChooseStep s) {
    _choose = s;
    final f = _faceOf(s.mob);
    prompt = Prompt(
      kind: PromptKind.choose,
      speaker: f.speaker,
      sprite: f.sprite,
      line: s.ask,
      choices: s.choices,
    );
    final ask = s.ask;
    if (ask != null) {
      _hear(ask);
      _speak(ask);
    }
    _changed();
  }

  /// A tap on the speech box: go on to the next line.
  void advance() {
    final p = prompt;
    if (p == null) return;
    switch (p.kind) {
      case PromptKind.say:
        _runNext();
      case PromptKind.choose:
        break;
      case PromptKind.quiz:
        if (p.answered) _closeQuiz();
    }
  }

  /// The answer at position [i] of a question was tapped.
  void choose(int i) {
    final c = _choose;
    final p = prompt;
    if (c == null || p == null || p.kind != PromptKind.choose) return;
    if (i < 0 || i >= c.choices.length || !c.choices[i].enabled) return;
    _choose = null;
    prompt = null;
    c.onPick(i);
    _runNext();
  }

  void _promptA() => advance();

  // ================================================================== talking to people

  Line _ph(String id, [Mob? m, Map<String, Line> more = const {}]) {
    final subs = <String, Line>{'name': Line(save.name), ...more};
    final npcId = m?.npcId;
    if (npcId != null) subs['npc'] = content.nameLine(npcId);
    return content.phrase(id, subs: subs);
  }

  void _talkTo(Mob m) {
    final id = m.npcId;
    if (id == null || content.npc(id) == null) return;
    _talkingTo = m;
    m.hold = 600;
    _faceMob(m);
    _setAct(PlayerAct.idle);
    _actLock = 0;

    final steps = <_Step>[];
    if (!save.met.contains(id)) {
      steps.addAll(_topicSteps(m, 'meet', done: (_) => save.met.add(id)));
    } else {
      steps.add(_SayStep(_ph(rng.nextBool() ? 'hello' : 'good_to_see', m), mob: m));
      var any = false;
      for (final t in ['howare', _nextTopic(id)]) {
        if (t == null || content.topics[t] == null) continue;
        if (save.topicDay['$id|$t'] == save.day) continue;
        steps.addAll(_topicSteps(m, t));
        any = true;
      }
      if (!any && content.idle.isNotEmpty) {
        steps.add(_SayStep(_ph(content.idle[rng.nextInt(content.idle.length)], m), mob: m));
      }
    }
    steps.add(_DoStep(() => _roleStep(m)));
    _play(steps);
  }

  /// The topic this person has not talked about for the longest: their own ("<id>", "<id>2" ...),
  /// the teacher's lessons, and the small talk anyone can start ("chat_*").
  String? _nextTopic(String id) {
    final own = RegExp('^${RegExp.escape(id)}\\d*\$');
    String? best;
    var bestDay = 1 << 30;
    final ties = <String>[];
    for (final k in content.topics.keys) {
      if (!(own.hasMatch(k) || k.startsWith('chat_'))) continue;
      final d = save.topicDay['$id|$k'] ?? 0;
      if (d == save.day) continue;
      if (d < bestDay) {
        bestDay = d;
        ties
          ..clear()
          ..add(k);
      } else if (d == bestDay) {
        ties.add(k);
      }
    }
    if (ties.isEmpty) return null;
    // one extra topic a day, so that friendship cannot be farmed by talking over and over
    for (final e in save.topicDay.entries) {
      if (e.value == save.day && e.key.startsWith('$id|') && !e.key.endsWith('|howare') && !e.key.endsWith('|meet')) {
        return null;
      }
    }
    // keep their own first topic first for someone you have only just met
    if (bestDay == 0 && ties.contains(id)) return id;
    best = ties[rng.nextInt(ties.length)];
    return best;
  }

  void _roleStep(Mob m) {
    switch (m.npcId) {
      case 'shopkeeper':
        _insertSteps([_SayStep(_ph('shop_welcome', m), mob: m), _DoStep(_openShop)]);
      case 'gardener':
        _insertSteps(_gardenerSteps(m));
      case 'street_cleaner':
        _insertSteps(_cleanerSteps(m));
      case 'builder':
        _insertSteps(_builderSteps(m));
      default:
        final shop = content.shopOfNpc(m.npcId ?? '');
        if (shop != null) {
          _insertSteps([
            _SayStep(_ph(shop.food ? 'menu_welcome' : 'sh_welcome', m), mob: m),
            _DoStep(() => _openCatalog(shop)),
          ]);
        }
    }
  }

  // ------------------------------------------------------------------ topics

  List<_Step> _topicSteps(Mob m, String topicId, {void Function(bool perfect)? done}) {
    final steps = content.topics[topicId];
    if (steps == null || steps.isEmpty) return const [];
    final run = _TopicRun();
    return [_DoStep(() => _topicAt(m, topicId, steps, 0, run, done))];
  }

  void _topicAt(Mob m, String topicId, List<TopicStep> steps, int i, _TopicRun run,
      void Function(bool perfect)? done) {
    final npcId = m.npcId;
    if (npcId == null) return;
    if (i >= steps.length) {
      save.topicDay['$npcId|$topicId'] = save.day;
      final perfect = run.wrong == 0;
      _reward(perfect ? 6 : 3, {'town_talks': 1});
      _addFriendship(npcId, perfect ? 2 : 1);
      done?.call(perfect);
      _dirty();
      return;
    }
    final st = steps[i];
    void next() => _topicAt(m, topicId, steps, i + 1, run, done);

    final say = st.say;
    if (say != null) {
      _insertSteps([_SayStep(_ph(say, m), mob: m), _DoStep(next)]);
      return;
    }
    final give = st.give;
    if (give != null) {
      _insertSteps([_DoStep(() => _giveItem(give)), _DoStep(next)]);
      return;
    }
    if (st.question == null || st.ok.isEmpty) {
      next();
      return;
    }
    final ok = st.ok[rng.nextInt(st.ok.length)];
    final bad = [...st.bad]..shuffle(rng);
    final ids = [ok, ...bad.take(2)]..shuffle(rng);
    _askChoice(m, topicId, steps, i, run, done, ids, const <String>{});
  }

  void _askChoice(Mob m, String topicId, List<TopicStep> steps, int i, _TopicRun run,
      void Function(bool perfect)? done, List<String> ids, Set<String> dead) {
    final st = steps[i];
    final choices = [
      for (final id in ids) PromptChoice(_ph(id, m), enabled: !dead.contains(id)),
    ];
    _insertSteps([
      _ChooseStep(
        ask: _ph(st.question!, m),
        mob: m,
        choices: choices,
        onPick: (idx) {
          final picked = ids[idx];
          final good = st.ok.contains(picked);
          final you = _SayStep(choices[idx].line, player: true, auto: 1.6);
          if (good) {
            final re = st.reactions[picked] ?? st.reactionOk;
            onAnswerSound?.call(true);
            _insertSteps([
              you,
              if (re != null) _SayStep(_ph(re, m), mob: m),
              _DoStep(() => _topicAt(m, topicId, steps, i + 1, run, done)),
            ]);
          } else {
            run.wrong++;
            onAnswerSound?.call(false);
            final re = st.reactions[picked] ?? 'huh';
            final nowDead = {...dead, picked};
            _insertSteps([
              you,
              _SayStep(_ph(re, m), mob: m),
              _DoStep(() => _askChoice(m, topicId, steps, i, run, done, ids, nowDead)),
            ]);
          }
        },
      ),
    ]);
  }

  void _giveItem(String id) {
    save.bag[id] = (save.bag[id] ?? 0) + 1;
    final w = content.word(id);
    toast = Toast(w, icon: content.iconOf(id), kind: ToastKind.reward, seconds: 3.0);
    _hear(w);
    _dirty();
    _changed();
  }

  // ------------------------------------------------------------------ friendship

  void _addFriendship(String id, int n) {
    final next = (save.friendship[id] ?? 0) + n;
    save.friendship[id] = next;
    _dirty();
    final m = _mobWithNpc(id);
    if (m != null) m.heart = 2.2;
    if (next >= TownEngine.friendAt && !save.friendsAnnounced.contains(id)) {
      save.friendsAnnounced.add(id);
      _toastPhrase('friends_now', icon: 'i_heart');
      _reward(10, {'town_friends': 1});
    }
  }

  int friendshipOf(String npcId) => save.friendship[npcId] ?? 0;

  // ------------------------------------------------------------------ gifts

  bool canGiftTo(Mob? m) {
    final id = m?.npcId;
    return id != null && save.giftDay[id] != save.day;
  }

  /// Gives one [itemId] from the bag to whoever the player is facing.
  void giveGift(String itemId) {
    final m = facedNpc;
    if (m == null || !canGiftTo(m)) return;
    if ((save.bag[itemId] ?? 0) <= 0) return;
    final id = m.npcId!;
    final left = (save.bag[itemId] ?? 0) - 1;
    if (left <= 0) {
      save.bag.remove(itemId);
    } else {
      save.bag[itemId] = left;
    }
    save.giftDay[id] = save.day;
    mode = TownMode.world;
    _talkingTo = m;
    m.hold = 600;
    _faceMob(m);
    _play([
      _SayStep(_ph('gift_prompt', m), player: true, auto: 1.6),
      _SayStep(_ph('gift_thanks', m), mob: m),
      _DoStep(() {
        _addFriendship(id, 2);
        _reward(2, {'town_gifts': 1});
      }),
    ]);
  }

  // ------------------------------------------------------------------ the jobs people hand out

  static const List<String> _waterColors = [
    'red', 'orange', 'yellow', 'blue', 'purple', 'pink', 'white',
  ];

  List<_Step> _gardenerSteps(Mob m) {
    if (!save.tools.contains('watering_can')) {
      return [_SayStep(_ph('need_can', m), mob: m)];
    }
    if (save.waterDone >= 4) return [_SayStep(_ph('job_tomorrow', m), mob: m)];
    final fresh = save.waterColor == null;
    final color = save.waterColor ?? _waterColors[rng.nextInt(_waterColors.length)];
    save.waterColor = color;
    _dirty();
    return [
      if (fresh) _SayStep(_ph('water_offer', m), mob: m),
      _SayStep(_ph('water_req_$color', m), mob: m),
    ];
  }

  List<_Step> _cleanerSteps(Mob m) {
    if (!save.tools.contains('broom')) return [_SayStep(_ph('need_broom', m), mob: m)];
    if (leavesLeft == 0) return [_SayStep(_ph('sweep_done', m), mob: m)];
    return [_SayStep(_ph('sweep_offer', m), mob: m)];
  }

  List<_Step> _builderSteps(Mob m) {
    if (save.houseLevel >= 3) return [_SayStep(_ph('builder_max', m), mob: m)];
    final next = save.houseLevel + 1;
    final cost = content.housePrices[next] ?? 600;
    final yes = PromptChoice(_ph('yes_please', m));
    final no = PromptChoice(_ph('no_thanks', m));
    return [
      _SayStep(_ph('builder_offer', m), mob: m),
      _ChooseStep(
        ask: _ph('builder_cost', m, {'price': content.moneyLine(cost)}),
        mob: m,
        choices: [yes, no],
        onPick: (i) {
          final you = _SayStep(i == 0 ? yes.line : no.line, player: true, auto: 1.6);
          if (i == 1) {
            _insertSteps([you, _SayStep(_ph('see_you', m), mob: m)]);
            return;
          }
          if (save.money < cost) {
            _insertSteps([you, _SayStep(_ph('shop_poor', m), mob: m)]);
            return;
          }
          save.money -= cost;
          save.houseLevel = next;
          _dirty();
          _reward(15, {'town_house': 1});
          _insertSteps([you, _SayStep(_ph('builder_done', m), mob: m)]);
          _changed();
        },
      ),
    ];
  }

  // ================================================================== the store

  void _openShop() {
    mode = TownMode.shop;
    shopTab = 0;
    shopSelected = null;
    _changed();
  }

  void _leaveShop() {
    mode = TownMode.world;
    order = null;
    _orderDelay = 0;
    shopSelected = null;
    _toastPhrase('shop_thanks');
    _changed();
  }

  /// Leaving the store panel with the screen's own button.
  void leaveShop() {
    if (mode == TownMode.catalog) {
      _closeCatalog();
    } else if (mode == TownMode.counter) {
      order = null;
      _orderDelay = 0;
      mode = TownMode.shop;
      _changed();
    } else if (mode == TownMode.shop) {
      _leaveShop();
    }
  }

  void setShopTab(int i) {
    shopTab = i;
    shopSelected = null;
    _changed();
  }

  /// Tapping something in the shop: hear its name and its price.
  void selectShopItem(String id) {
    shopSelected = id;
    final price = _priceHere(id);
    if (price == null) return;
    final word = content.word(id);
    toast = Toast(
      content.phrase('shop_price', subs: {'item': word, 'price': content.moneyLine(price)}),
      icon: content.iconOf(id),
      kind: ToastKind.say,
      seconds: 4.0,
    );
    _hear(word);
    _speak(toast!.line);
    _changed();
  }

  bool owns(String id) => save.tools.contains(id);

  void buySelected() {
    final id = shopSelected;
    if (id != null) buy(id);
  }

  void buy(String id) {
    final price = _priceHere(id);
    if (price == null) return;
    final isTool = mode != TownMode.catalog && content.tools.any((t) => t.id == id);
    final fd = mode == TownMode.catalog ? null : content.furnitureDef(id);
    if (isTool && save.tools.contains(id)) {
      _toastPhrase('already_have');
      return;
    }
    if (save.money < price) {
      _toastPhrase('shop_poor');
      return;
    }
    save.money -= price;
    if (isTool) {
      save.tools.add(id);
    } else if (fd != null) {
      save.furniture[id] = (save.furniture[id] ?? 0) + 1;
    } else {
      save.bag[id] = (save.bag[id] ?? 0) + 1;
    }
    _bumpConcept(id, 2);
    _reward(1, {'town_sales': 1});
    if (mode == TownMode.catalog) {
      _boughtToast(id);
    } else {
      _toastPhrase('shop_here', icon: content.iconOf(id));
    }
    _afterAction('shop');
    _dirty();
    _changed();
  }

  /// How many of [id] are in the bag.
  int carried(String id) => save.bag[id] ?? 0;

  void sell(String id, {bool all = false}) {
    final have = save.bag[id] ?? 0;
    final price = content.priceOf(id);
    if (have <= 0 || price == null) return;
    final n = all ? have : 1;
    final left = have - n;
    if (left <= 0) {
      save.bag.remove(id);
    } else {
      save.bag[id] = left;
    }
    final total = price * n;
    _earn(total);
    _bumpConcept(id, 1);
    _reward(1, {'town_sales': n});
    toast = Toast(
      content.phrase('shop_pay', subs: {'price': content.moneyLine(total)}),
      icon: 'i_coin',
      kind: ToastKind.reward,
      seconds: 3.0,
    );
    _speak(toast!.line);
    _dirty();
    _changed();
  }

  /// Fish that can be sold.
  List<ShopEntry> get sellable =>
      [for (final f in content.fish) if ((save.bag[f.id] ?? 0) > 0) f];

  // ------------------------------------------------------------------ the counter job

  void startCounterJob() {
    if (mode != TownMode.shop) return;
    if (save.ordersDone >= 6) {
      _toastPhrase('job_tomorrow');
      return;
    }
    mode = TownMode.counter;
    _nextOrder();
    _changed();
  }

  void _nextOrder() {
    final pool = [...content.groceries]..shuffle(rng);
    final n = rng.nextDouble() < 0.5 ? 1 : 2;
    final items = [for (final g in pool.take(n)) g.id];
    final customer = 'cust${rng.nextInt(3)}';
    order = CounterOrder(items, customer);
    orderListening = rng.nextBool();
    orderPeeked = false;
    final line = content.phrase('order_customer', subs: {'list': content.orderList(items)});
    orderLine = line;
    _hear(line);
    _speak(line);
  }

  /// Say the customer's order again.
  void repeatOrder() {
    final l = orderLine;
    if (l != null) _speak(l);
  }

  /// Show the words of the order when it is being heard only.
  void peekOrder() {
    orderPeeked = true;
    _changed();
  }

  /// A product on the shelf was tapped.
  void counterPick(String id) {
    final o = order;
    if (o == null || mode != TownMode.counter) return;
    if (!o.items.contains(id)) {
      o.clean = false;
      o.picked.clear();
      _toastPhrase('order_wrong');
      _changed();
      return;
    }
    final w = content.word(id);
    _hear(w);
    _speak(w);
    o.picked.add(id);
    if (o.picked.containsAll(o.items)) _finishOrder(o);
    _changed();
  }

  void _finishOrder(CounterOrder o) {
    final tip = o.clean ? (content.pay['tip'] ?? 3) : 0;
    final pay = (content.pay['order'] ?? 12) + tip;
    save.ordersDone++;
    _earn(pay);
    _reward(3, {'town_jobs': 1});
    _toastPhrase(tip > 0 ? 'order_tip' : 'order_right', icon: 'i_coin');
    order = null;
    _orderDelay = 2.4;
  }

  void _tickOrder(double dt) {
    if (_orderDelay <= 0) return;
    _orderDelay -= dt;
    if (_orderDelay > 0) return;
    if (mode != TownMode.counter) return;
    if (save.ordersDone >= 6) {
      mode = TownMode.shop;
      _toastPhrase('job_tomorrow');
    } else {
      _nextOrder();
    }
    _changed();
  }
}
