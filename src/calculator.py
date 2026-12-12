import math

# No client calls in this file: it also runs without the game.

PERCENTILE = 90
# A kind shot empty needed more than was counted.
EMPTY_FACTOR = 1.25
HINT_THRESHOLD = 3
# Below that a suggestion still changes with nearly every battle.
HINT_BATTLES = 20


def is_empty(loaded, fired):
    return 0 < loaded <= fired


def demand(loaded, fired):
    return int(math.ceil(loaded * EMPTY_FACTOR)) if is_empty(loaded, fired) else fired


def percentile(values):
    """The value at place ceil(PERCENTILE % of n) of the sorted values."""
    return sorted(values)[(PERCENTILE * len(values) + 99) // 100 - 1]


def split(total, weights):
    whole = sum(weights)
    shares = [total * weight // whole for weight in weights]
    # sorted() is stable: equal remainders go to the earlier weight.
    by_remainder = sorted(range(len(weights)), key=lambda i: -(total * weights[i] % whole))
    for i in by_remainder[:total - sum(shares)]:
        shares[i] += 1
    return shares


def advise(battles, loadout, capacity, min_battles, history_size):
    kinds = [kind for kind, count in loadout]
    # Battles with another gun's kinds stay in the history but out of this sample.
    sample = [dict((row[0], row[1:]) for row in battle) for battle in battles]
    sample = [battle for battle in sample if set(battle) == set(kinds)][-history_size:]
    if len(sample) < min_battles:
        return len(sample), None, False
    demands = [[demand(*battle[kind]) for battle in sample] for kind in kinds]
    sums = [sum(values) for values in demands]
    tops = [percentile(values) for values in demands]
    scarce = sum(tops) > capacity
    if scarce:
        suggestion = split(capacity, tops)
    else:
        rest = capacity - sum(tops)
        if any(sums):
            # Sums instead of averages: the same proportions, and split() needs whole weights.
            extra = split(rest, sums)
        else:
            # split() cannot share by weights that are all zero.
            counts = [count for kind, count in loadout]
            extra = [rest if i == counts.index(max(counts)) else 0 for i in range(len(kinds))]
        suggestion = [top + more for top, more in zip(tops, extra)]
    return len(sample), [
        (kind, count, suggestion[i], sums[i] / float(len(sample)), tops[i],
         sum(is_empty(*battle[kind]) for battle in sample))
        for i, (kind, count) in enumerate(loadout)], scarce


def worth_hint(rows):
    return any(abs(row[2] - row[1]) >= HINT_THRESHOLD for row in rows)
