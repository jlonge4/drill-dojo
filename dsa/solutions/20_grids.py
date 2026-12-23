"""Solutions for 20_grids.py (one good way, not the only way)."""
from collections import deque


def neighbors(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    return [(r + dr, c + dc) for dr, dc in steps
            if 0 <= r + dr < rows and 0 <= c + dc < cols]


def count_islands(grid):
    visited = set()

    def explore(r, c):
        on_board = 0 <= r < len(grid) and 0 <= c < len(grid[0])
        if not on_board or grid[r][c] == 0 or (r, c) in visited:
            return
        visited.add((r, c))
        explore(r + 1, c)
        explore(r - 1, c)
        explore(r, c + 1)
        explore(r, c - 1)

    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:
                count += 1
                explore(r, c)
    return count


def biggest_island(grid):
    visited = set()

    def size(r, c):
        on_board = 0 <= r < len(grid) and 0 <= c < len(grid[0])
        if not on_board or grid[r][c] == 0 or (r, c) in visited:
            return 0
        visited.add((r, c))
        return 1 + size(r + 1, c) + size(r - 1, c) + size(r, c + 1) + size(r, c - 1)

    return max(size(r, c) for r in range(len(grid)) for c in range(len(grid[0])))


def flood_fill(grid, r, c, color):
    old = grid[r][c]
    if old == color:
        return grid  # otherwise painted cells still look unpainted
    grid[r][c] = color
    stack = [(r, c)]
    while stack:
        r, c = stack.pop()
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == old:
                grid[nr][nc] = color
                stack.append((nr, nc))
    return grid


def maze_steps(maze):
    rows, cols = len(maze), len(maze[0])
    visited = {(0, 0)}
    queue = deque([(0, 0, 0)])
    while queue:
        r, c, steps = queue.popleft()
        if (r, c) == (rows - 1, cols - 1):
            return steps
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            on_board = 0 <= nr < rows and 0 <= nc < cols
            if on_board and maze[nr][nc] == 0 and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc, steps + 1))
    return -1
