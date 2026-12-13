class Controller(object):
    # Never raise in a listener of a client event: the client passes the error on.

    def __init__(self):
        self.events = []
        self.battle_events = []
        self.lobby_listener = None
        self.banner_shown = False
        self.cfg = self.defaults = None
        self.kept = set()
        self.items = None
        self.history = None
        # The lobby is loaded, whatever page it shows.
        self.garage = False
        self.active = False
        self.vehicle = None
        self.gun = None
        # Per kind: [loaded, fired, amount seen last].
        self.shells = {}
        self.unlimited = set()
        self.own = False
        self.hint = None
        self.panel = Panel(self.moved, self.chosen)
        self.scene = None
        self.elsewhere = False
        self.route = None
        self.covered = False
        self.windows = None
        self.clicks = None

    def subscribe(self):
        self.defaults = load_config()
        self.cfg, self.kept = load_saved(dict(self.defaults))
        _configure_logging(self.cfg)
        self.history = load_history()
        self.folder = _data_folder()
        self.items = dependency.instance(IItemsCache)
        for event, listener in (
                (g_playerEvents.onAccountBecomeNonPlayer, self.leave_garage),
                (g_playerEvents.onAvatarReady, self.start),
                (g_playerEvents.onAvatarBecomeNonPlayer, self.stop),
                (g_playerEvents.onDisconnected, self.stop),
                (g_currentVehicle.onChanged, self.refresh),
                (self.items.onSyncCompleted, self.refresh)):
            event += listener
            self.events.append((event, listener))

        # The lobby notification is optional and independent of counting.
        try:
            from gui.shared import events, g_eventBus
            key = events.GUICommonEvent.LOBBY_VIEW_LOADED
            g_eventBus.addListener(key, self.on_lobby)
            self.lobby_listener = (g_eventBus, key)
        except Exception as exc:
            _warn(exc)
        self.guard_clicks()

    def guard_clicks(self):
        # The client hands a mouse button to its whole interface first (GUI.handleKeyEvent in
        # game.py) and has no place to register before that.
        self.unguard_clicks()
        try:
            client = GUI.handleKeyEvent

            def handle(event):
                try:
                    if event.isMouseButton() and self.panel.mouse(event):
                        return True
                except Exception as exc:
                    # The client's input must go on: the button goes to the client instead.
                    _once(('mouse', type(exc)), 'error', '%r' % (exc,))
                return client(event)

            GUI.handleKeyEvent = handle
            self.clicks = (handle, client)
        except Exception as exc:
            _warn(exc)

    def unguard_clicks(self):
        if self.clicks is not None:
            (handle, client), self.clicks = self.clicks, None
            try:
                # Another mod may have put its function in front since: that one stays.
                if GUI.handleKeyEvent is handle:
                    GUI.handleKeyEvent = client
            except Exception as exc:
                _warn(exc)

    def on_lobby(self, event):
        self.garage = True
        self.watch_route()
        self.watch_windows()
        self.show_banner(event)
        vehicle, self.hint = self.hint, None
        if vehicle is not None and self.cfg['autoHint']:
            self.show_hint(vehicle)
        self.refresh()

    def watch_route(self):
        # The client starts its state machine anew with every lobby.
        self.unwatch_route()
        try:
            from gui.Scaleform.lobby_entry import getLobbyStateMachine
            machine = getLobbyStateMachine()
            machine.onVisibleRouteChanged += self.on_route
            self.route = machine.onVisibleRouteChanged
            self.on_route(machine.visibleRouteInfo)
        except Exception as exc:
            self.elsewhere = False
            _warn(exc)

    def unwatch_route(self):
        if self.route is not None:
            route, self.route = self.route, None
            try:
                route -= self.on_route
            except Exception as exc:
                _warn(exc)

    def on_route(self, info, *args):
        try:
            from gui.lobby_state_machine.states import isHangarState
            self.elsewhere = not isHangarState(info.state)
            _log('info', 'Lobby shows %r: display %s'
                 % (info.state, 'off' if self.elsewhere else 'on'))
            self.show(self.scene)
        except Exception as exc:
            self.elsewhere = False
            _warn(exc)

    def watch_windows(self):
        self.unwatch_windows()
        try:
            from skeletons.gui.impl import IGuiLoader
            windows = dependency.instance(IGuiLoader).windowsManager
            windows.onWindowStatusChanged += self.on_window
            self.windows = windows
            self.on_window()
        except Exception as exc:
            self.covered = False
            _warn(exc)

    def unwatch_windows(self):
        if self.windows is not None:
            windows, self.windows = self.windows, None
            try:
                windows.onWindowStatusChanged -= self.on_window
            except Exception as exc:
                _warn(exc)

    def on_window(self, window_id=None, status=None, *args):
        try:
            from frameworks.wulf import WindowFlags, WindowLayer, WindowStatus
            # The client's own rule for a window above the garage (Hangar.py), without the layer of
            # windows that float beside the display, such as a chat.
            layers = (WindowLayer.TOP_SUB_VIEW, WindowLayer.FULLSCREEN_WINDOW,
                      WindowLayer.TOP_WINDOW, WindowLayer.OVERLAY)

            def covers(window):
                if (window.typeFlag in (WindowFlags.TOOLTIP, WindowFlags.CONTEXT_MENU)
                        or window.layer not in layers):
                    return False
                # The client reports a window while it is still being built, and asked for its
                # status then it fails: the reported window has the reported status.
                state = (status if window.uniqueID == window_id
                         else getattr(window, 'windowStatus', None))
                return state in (WindowStatus.LOADING, WindowStatus.LOADED)

            above = self.windows.findWindows(covers)
            names = '%r' % (above,)
        except Exception as exc:
            # Not asked again: the display then stands under the windows.
            self.unwatch_windows()
            above, names = [], 'unknown'
            _warn(exc)
        if bool(above) != self.covered:
            self.covered = bool(above)
            _log('info', 'Windows above the lobby: %s' % names)
            self.show(self.scene)

    def leave_garage(self, *args):
        self.garage = False
        self.show(None)

    def show_banner(self, *args):
        if self.banner_shown:
            return
        try:
            from gui import SystemMessages
            message = ('<font size="16" color="#00b034">%s</font>'
                       '<font size="14" color="#F5DEB3"><tab><tab><b> ver. </b></font>'
                       '<font size="16" color="#00F5FF">%s</font>'
                       '<br><font size="15" color="#FFFF00">WG client up to %s</font>'
                       % (u'@MOD_NAME@', __version__, WG_CLIENT_SERIES))
            SystemMessages.pushMessage(message, SystemMessages.SM_TYPE.GameGreeting)
            self.banner_shown = True
            print('[ammo-advisor] greeting delivered: ammo-advisor %s' % __version__)
        except Exception as exc:
            _warn(exc)

    def close(self):
        if self.lobby_listener is not None:
            bus, key = self.lobby_listener
            self.lobby_listener = None
            try:
                bus.removeListener(key, self.on_lobby)
            except Exception as exc:
                _warn(exc)
        self.unwatch_route()
        self.unwatch_windows()
        self.unguard_clicks()
        self.leave_garage()
        self.stop()
        while self.events:
            event, listener = self.events.pop()
            try:
                event -= listener
            except Exception as exc:
                _warn(exc)

    def advise(self, item, shells):
        entry = self.history['vehicles'].get('%d' % item.intCD, {})
        fitted = item.descriptor.gun.compactDescr
        return (entry,) + advise([rows for gun, rows in entry.get('battles', []) if gun == fitted],
                                 [(shell.intCD, shell.count) for shell in shells],
                                 item.ammoMaxSize, self.cfg['minBattles'],
                                 self.cfg['historySize'])

    def refresh(self, *args):
        if not self.garage:
            return
        try:
            item = g_currentVehicle.item
            if item is None:
                self.show(None)
                return
            shells = item.shells.installed.getItems()
            entry, sample, rows, scarce = self.advise(item, shells)
            self.show(garage_scene(_lang(), _name(item), [shell.type for shell in shells],
                                   [shell.count for shell in shells], sample, rows, scarce,
                                   self.cfg['minBattles'], item.ammoMaxSize, self.folder))
        except Exception as exc:
            _warn(exc)

    def show(self, scene):
        self.scene = scene
        if scene is None or not self.garage or self.elsewhere or self.covered:
            self.panel.hide()
        else:
            self.panel.show(dict(scene, theme=self.cfg['theme'],
                                 transparency=self.cfg['transparency'],
                                 historySize=self.cfg['historySize']), self.cfg['garagePosition'])

    def moved(self, place):
        self.cfg['garagePosition'] = [round(place[0], 4), round(place[1], 4)]
        self.kept.add('garagePosition')
        save_saved(self.cfg, self.kept)
        _log('info', 'Panel moved: garagePosition %r' % (self.cfg['garagePosition'],))

    def chosen(self, key, value):
        key = str(key)
        if key == 'reset':
            # historySize stays: a reset of the display must not cost counted battles.
            self.cfg = dict(self.defaults, historySize=self.cfg['historySize'])
            self.kept &= set(['historySize'])
            self.panel.open = False
        elif key in ('theme', 'transparency', 'historySize'):
            cfg = dict(self.cfg)
            # Scaleform may pass the values as text.
            cfg[key] = str(value) if key == 'theme' else int(float(value))
            if key == 'historySize':
                cfg[key] = max(cfg[key], cfg['minBattles'])
            self.cfg = _validate_config(cfg)
            self.kept.add(key)
        else:
            raise ValueError(key)
        save_saved(self.cfg, self.kept)
        _log('info', 'Setting chosen: %s %r' % (key, value))
        # Not show(self.scene): historySize changes sample and suggestion.
        self.refresh()

    def show_hint(self, counted):
        try:
            item = g_currentVehicle.item
            if item is None or item.intCD != counted:
                return
            shells = item.shells.installed.getItems()
            entry, sample, rows, scarce = self.advise(item, shells)
            suggestion = [[row[0], row[2]] for row in rows or ()]
            if (rows is None or sample < HINT_BATTLES or not worth_hint(rows)
                    or suggestion == entry.get('shown')):
                return
            from gui import SystemMessages
            from gui.shared.notifications import NotificationPriorityLevel
            # The client's template of this type has low priority, and that shows no pop-up.
            SystemMessages.pushMessage(
                advice_message(_lang(), _name(item), [shell.type for shell in shells], sample,
                               rows, scarce),
                SystemMessages.SM_TYPE.Information, NotificationPriorityLevel.MEDIUM)
            _log('info', 'Advice shown: vehicle %s, battles %s, suggestion %r'
                 % (item.intCD, sample, suggestion))
            entry['shown'] = suggestion
            save_history(self.history)
        except Exception as exc:
            _warn(exc)

    def start(self, *args):
        self.stop()
        try:
            if BattleReplay.isPlaying():
                _log('info', 'Battle not counted: replay')
                return
            player = BigWorld.player()
            arena = player.arena
            if arena.guiType not in (ARENA_GUI_TYPE.RANDOM, ARENA_GUI_TYPE.MAPBOX):
                _log('info', 'Battle not counted: arena type %s' % arena.guiType)
                return
            if arena.period >= ARENA_PERIOD.BATTLE:
                # After a reconnect the amounts at the start are unknown.
                _log('info', 'Battle not counted: already running')
                return
            provider = dependency.instance(IBattleSessionProvider)
            self.vehicle = provider.getArenaDP().getVehicleInfo().vehicleType.compactDescr
            self.gun = player.vehicleTypeDescriptor.gun.compactDescr
            if type(self.gun) not in _INTS or self.gun <= 0:
                # In the file any other value would get that file put aside at the next start.
                raise ValueError('gun %r' % (self.gun,))
            ammo = provider.shared.ammo
            for event, listener in ((ammo.onShellsAdded, self.on_added),
                                    (ammo.onShellsUpdated, self.on_updated),
                                    (ammo.onShellsCleared, self.on_cleared)):
                event += listener
                self.battle_events.append((event, listener))
            self.active = True
            # The shells may be set already, as for the client's own ammo panel.
            for shell in ammo.getOrderedShellsLayout():
                self.on_added(*shell)
        except Exception as exc:
            self.release()
            _warn(exc)

    def stop(self, *args):
        try:
            if self.active:
                self.record()
        except Exception as exc:
            _warn(exc)
        self.release()

    def release(self):
        self.active = self.own = False
        self.shells = {}
        self.unlimited = set()
        while self.battle_events:
            event, listener = self.battle_events.pop()
            try:
                event -= listener
            except Exception as exc:
                _warn(exc)

    def record(self):
        battle = sorted([kind, entry[0], entry[1]] for kind, entry in self.shells.items()
                        if kind not in self.unlimited)
        if not any(loaded for kind, loaded, fired in battle):
            _log('info', 'Battle not counted: no shells loaded')
            return
        battles = self.history['vehicles'].setdefault(
            '%d' % self.vehicle, {'battles': []})['battles']
        battles.append([self.gun, battle])
        del battles[:-self.cfg['historySize']]
        save_history(self.history)
        self.hint = self.vehicle
        _log('info', 'Battle counted: vehicle %s, gun %s, shells %r'
             % (self.vehicle, self.gun, battle))

    def begun(self):
        # Until then no shot is possible: a changed amount is another loadout.
        return BigWorld.player().arena.period >= ARENA_PERIOD.BATTLE

    def on_added(self, kind, descriptor, quantity, in_clip, gun, infinite, *args):
        try:
            # After the own vehicle's destruction the client loads the shells of the vehicle
            # watched into the same controller, at times under the own gun's settings.
            self.own = BigWorld.player().isVehicleAlive
            # A negative amount is the client's "unknown": never an amount for the history.
            if not self.own or quantity < 0:
                return
            # Every kind the gun fires belongs to the battle, loaded or not, as in the garage.
            for other in gun.shots:
                self.shells.setdefault(other, [0, 0, 0])
            if infinite:
                self.unlimited.add(kind)
            entry = self.shells.setdefault(kind, [0, 0, 0])
            # In battle a kind may come late or be loaded anew: that takes nothing back.
            entry[0] = max(entry[0], quantity) if self.begun() else quantity
            entry[2] = quantity
        except Exception as exc:
            self.release()
            _warn(exc)

    def on_updated(self, kind, quantity, *args):
        try:
            entry = self.shells.get(kind)
            if not self.own or entry is None or quantity < 0:
                return
            if not self.begun():
                entry[0] = quantity
            elif quantity < entry[2]:
                entry[1] += entry[2] - quantity
                _log('debug', 'Shell %s: %s left, %s fired' % (kind, quantity, entry[1]))
            entry[2] = quantity
        except Exception as exc:
            self.release()
            _warn(exc)

    def on_cleared(self, *args):
        try:
            # In the countdown the client loads the chosen setup anew, perhaps without a kind
            # it had before. In battle it clears at the own destruction: the counts stay.
            if not self.begun():
                self.shells = {}
                self.unlimited = set()
        except Exception as exc:
            self.release()
            _warn(exc)


def _name(item):
    name = item.userName
    return name.decode('utf-8', 'replace') if isinstance(name, bytes) else name
