"""64-Maze Blitz: fastest exact shortest-path solver.

Bitset BFS: the whole frontier expands with a few big-int shifts per
level. Reads T mazes from stdin (or /input/*.in when present) and
writes the minimum 4-directional steps from S to E per maze, or -1.
"""
import sys
import os
import glob

_TRANS = str.maketrans({".": "1", "#": "0", "S": "1", "E": "1"})
_MASK_CACHE = {}


def _masks(R, C):
    key = (R, C)
    hit = _MASK_CACHE.get(key)
    if hit is None:
        row_mask = (1 << C) - 1
        not_first = 0
        not_last = 0
        for r in range(R):
            not_first |= (row_mask ^ 1) << (r * C)
            not_last |= (row_mask ^ (1 << (C - 1))) << (r * C)
        hit = (not_first, not_last)
        _MASK_CACHE[key] = hit
    return hit


def solve_one(rows, R, C):
    open_bits = 0
    start = goal = -1
    for r, row in enumerate(rows):
        open_bits |= int(row.translate(_TRANS)[::-1], 2) << (r * C)
        if start < 0 and "S" in row:
            start = r * C + row.index("S")
        if goal < 0 and "E" in row:
            goal = r * C + row.index("E")
    if start < 0 or goal < 0:
        return -1
    goal_bit = 1 << goal
    frontier = 1 << start
    visited = frontier
    not_first, not_last = _masks(R, C)
    depth = 0
    while frontier:
        if frontier & goal_bit:
            return depth
        nxt = (((frontier & not_first) >> 1) | ((frontier & not_last) << 1)
               | (frontier >> C) | (frontier << C))
        nxt &= open_bits & ~visited
        visited |= nxt
        frontier = nxt
        depth += 1
    return -1


def solve_text(data: bytes) -> str:
    lines = data.decode().splitlines()
    if not lines:
        return ""
    t = int(lines[0].split()[0])
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        r, c = map(int, lines[idx].split()[:2])
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        out.append(str(solve_one(rows, r, c)))
    return "\n".join(out) + "\n"


def main() -> None:
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, "rb") as f:
                result = solve_text(f.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open(os.path.join("/output", name), "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
