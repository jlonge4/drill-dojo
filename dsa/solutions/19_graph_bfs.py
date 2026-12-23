"""Solutions for 19_graph_bfs.py (one good way, not the only way)."""
from collections import deque


def bfs_order(graph, start):
    order = []
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def shortest_distance(graph, start, end):
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        node, distance = queue.popleft()
        if node == end:
            return distance
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return -1


def shortest_path(graph, start, end):
    came_from = {start: None}  # doubles as the visited set
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == end:
            path = []
            while node is not None:
                path.append(node)
                node = came_from[node]
            return path[::-1]
        for neighbor in graph[node]:
            if neighbor not in came_from:
                came_from[neighbor] = node
                queue.append(neighbor)
    return []


def friends_within(graph, person, k):
    distances = {person: 0}
    queue = deque([person])
    while queue:
        current = queue.popleft()
        if distances[current] == k:
            continue  # don't expand past k steps
        for friend in graph[current]:
            if friend not in distances:
                distances[friend] = distances[current] + 1
                queue.append(friend)
    return set(distances) - {person}
