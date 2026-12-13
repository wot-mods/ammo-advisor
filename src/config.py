# -*- coding: utf-8 -*-
DEFAULT_JSON = b'{"garagePosition": [0.27, 0.4], "theme": "classic", "transparency": 10, "minBattles": 2, "historySize": 100, "autoHint": true, "logLevel": "error"}'
import json
import os
import re
import sys

# Raise only with the file format: the mod puts files of any other schema aside.
HISTORY_SCHEMA = 2
HISTORY_MAX_BYTES = 4 * 1024 * 1024
# int and, in the client's Python 2, long.
_INTS = (int, type(1 << 64))


def _parse_config(raw):
    if isinstance(raw, bytes):
        raw = raw.decode('utf-8-sig')
    # Match quoted strings first so an embedded // or escaped quote survives.
    raw = re.sub(r'"(?:[^"\\]|\\.)*"|//[^\r\n]*',
                 lambda m: '' if m.group().startswith('//') else m.group(), raw)
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError('expected a JSON object')
    return data


def _validate_config(data):
    # build.py execs this function in isolation via AST: it may use only builtins, json and re.
    place = data['garagePosition']
    if (not isinstance(place, list) or len(place) != 2
            or any(type(v) not in (int, float) or not 0 <= v <= 1 for v in place)):
        raise ValueError('garagePosition')
    if data['theme'] not in ('modern', 'classic'):
        raise ValueError('theme')
    clear = data['transparency']
    if type(clear) not in (int, float) or not 0 <= clear <= 70:
        raise ValueError('transparency')
    for name, low, high in (('minBattles', 2, 200), ('historySize', data['minBattles'], 600)):
        if type(data[name]) is not int or not low <= data[name] <= high:
            raise ValueError(name)
    if type(data['autoHint']) is not bool:
        raise ValueError('autoHint')
    if data['logLevel'] not in ('error', 'info', 'debug'):
        raise ValueError('logLevel')
    return data


def _config_path(name):
    root = os.getcwd()
    if os.path.basename(root).lower() in ('win32', 'win64'):
        root = os.path.dirname(root)
    return os.path.join(root, 'mods', 'configs', 'ammo-advisor', name)


def _data_folder():
    folder = os.path.dirname(_config_path('history.json'))
    if isinstance(folder, bytes):
        # The client's Python 2 gives the working folder as bytes.
        folder = folder.decode(sys.getfilesystemencoding() or 'utf-8', 'replace')
    return folder


def load_config():
    defaults = _validate_config(_parse_config(DEFAULT_JSON))
    try:
        with open(_config_path('ammo-advisor.jsonc'), 'rb') as stream:
            raw = stream.read(65537)
        if len(raw) > 65536:
            raise ValueError('file exceeds 64 KiB')
        overrides = _parse_config(raw)
        data = dict(defaults)
        for key in defaults:
            if key in overrides:
                data[key] = overrides[key]
        return _validate_config(data)
    except (IOError, OSError) as exc:
        if exc.errno != 2:
            _warn('Cannot read local config. Using packaged settings.')
    except (KeyError, ValueError, TypeError, OverflowError, RuntimeError):
        _warn('Invalid local config. Using packaged settings.')
    return defaults


SAVED_KEYS = ('garagePosition', 'theme', 'transparency', 'historySize')


def load_saved(cfg):
    try:
        with open(_config_path('display.json'), 'rb') as stream:
            saved = json.loads(stream.read(4096).decode('utf-8-sig'))
        data = dict(cfg)
        keys = set(key for key in SAVED_KEYS if key in saved)
        for key in keys:
            data[key] = saved[key]
        if type(data['historySize']) is int and data['historySize'] < data['minBattles']:
            # A config changed since must not void everything saved.
            data['historySize'] = data['minBattles']
        return _validate_config(data), keys
    except (IOError, OSError) as exc:
        if exc.errno != 2:
            _warn('Cannot read saved settings.')
    except (KeyError, ValueError, TypeError, AttributeError, OverflowError, RuntimeError):
        _warn('Invalid saved settings. Using config values.')
    return cfg, set()


