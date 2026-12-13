_TEXTS = {
    'en': {
        'title': u'Ammo Advisor: {0}, {1} battles',
        'row': u'{0}: {1} loaded, suggested {2} (average {3}, {4}%: {5}, empty {6})',
        'scarce': u'Ammo capacity is tight',
        'point': u'.',
        'battles': u'{0} BATTLES', 'progress': u'{0} / {1} BATTLES', 'count': u'{0} / {1} battles',
        'tight': u'TIGHT CAPACITY', 'none': u'NO SUGGESTION YET', 'shortNone': u'NO SUGGESTION',
        'missing': u'Battles: {0} of {1}, {2} more needed.',
        'suggestion': u'SUGGESTED', 'now': u'now {0}', 'need': u'DEMAND PER BATTLE',
        'average': u'Ø {0}', 'top': u'{0}%: {1}', 'empty': u'empty {0}×',
        'short': u'Covering 9 of 10 counted battles needs {0} slots, the vehicle has {1}. The '
                 u'suggestion splits them by share.',
        'from': u'From {0} random battles with this gun.',
        'covers': u'As an estimate, each kind lasts in 9 of 10 such battles, and all {0} slots '
                  u'are filled.',
        'loaded': u'LOADED NOW',
        'counted': u'Counted are random battles and Mapbox, no replays. Battles with another '
                   u'gun count separately.',
        'design': u'THEME', 'modern': u'MODERN', 'classic': u'CLASSIC', 'reset': u'RESET ALL',
        'resetAsk': u'RESET ALL?', 'yes': u'YES', 'no': u'NO', 'backup': u'BACKUP',
        'stored': u'Counted battles (history.json) and settings (display.json) are in:',
        'transparency': u'TRANSPARENCY', 'pct': u'{0}%', 'history': u'BATTLES PER VEHICLE',
        # "||" splits the blocks, "|" their lines: the heading, then lines that fit 280 px.
        'help': (u'MOVE|Hold Ctrl and drag the display with|the left mouse button.||'
                 u'RESET|Open the gear, choose “Reset all” and|confirm with “Yes”: position, '
                 u'theme and|transparency as at the start.||'
                 u'SUGGESTION|From {0} battles with this gun on; each|further battle refines '
                 u'it. It is an|estimate: each kind would have lasted in|9 of 10 counted '
                 u'battles. The arrow shows|changes of 3 shells or more.|'
                 u'Counted: random battles and Mapbox.'),
    },
    'de': {
        'title': u'Ammo Advisor: {0}, {1} Gefechte',
        'row': u'{0}: {1} geladen, Vorschlag {2} (Schnitt {3}, {4} %: {5}, leer {6})',
        'scarce': u'Vorrat knapp',
        'point': u',',
        'battles': u'{0} GEFECHTE', 'progress': u'{0} / {1} GEFECHTE',
        'count': u'{0} / {1} Gefechte', 'tight': u'VORRAT KNAPP', 'none': u'NOCH KEIN VORSCHLAG',
        'shortNone': u'KEIN VORSCHLAG',
        'missing': u'Gefechte: {0} von {1}, es fehlen noch {2}.',
        'suggestion': u'VORSCHLAG', 'now': u'jetzt {0}', 'need': u'BEDARF JE GEFECHT',
        'average': u'Ø {0}', 'top': u'{0} %: {1}', 'empty': u'leer {0}×',
        'short': u'Der Bedarf in 9 von 10 gezählten Gefechten braucht {0} Plätze, das Fahrzeug '
                 u'hat {1}. Der Vorschlag teilt sie nach Anteil.',
        'from': u'Aus {0} Zufallsgefechten mit dieser Kanone.',
        'covers': u'Als Schätzung reicht er je Sorte in 9 von 10 solchen Gefechten und füllt '
                  u'alle {0} Plätze.',
        'loaded': u'JETZT GELADEN',
        'counted': u'Gezählt werden Zufallsgefecht und Mapbox, ohne Wiederholungen. Gefechte '
                   u'mit einer anderen Kanone zählen getrennt.',
        'design': u'DESIGN', 'modern': u'MODERN', 'classic': u'KLASSIK',
        'transparency': u'TRANSPARENZ', 'pct': u'{0} %', 'history': u'GEFECHTE JE FAHRZEUG',
        'reset': u'ALLES ZURÜCKSETZEN', 'resetAsk': u'ALLES ZURÜCKSETZEN?', 'yes': u'JA',
        'no': u'NEIN', 'backup': u'DATEN SICHERN',
        'stored': u'Gezählte Gefechte (history.json) und Einstellungen (display.json) liegen in:',
        'help': (u'VERSCHIEBEN|Strg-Taste halten und die Anzeige|mit der linken '
                 u'Maustaste ziehen.||'
                 u'ZURÜCKSETZEN|Zahnrad öffnen und »Alles zurücksetzen«|wählen, mit »Ja« '
                 u'bestätigen: Position,|Design und Transparenz wie am Anfang.||'
                 u'VORSCHLAG|Ab {0} Gefechten mit dieser Kanone; jedes|weitere Gefecht macht '
                 u'ihn genauer. Er ist|eine Schätzung: Je Sorte hätte er in 9 von|10 gezählten '
                 u'Gefechten gereicht. Der Pfeil|zeigt Änderungen ab 3 Granaten.|'
                 u'Gezählt: Zufallsgefecht und Mapbox.'),
    },
}
# The client's SHELL_TYPES. kind() in card/Card.hx colours these names.
_KINDS = {'ARMOR_PIERCING': u'AP', 'ARMOR_PIERCING_CR': u'APCR', 'ARMOR_PIERCING_HE': u'HESH',
          'HOLLOW_CHARGE': u'HEAT', 'HIGH_EXPLOSIVE': u'HE'}
