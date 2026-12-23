"""Solutions for 04_strings_and_slicing.py (one good way, not the only way)."""
def is_palindrome(s):
    cleaned = [char.lower() for char in s if char.isalnum()]
    return cleaned == cleaned[::-1]


def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])


def rotate_right(items, k):
    if not items:
        return []
    split = len(items) - k % len(items)
    return items[split:] + items[:split]


def chunk(items, size):
    # slicing past the end is safe, it just stops
    return [items[i:i + size] for i in range(0, len(items), size)]


def compress(s):
    pieces = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1  # j walks to the end of this run
        count = j - i
        pieces.append(s[i] if count == 1 else f"{s[i]}{count}")
        i = j
    return "".join(pieces)