def save_saved(cfg, keys):
    """Writes only what was set in the game: the other keys keep following config.jsonc."""
    path = _config_path('display.json')
    try:
        os.makedirs(os.path.dirname(path))
    except OSError:
        pass  # The folder usually exists already; open() reports real problems.
    try:
        with open(path, 'wb') as stream:
            stream.write(json.dumps(dict((key, cfg[key]) for key in keys)).encode('utf-8'))
    except (IOError, OSError) as exc:
        _warn(exc)

def _counts(rows, width):
    return isinstance(rows, list) and all(
        isinstance(row, list) and len(row) == width
        and all(type(value) in _INTS and value >= 0 for value in row) for row in rows)


def _check_history(data):
    # {"schema": 2, "vehicles": {"<vehicle>": {"battles": [[gun, [[kind, loaded, fired], ...]],
    # ...], "shown": [[kind, suggestion], ...]}}}
    if (not isinstance(data, dict) or data.get('schema') != HISTORY_SCHEMA
            or not isinstance(data.get('vehicles'), dict)):
        raise ValueError('schema or vehicles')
    for vehicle, entry in data['vehicles'].items():
        if (not isinstance(entry, dict) or not isinstance(entry.get('battles'), list)
                or not all(isinstance(battle, list) and len(battle) == 2
                           and type(battle[0]) in _INTS and battle[0] > 0
                           and _counts(battle[1], 3) for battle in entry['battles'])
                or not _counts(entry.get('shown', []), 2)):
            raise ValueError('vehicle %s' % vehicle)
    return data


def _replace(source, target):
    # The client's Python 2 renames only onto a free name on Windows. If the second step fails,
    # only the source is left: load_history() takes a side file that stands alone.
    try:
        os.remove(target)
    except OSError as exc:
        if exc.errno != 2:
            raise
    os.rename(source, target)


def load_history():
    path = _config_path('history.json')
    try:
        try:
            stream = open(path, 'rb')
        except (IOError, OSError) as exc:
            if exc.errno != 2:
                raise
            # A swap that stopped half way left only the side file, written to its end.
            os.rename(path + '.tmp', path)
            _warn('History restored from history.json.tmp')
            stream = open(path, 'rb')
        with stream:
            raw = stream.read(HISTORY_MAX_BYTES + 1)
        if len(raw) > HISTORY_MAX_BYTES:
            raise ValueError('file exceeds %d bytes' % HISTORY_MAX_BYTES)
        return _check_history(json.loads(raw.decode('utf-8-sig')))
    except (IOError, OSError) as exc:
        # No file and no side file is the first start. Starting empty beside a file that is only
        # locked would overwrite it later.
        if exc.errno != 2:
            raise RuntimeError('Cannot read history, staying inactive: %r' % (exc,))
    except (ValueError, TypeError, AttributeError, OverflowError, RuntimeError) as exc:
        _warn('Invalid history, put aside as history.bad.json: %r' % (exc,))
        try:
            _replace(path, _config_path('history.bad.json'))
        except (IOError, OSError) as error:
            raise RuntimeError('Cannot put the history aside, staying inactive: %r' % (error,))
    return {'schema': HISTORY_SCHEMA, 'vehicles': {}}


def _fit(history):
    # load_history() puts a larger file aside: each vehicle keeps at most half as many battles as
    # the longest history, the newest ones, until the text fits.
    while True:
        raw = json.dumps(history, separators=(',', ':')).encode('utf-8')
        longest = max([len(entry['battles']) for entry in history['vehicles'].values()] or [0])
        if len(raw) <= HISTORY_MAX_BYTES or not longest:
            return raw
        keep = longest // 2
        for entry in history['vehicles'].values():
            battles = entry['battles']
            # del battles[:-0] would delete nothing.
            del battles[:max(len(battles) - keep, 0)]
        _warn('History trimmed to %d battles per vehicle' % keep)


def save_history(history):
    """Writes beside the file and swaps then: a crash while writing leaves the old file whole."""
    path = _config_path('history.json')
    try:
        os.makedirs(os.path.dirname(path))
    except OSError:
        pass  # The folder usually exists already; open() reports real problems.
    try:
        with open(path + '.tmp', 'wb') as stream:
            stream.write(_fit(history))
            # On the disk before the old file goes: a power loss must not leave an empty one.
            stream.flush()
            os.fsync(stream.fileno())
        _replace(path + '.tmp', path)
    except (IOError, OSError) as exc:
        _warn(exc)
