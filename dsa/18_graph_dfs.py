"""
18 - GRAPHS: DEPTH-FIRST SEARCH

A graph is things and the connections between them. We store it as an
adjacency list, a dict of node -> neighbors:

    graph = {"a": ["b", "c"], "b": ["d"], "c": [], "d": []}

Trees can't loop but graphs can, so keep a `visited` set:

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor)

O(nodes + edges). `graph` always has a key for every node.
"""
from checker import check, summary, t


def reachable(graph, start):
    """Return the set of all nodes you can reach from start, including start.
    There may be cycles.
    """
    # YOUR CODE HERE
    pass


def build_graph(edges):
    """Turn a list of two-way connections into an adjacency list.

    [["a", "b"], ["b", "c"]] -> {"a": ["b"], "b": ["a", "c"], "c": ["b"]}
    """
    # YOUR CODE HERE
    pass


def has_path(graph, start, end):
    """True if you can get from start to end by following the arrows."""
    # YOUR CODE HERE
    pass


def count_components(graph):
    """How many separate groups are there? Connections go both ways.

    {1: [2], 2: [1], 3: []} -> 2
    """
    # YOUR CODE HERE
    pass


def can_finish(prereqs):
    """prereqs maps each course to the courses you need first. Return True if
    you could take them all, meaning there is no cycle.

    {"b": ["a"], "a": []} -> True      {"a": ["b"], "b": ["a"]} -> False

    Hint: track two sets, "on the path I'm exploring now" and "fully done".
    Running into something on the current path means a cycle.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    g = {"a": ["b", "c"], "b": ["d"], "c": ["a"], "d": [], "e": ["a"]}
    check(reachable, t(g, "a", out={"a", "b", "c", "d"}), t(g, "d", out={"d"}))
    check(build_graph, t([["a", "b"], ["b", "c"]], out={"a": ["b"], "b": ["a", "c"], "c": ["b"]}), t([], out={}))
    check(has_path, t(g, "a", "d", out=True), t(g, "a", "e", out=False), t(g, "c", "c", out=True))
    check(count_components, t({1: [2], 2: [1], 3: []}, out=2), t({}, out=0), t({1: [2], 2: [1, 3], 3: [2]}, out=1))
    check(can_finish, t({"b": ["a"], "a": []}, out=True), t({"a": ["b"], "b": ["a"]}, out=False),
          t({"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}, out=True), t({"a": ["a"]}, out=False))
    summary()