# Exactly the characters card/Card.hx embeds.
_FONT_RANGES = ((0x20, 0x7e), (0xa0, 0x148), (0x14a, 0x17f), (0x400, 0x45f), (0x2013, 0x2014),
                (0x2018, 0x2019), (0x201c, 0x201d), (0x2026, 0x2026), (0x20ac, 0x20ac))
# click() in card/Card.hx counts on steps of 10; config.py allows up to the last one.
CLEAR_STEPS = (0, 10, 20, 30, 40, 50, 60, 70)
# click() in card/Card.hx counts on four buttons; config.py allows up to the last one.
HISTORY_STEPS = (50, 100, 300, 600)
# What fits 308 px at 12 px (the notes) and 280 px at 12.5 px (the help).
_LINE = 46
_HELP = 40
# HANDLE in card/Card.hx.
_HANDLE = 34


def _printable(text):
    """Characters outside the font become "?"; the film would leave them out."""
    return u''.join(ch if any(a <= ord(ch) <= b for a, b in _FONT_RANGES) else u'?'
                    for ch in text)


def _wrap(text, width=_LINE):
    lines = []
    for word in text.split(u' '):
        if lines and len(lines[-1]) + 1 + len(word) <= width:
            lines[-1] += u' ' + word
        else:
            lines.append(word)
    return lines


def _wrap_path(path, width=_HELP):
    parts, start = [], 0
    for i, ch in enumerate(path):
        if ch in u'/\\':
            parts.append(path[start:i + 1])
            start = i + 1
    parts.append(path[start:])
    lines = []
    for part in parts:
        if lines and len(lines[-1]) + len(part) <= width:
            lines[-1] += part
        else:
            lines.append(part)
    return [line for line in lines if line]


def _labels(kinds):
    # Two shells of one kind, such as standard and premium AP: the later one gets a number.
    labels, seen = [], {}
    for kind in kinds:
        short = _KINDS.get(kind, u'%s' % kind)
        seen[short] = seen.get(short, 0) + 1
        labels.append((short + (u' %d' % seen[short] if seen[short] > 1 else u''), short))
    return labels


