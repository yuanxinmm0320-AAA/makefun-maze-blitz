"""64-Maze Blitz: fastest exact shortest-path solver.

Reads T mazes from stdin (or /input/*.in when present) and writes the
minimum 4-directional steps from S to E per maze, or -1.
"""
import sys
import os
import glob


def solve_one(rows, R, C):
    grid = b"".join(rows)
    start = grid.find(b"S")
    goal = grid.find(b"E")
    if start < 0 or goal < 0:
        return -1
    # Bidirectional BFS: expand the smaller frontier one level at a time.
    dist_a = [-1] * (R * C)
    dist_b = [-1] * (R * C)
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    wall = 35  # '#'
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            for cur in front_a:
                r, c = divmod(cur, C)
                for nb in (cur - 1 if c else -1, cur + 1 if c + 1 < C else -1,
                           cur - C if r else -1, cur + C if r + 1 < R else -1):
                    if nb >= 0 and dist_a[nb] < 0 and grid[nb] != wall:
                        if dist_b[nb] >= 0:
                            return depth_a + dist_b[nb]
                        dist_a[nb] = depth_a
                        nxt.append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            for cur in front_b:
                r, c = divmod(cur, C)
                for nb in (cur - 1 if c else -1, cur + 1 if c + 1 < C else -1,
                           cur - C if r else -1, cur + C if r + 1 < R else -1):
                    if nb >= 0 and dist_b[nb] < 0 and grid[nb] != wall:
                        if dist_a[nb] >= 0:
                            return depth_b + dist_a[nb]
                        dist_b[nb] = depth_b
                        nxt.append(nb)
            front_b = nxt
    return -1


def solve_text(data: bytes) -> str:
    lines = data.splitlines()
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
