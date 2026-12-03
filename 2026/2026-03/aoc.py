#!/usr/bin/env -S uv run --script

from pathlib import Path
from itertools import combinations


Part1Example1_1 = """\
#...#
.....
.....
.....
#...#
"""

Part1Example1_2 = """\
.#..#
.....
.....
.#..#
.....
"""

Part1Example1_3 = """\
.....
.....
.##..
.##..
.....
"""

Part1Example1_4 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

Part1Example2_1 = """\
#..#
.##.
.##.
#..#
"""

Part1Example2_2 = """\
#...#
.....
..#.#
.....
#.#.#
"""

Part1Example2_3 = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

Part1Example2_4 = """\
.##..
.##.#
.....
#.##.
..##.
"""

Part1Example5 = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

Part1Example30 = """\
#####
#####
#####
#####
#####
"""

ExamplesPart1 = (
    (Part1Example1_1, 1),
    (Part1Example1_2, 1),
    (Part1Example1_3, 1),
    (Part1Example1_4, 1),
    (Part1Example2_1, 2),
    (Part1Example2_2, 2),
    (Part1Example2_3, 2),
    (Part1Example2_4, 2),
    (Part1Example5, 5),
    (Part1Example30, 30),
)


Part2Example1_1 = """\
#...#
.....
.....
.....
#...#
"""

Part2Example1_2 = """\
.#...
....#
.....
#....
...#.
"""

Part2Example1_3 = """\
..#..
.....
#...#
.....
..#..
"""

Part2Example1_4 = """\
....#..
.......
#......
.......
......#
.......
..#....
"""

Part2Example6_1 = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

Part2Example6_2 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

Part2Example5 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

Part2Example196 = """\
#######
#######
#######
#######
#######
#######
#######
"""


ExamplesPart2 = (
  (Part2Example1_1, 1),
  (Part2Example1_2, 1),
  (Part2Example1_3, 1),
  (Part2Example1_4, 1),
  (Part2Example6_1, 6),
  (Part2Example6_2, 6),
  (Part2Example5, 5),
  (Part2Example196, 196),
)


def parse(s):
    return s.splitlines()


def part1(s):
    g = parse(s)
    w = len(g[0])
    h = len(g)

    n = 0

    for y1 in range(h):
        for x1 in range(w):
            if g[y1][x1] == "#":
                for x2 in range(x1+1, w):
                    d = x2 - x1
                    y2 = y1 + d
                    if y2 < h and g[y2][x1] == "#"  and g[y1][x2] == "#" and g[y2][x2] == "#":
                        n += 1
    return n


def parse2(s):
    pts = set()
    g = parse(s)
    w = len(g[0])
    h = len(g)
    for y in range(h):
        for x in range(w):
            if g[y][x] == "#":
                pts.add((x, y))

    return pts, w, h


def part2(s):
    pts, w, h = parse2(s)
    n = 0
    
    for a, b in combinations(pts, 2):
        if b < a:
            a, b = b, a

        x1, y1 = a
        x2, y2 = b

        dx = x2 - x1
        dy = y2 - y1
        
        c = (x1 - dy, y1 + dx)
        if c not in pts: continue

        d = (c[0] + dx, c[1] + dy)
        if d not in pts: continue

        n += 1

    return n // 2 # uh there should be a better way to avoid double counting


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

    print("Part 1 (277)")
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

    print("Part 2 ()")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