def _layout(data):
    # The measures of card/Card.hx: the film cannot report them in time, and the mod needs them
    # to keep clicks from the client.
    if data['tiles'] is None:
        strip, values = 230, 176 + 16 * len(data['note'])
    else:
        strip = 74 + 48 * len(data['tiles'])
        warn = data['warn']
        values = 236 + (38 + 16 * len(warn) if warn else 0) + 16 * len(data['note'])
    y, bottom = 74, 50
    for block in data['help']:
        bottom = y + 3 + 17 * (len(block) - 1) + 12
        y += 17 * len(block) + 14
    return strip + 110, [values + _HANDLE, 256 + _HANDLE, bottom + _HANDLE]


def _decimal(value, texts):
    return (u'%.1f' % value).replace(u'.', texts['point'])


def advice_message(lang, name, kinds, sample, rows, scarce):
    texts = _TEXTS[lang]
    # The client shows the message as HTML.
    name = name.replace(u'&', u'&amp;').replace(u'<', u'&lt;').replace(u'>', u'&gt;')
    lines = [texts['title'].format(name, sample)]
    for (label, _), (_, count, suggestion, average, top, empty) in zip(_labels(kinds), rows):
        lines.append(texts['row'].format(label, count, suggestion, _decimal(average, texts),
                                         PERCENTILE, top, empty))
    if scarce:
        lines.append(texts['scarce'])
    return u'<br>'.join(lines)


def garage_scene(lang, name, kinds, counts, sample, rows, scarce, needed, capacity, folder):
    texts = _TEXTS[lang]
    labels = _labels(kinds)
    data = {
        'title': _printable(name),
        'clearLabel': texts['transparency'], 'steps': [texts['pct'].format(s) for s in CLEAR_STEPS],
        'designLabel': texts['design'], 'themes': [texts['modern'], texts['classic']],
        'sizeLabel': texts['history'], 'sizes': list(HISTORY_STEPS),
        'reset': texts['reset'], 'resetAsk': texts['resetAsk'], 'yes': texts['yes'],
        'no': texts['no'],
        'help': [block.split(u'|') for block in texts['help'].format(needed).split(u'||')]
                + [[texts['backup']] + _wrap(texts['stored'], _HELP) + _wrap_path(_printable(folder))],
    }
    if rows is None:
        data.update(
            tiles=None, badge=None, pill=texts['progress'].format(sample, needed),
            warnTitle=texts['none'], short=texts['shortNone'],
            warn=[texts['missing'].format(sample, needed, needed - sample)],
            count=texts['count'].format(sample, needed), fill=min(float(sample) / needed, 1.0),
            loadedLabel=texts['loaded'], note=_wrap(texts['counted']),
            loaded=u' · '.join(u'%s %d' % (label, count) for (label, _), count in zip(labels, counts)))
        data['strip'], data['heights'] = _layout(data)
        return data
    tiles, need = [], []
    for (label, short), (_, count, suggestion, average, top, empty) in zip(labels, rows):
        change = suggestion - count
        tone = 0 if abs(change) < HINT_THRESHOLD else 1 if change > 0 else -1
        tiles.append([label, short, u'%d' % abs(change) if tone else u'%+d' % change if change
                      else u'±0', tone, u'%d' % suggestion, texts['now'].format(count)])
        need.append([texts['average'].format(_decimal(average, texts)),
                     texts['top'].format(PERCENTILE, top), texts['empty'].format(empty)])
    changes = sum(1 for tile in tiles if tile[3])
    data.update(
        tiles=tiles, label=texts['suggestion'], needLabel=texts['need'], need=need,
        badge=[u'!', 'red'] if scarce else [u'%d' % changes, 'gold'] if changes else [u'', 'green'],
        pill=texts['battles'].format(sample),
        warnTitle=texts['tight'],
        warn=_wrap(texts['short'].format(sum(row[4] for row in rows), capacity)) if scarce else [],
        note=_wrap(texts['from'].format(sample)
                   + (u'' if scarce else u' ' + texts['covers'].format(capacity))))
    data['strip'], data['heights'] = _layout(data)
    return data
