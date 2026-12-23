"""Solutions for 14_recursion.py (one good way, not the only way)."""
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def reverse_string(s):
    if s == "":
        return ""
    return reverse_string(s[1:]) + s[0]


def power(base, exponent):
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base


def count_items(items):
    count = 0
    for item in items:
        if isinstance(item, list):
            count += count_items(item)
        else:
            count += 1
    return count


def binary_strings(n):
    if n == 0:
        return [""]
    shorter = binary_strings(n - 1)
    return ["0" + s for s in shorter] + ["1" + s for s in shorter]
