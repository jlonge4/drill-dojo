"""
21 - HEAPS (PRIORITY QUEUES)

A heap always gives you the SMALLEST item fast.

    import heapq
    heap = []
    heapq.heappush(heap, 5)      O(log n)
    heapq.heappop(heap)          O(log n), removes the smallest
    heap[0]                      O(1), peek at the smallest
    heapq.heapify(items)         O(n), turn a list into a heap

It's still a plain list, and only heap[0] is guaranteed to be in place.
For the LARGEST first, push negatives. Tuples compare by their first item, so
push (priority, thing).

Good for "top k" and "keep grabbing the smallest" problems.
"""
import heapq

from checker import check, summary, t


def heap_sort(nums):
    """Return the numbers sorted, using a heap instead of sorted().

    [3, 1, 2] -> [1, 2, 3]
    """
    # YOUR CODE HERE
    pass


def kth_largest(nums, k):
    """Return the kth largest number. Try keeping a heap of only k items.

    [3, 2, 1, 5, 6, 4], 2 -> 5
    """
    # YOUR CODE HERE
    pass


def last_stone(stones):
    """Smash the two heaviest stones together. If equal, both are destroyed.
    Otherwise the difference goes back in. Repeat until at most one is left.
    Return its weight, or 0.

    [2, 7, 4, 1, 8, 1] -> 1
    """
    # YOUR CODE HERE
    pass


def run_tasks(tasks):
    """tasks is a list of (priority, name). Return names in the order they
    run: lowest priority number first, ties alphabetical.

    [(2, "eat"), (1, "wake up")] -> ["wake up", "eat"]
    """
    # YOUR CODE HERE
    pass


def cheapest_route(graph, start, end):
    """Dijkstra's algorithm! graph[node] is a list of (neighbor, cost).
    Return the lowest total cost from start to end, or -1.

    Hint: it's BFS with a heap of (cost so far, node) instead of a queue.
    Here you mark a node visited when you POP it.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    roads = {"a": [("b", 10), ("c", 1)], "b": [("d", 1)], "c": [("b", 2)], "d": [], "z": []}
    check(heap_sort, t([3, 1, 2], out=[1, 2, 3]), t([], out=[]), t([2, 2], out=[2, 2]))
    check(kth_largest, t([3, 2, 1, 5, 6, 4], 2, out=5), t([1], 1, out=1), t([2, 2, 1], 2, out=2))
    check(last_stone, t([2, 7, 4, 1, 8, 1], out=1), t([3, 3], out=0), t([5], out=5))
    check(run_tasks, t([(2, "eat"), (1, "wake up")], out=["wake up", "eat"]), t([(1, "b"), (1, "a")], out=["a", "b"]))
    check(cheapest_route, t(roads, "a", "d", out=4), t(roads, "a", "a", out=0), t(roads, "a", "z", out=-1))
    summary()
