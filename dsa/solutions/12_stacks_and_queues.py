"""Solutions for 12_stacks_and_queues.py (one good way, not the only way)."""
from collections import deque


def valid_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in s:
        if char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            stack.append(char)
    return not stack  # anything left never got closed


def remove_adjacent_pairs(s):
    stack = []
    for char in s:
        if stack and stack[-1] == char:
            stack.pop()
        else:
            stack.append(char)
    return "".join(stack)


def eval_postfix(tokens):
    stack = []
    for token in tokens:
        if token in ("+", "-", "*"):
            b = stack.pop()  # popped first, but it's the RIGHT side
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            else:
                stack.append(a * b)
        else:
            stack.append(int(token))
    return stack[0]


def hot_potato(names, k):
    queue = deque(names)
    while len(queue) > 1:
        for _ in range(k):
            queue.append(queue.popleft())
        queue.popleft()
    return queue[0]


def days_until_warmer(temps):
    # O(n): every index is pushed once and popped at most once
    answer = [0] * len(temps)
    waiting = []
    for day, temp in enumerate(temps):
        while waiting and temp > temps[waiting[-1]]:
            earlier = waiting.pop()
            answer[earlier] = day - earlier
        waiting.append(day)
    return answer
