"""Solutions for 05_sorting_and_lambdas.py (one good way, not the only way)."""
def sort_by_last_letter(words):
    return sorted(words, key=lambda word: word[-1])


def oldest_person(people):
    return max(people, key=lambda person: person["age"])["name"]


def leaderboard(scores):
    return sorted(scores, key=lambda name: (-scores[name], name))


def top_k_words(words, k):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda word: (-counts[word], word))[:k]


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
