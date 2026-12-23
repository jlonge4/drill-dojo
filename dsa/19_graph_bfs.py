"""
19 - GRAPHS: BREADTH-FIRST SEARCH

BFS spreads out like a ripple: everything 1 step away, then 2 steps, and so on.
So the FIRST time it reaches a node is by a shortest path (when every step
costs the same).

    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, distance = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)          mark when ADDING, not popping
                queue.append((neighbor, distance + 1))

"Shortest" or "fewest steps" should make you think BFS.
"""
from collections import deque

from checker import check, summary, t


def bfs_order(graph, start):
    """Return nodes in the order BFS visits them. Go through neighbors in the
    order they're listed.

    {"a": ["b", "c"], "b": ["d"], "c": [], "d": []}, "a" -> ["a", "b", "c", "d"]
    """
    # YOUR CODE HERE
    pass


def shortest_distance(graph, start, end):
    """Fewest steps from start to end, or -1 if you can't get there."""
    # YOUR CODE HERE
    pass


def shortest_path(graph, start, end):
    """Return the actual shortest path as a list, or [] if there isn't one.
    Tests only have one shortest path.

    Hint: remember which node you came from, then walk backwards.
    """
    # YOUR CODE HERE
    pass


def friends_within(graph, person, k):
    """Return the set of people at most k steps away, not counting person."""
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    g = {"a": ["b", "c"], "b": ["d"], "c": ["a", "e"], "d": ["f"], "e": ["g"], "f": ["g"], "g": [], "z": []}
    check(bfs_order, t(g, "a", out=["a", "b", "c", "d", "e", "f", "g"]), t(g, "z", out=["z"]))
    check(shortest_distance, t(g, "a", "g", out=3), t(g, "a", "a", out=0), t(g, "a", "z", out=-1))
    check(shortest_path, t(g, "a", "g", out=["a", "c", "e", "g"]), t(g, "a", "a", out=["a"]), t(g, "a", "z", out=[]))
    check(friends_within, t(g, "a", 1, out={"b", "c"}), t(g, "a", 2, out={"b", "c", "d", "e"}), t(g, "a", 0, out=set()))
    summary()
