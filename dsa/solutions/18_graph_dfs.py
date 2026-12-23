"""Solutions for 18_graph_dfs.py (one good way, not the only way)."""
def reachable(graph, start):
    visited = set()

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor)

    dfs(start)
    return visited


def build_graph(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return graph


def has_path(graph, start, end):
    # iterative this time: a stack instead of recursion
    visited = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        if node == end:
            return True
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return False


def count_components(graph):
    visited = set()

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor)

    count = 0
    for node in graph:
        if node not in visited:  # a node nobody has reached is a new group
            count += 1
            dfs(node)
    return count


def can_finish(prereqs):
    visiting, done = set(), set()

    def has_cycle(course):
        if course in done:
            return False
        if course in visiting:
            return True
        visiting.add(course)
        if any(has_cycle(needed) for needed in prereqs[course]):
            return True
        visiting.remove(course)
        done.add(course)
        return False

    return not any(has_cycle(course) for course in prereqs)
