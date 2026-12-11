#!/usr/bin/env -S uv run --script

from collections import deque
from pathlib import Path
from heapq import heappush, heappop
from math import prod


MultiLineExample = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

ExamplesPart1 = (
    (MultiLineExample, 48384),
)

ExamplesPart2 = (
    (MultiLineExample, 21*16*34),
)


def addpt(a, b):
    x0, y0 = a
    x1, y1 = b
    return (x0 + x1, y0 + y1)


DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def parse(s):
    return [
        [list(line) for line in r.splitlines()]
        for r in s.split("\n\n")
    ]


# Assuming, based on examples and my input:
#  - Solid walls at x=0, x=w-1, y=0, y=h-1 (no bounds checks)
#  - Origins all in y=1
#  - Goals all in y=h-2
#  - Turns out part 2 was different than I expected, so also assume
#    that each robot has a single shelter and the x-orderings
#    correspond
def find_stuff(g):
    origins = tuple((i, 1) for i, t in enumerate(g[1]) if t == "@")
    assert len(origins) > 0
    goals = tuple((i, len(g) - 2) for i, t in enumerate(g[-2]) if t == "S")
    assert len(goals) > 0
    assert len(origins) == len(goals)
    return origins, goals


# BFS from each goal to precompute distances for use as a
# better-than-manhattan A-star heuristic in part 2 that just so
# happens to solve part 1, too.
#
# The goals are all isolated from each other, so it can all just go in
# one simple dict. 
def distances(g, goals):
    dist = {p: 0 for p in goals}
    queue = deque(goals)
    while queue:
        p = queue.popleft()
        for d in DIRS:
            n = addpt(p, d)
            x, y = n
            if g[y][x] != "#" and n not in dist:
                dist[n] = dist[p] + 1
                queue.append(n)
    return dist


def solve1(g):
    origins, goals = find_stuff(g)
    dist = distances(g, goals)
    return sum(dist[r] for r in origins)


def part1(s):
    return prod(solve1(r) for r in parse(s))


def solve2(g):
    origins, goals = find_stuff(g)
    dist = distances(g, goals)

    # Remember, A-star heuristics are best-case underestimates for the
    # remaining cost. In this case use the precomputed actual
    # distance-to-goal for each coordinate. The furthest robot's path
    # is the best case solution.
    def h(robots):
        return max(dist[r] for r in robots)

    visited = set()
    best_known = {}

    queue = []
    heappush(queue, (h(origins), 0, origins))

    while queue:
        hcost, cost, robots = heappop(queue)

        if robots in visited:
            continue
        visited.add(robots)

        if robots == goals:
            return cost

        cost = cost + 1
        for d in DIRS:
            state = []
            for r in robots:
                rn = addpt(r, d)
                x, y = rn
                if g[y][x] == "#":
                    rn = r
                state.append(rn)
            state = tuple(state)
            if state in visited:
                continue
            if state not in best_known or cost < best_known[state]:
                best_known[state] = cost
                heappush(queue, (h(state) + cost, cost, state))
                
    raise Exception("Unsolved")



def part2(s):
    return prod(solve2(r) for r in parse(s))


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

    print("Part 1 (38849740800)")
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

    print("Part 2 (735112300)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(MultiLineExample)', sort="cumulative")
    run_all()
