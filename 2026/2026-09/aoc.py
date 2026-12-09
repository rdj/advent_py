#!/usr/bin/env -S uv run --script

from collections import deque
from pathlib import Path


MultiLineExample0 = """\
F-7
|#|
L-J
"""

MultiLineExample1 = """\
...#..
......
F...F.
L..7..
......
...#..
"""

MultiLineExample2 = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

ExamplesPart1 = (
    (MultiLineExample0, 50104),
    (MultiLineExample1, 290521),
    (MultiLineExample2, 1853455),
)

ExamplesPart2 = (
    (MultiLineExample1, 662985),
    (MultiLineExample2, 2663193),
)


PrintTimeByType = {
    "#": 0,
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def print_time(a):
    t = 0
    for y in range(len(a)):
        for x in range(len(a[0])):
            pos = y + 1 + 1000*x
            t += PrintTimeByType[a[y][x]] * pos
    return t


def parse(s):
    return [list(line) for line in s.splitlines()]


NORTH = complex(0, -1)
EAST = complex(1, 0)
SOUTH = complex(0, 1)
WEST = complex(-1, 0)

DIRECTIONS = (NORTH, EAST, SOUTH, WEST)

SYMS_TO_DIRS = {
    '|' : (NORTH, SOUTH),
    '-' : (EAST, WEST),
    'J' : (NORTH, WEST),
    'L' : (NORTH, EAST),
    '7' : (SOUTH, WEST),
    'F' : (EAST, SOUTH),
}

DIRS_TO_SYMS = {d: s for s, d in SYMS_TO_DIRS.items()}


def sort_dirs(dl):
    return tuple(sorted(dl, key=lambda d: DIRECTIONS.index(d)))


def part1(s):
    a = parse(s)
    deduce(a)
    return print_time(a)


def deduce(a, fully=False):

    def get(c):
        x, y = int(c.real), int(c.imag)
        if 0 <= x < len(a[0]) and 0 <= y < len(a):
            return a[y][x]
        return None

    work = deque(
        complex(x, y)
        for y, row in enumerate(a)
        for x, tile in enumerate(row)
        if tile != "#"
    )

    tile_count = len(work)
    remote_neighbor = {c: c for c in work} if fully else None
    connected = set()
    forbidden = set()

    # Part 2 requires a single loop containing every trace tile.
    # Track each path's endpoints as remote neighbors, initially
    # treating each tile as a path of length zero. Connecting two
    # paths makes their opposite endpoints remote neighbors.
    # If those endpoints are adjacent, forbid connecting them
    # unless the merged path spans the entire board.
    def connect(p, q):
        if not fully:
            return

        edge = frozenset((p, q)) # use set to match both p,q and q,p
        if edge in connected:
            return
        connected.add(edge)

        # Final connection is ok
        if remote_neighbor[p] == q:
            assert len(connected) == tile_count
            remote_neighbor.clear()
            return

        pn = remote_neighbor.pop(p)
        qn = remote_neighbor.pop(q)
        remote_neighbor[pn] = qn
        remote_neighbor[qn] = pn

        if pn - qn in DIRECTIONS:
            closing = frozenset((pn, qn))
            if closing not in connected and len(connected) < tile_count - 1:
                forbidden.add(closing)
                work.extend((pn, qn))

    while work:
        c = work.popleft()

        if (t := get(c)) != ".":
            for d in SYMS_TO_DIRS[t]:
                connect(c, c+d)
            continue

        open = []
        forced = []
        for d in DIRECTIONS:
            if n := get(c+d):
                if n == "#":
                    continue
                if n == ".":
                    if frozenset((c, c+d)) not in forbidden:
                        open.append(d)
                elif -d in SYMS_TO_DIRS[n]:
                    forced.append(d)

        connections = None
        if len(forced) == 2:
            connections = sort_dirs(forced)
        elif len(forced) + len(open) == 2:
            connections = sort_dirs(forced + open)

        if connections:
            x, y = int(c.real), int(c.imag)
            a[y][x] = DIRS_TO_SYMS[connections]
            for d in connections:
                connect(c, c+d)
            work.extend(c+d for d in open)

    assert not remote_neighbor

def part2(s):
    a = parse(s)
    deduce(a, fully=True)
    return print_time(a)


def real_input():
    return Path(__file__).resolve().with_name("input.txt").read_text()


def run_all():
    import time

    for i, (a, b) in enumerate(ExamplesPart1):
        c = part1(a)
        check = "✅️" if b == c else "⚠️"
        print(f"Example Part 1.{i} ({b})")
        print(check, c)
        print()

    print("Part 1 (8117765593)")
    before = time.perf_counter_ns()
    result = part1(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")
    print()

    for i, (a, b) in enumerate(ExamplesPart2):
        c = part2(a)
        check = "✅️" if b == c else "⚠️"
        print(f"Example Part 2.{i} ({b})")
        print(check, c)
        print()

    print("Part 2 (8827908951)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
