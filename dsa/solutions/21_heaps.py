"""Solutions for 21_heaps.py (one good way, not the only way)."""
import heapq


def heap_sort(nums):
    heap = list(nums)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


def kth_largest(nums, k):
    # O(n log k). The heap holds the k biggest, so its smallest is the kth
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def last_stone(stones):
    heap = [-stone for stone in stones]  # negatives give us a max heap
    heapq.heapify(heap)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


def run_tasks(tasks):
    heap = list(tasks)
    heapq.heapify(heap)
    order = []
    while heap:
        priority, name = heapq.heappop(heap)
        order.append(name)
    return order


def cheapest_route(graph, start, end):
    heap = [(0, start)]
    visited = set()
    while heap:
        cost, node = heapq.heappop(heap)
        if node == end:
            return cost
        if node in visited:
            continue
        visited.add(node)
        for neighbor, step in graph[node]:
            if neighbor not in visited:
                heapq.heappush(heap, (cost + step, neighbor))
    return -1
