#!/usr/bin/env -S uv run --script

from pathlib import Path
from collections import Counter


ExamplesPart1 = (
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
)

ExamplesPart2 = (
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
)


WAYPOINTS = "roygbv"


def froto(a, b):
    i = WAYPOINTS.index(a)
    j = WAYPOINTS.index(b)
    if j - i == 0:
        return len(WAYPOINTS)
    return (j - i) % len(WAYPOINTS)


def part1(s):
    c = "r"
    t = 0
    for n in s.strip():
        t += froto(c, n)
        c = n
    return t


def part2(s):
    counter = Counter(s.strip())
    points = [WAYPOINTS[0]] + list(reversed(WAYPOINTS[1:]))
    parts = []
    for p in points:
        parts.append(p * counter[p])
    return part1("".join(parts))    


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

    print("Part 1 (3645)")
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

    print("Part 2 (5887)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
