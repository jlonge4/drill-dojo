"""Solutions for 02_dictionaries.py (one good way, not the only way)."""
def count_letters(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    return counts


def word_lengths(words):
    return {word: len(word) for word in words}


def invert(d):
    return {value: key for key, value in d.items()}


def group_by_first_letter(words):
    groups = {}
    for word in words:
        # setdefault returns the existing list, or inserts [] and returns that
        groups.setdefault(word[0], []).append(word)
    return groups


def merge_totals(a, b):
    merged = dict(a)  # copy, so the caller's dict isn't changed
    for key, value in b.items():
        merged[key] = merged.get(key, 0) + value
    return merged


def most_frequent(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    # dicts keep insertion order and max keeps the first winner, so ties work
    return max(counts, key=counts.get)
