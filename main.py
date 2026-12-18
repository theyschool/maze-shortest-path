"""Shortest path in one or more mazes.

Reads the only file in /input/ (<id>.in) and writes /output/<id>.out
with one line per maze: the number of 4-directional moves on a shortest
S -> E path, or -1 when E is unreachable.
"""

import os

WALL = 35  # ord('#')


def solve_maze(lines):
    # Pad the grid with walls so neighbour indices need no bounds or
    # row-wrap checks: rows are joined by a '#' separator (stride =
    # width + 1) and a full wall row is added above and below. All of
    # this is C-speed bytes joining.
    stride = len(lines[0]) + 1
    pad = b"#" * stride
    grid = bytearray(pad + b"#".join(lines) + pad)
    start = grid.find(83)   # 'S'
    target = grid.find(69)  # 'E'
    grid[start] = WALL
    grid[target] = 46       # '.' -- reached like any open cell

    # Level-by-level BFS. Visited cells are overwritten with '#' in
    # place, so the only per-neighbour test is one byte comparison --
    # no distance array, no queue object, no modulo. (Bidirectional
    # BFS was benchmarked and lost: its per-node distance bookkeeping
    # costs more in Python than the visits it saves.)
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for idx in frontier:
            nb = idx - 1
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = idx + 1
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = idx - stride
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
            nb = idx + stride
            if grid[nb] != WALL:
                grid[nb] = WALL
                append(nb)
        if target in nxt:  # C-speed scan of just this level
            return dist
        frontier = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n")
    results = []
    for chunk in data.strip(b"\n").split(b"\n\n"):
        if chunk:
            results.append(str(solve_maze(chunk.split(b"\n"))))
    os.makedirs("/output", exist_ok=True)
    stem = name.rsplit(".", 1)[0]
    with open(os.path.join("/output", stem + ".out"), "w") as fh:
        fh.write("\n".join(results) + "\n")


if __name__ == "__main__":
    main()
