#!/usr/bin/env -S uv run --script

from pathlib import Path
from collections import defaultdict
from math import sqrt


MultiLineExample = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

ExamplesPart1 = (
    (MultiLineExample, "6"),
)

ExamplesPart2 = (
    (MultiLineExample, (12, 22)),
)


def parse(s):
    g = defaultdict(set)
    for line in s.splitlines():
        a, rest = line.split("-")
        rest = rest.split(",")
        for b in rest:
            g[a].add(b)
            g[b].add(a)
    return g


def classes(g):
    ords = defaultdict(set)
    for a, neigh in g.items():
        ords[len(neigh)].add(a)
    assert(len(ords) == 3)

    corners = ords[2]
    edges = ords[3]
    insides = ords[4]

    assert(len(corners) == 4)
    assert((len(edges)//4 + 2)**2 == len(g))

    return corners, edges, insides

def find_middle(g):
    corners, edges, insides = classes(g)

    dists = { c: 0 for c in corners | edges }
    q = list(edges)
    d = 0
    while q:
        for a in q:
            dists[a] = d

        pq, q = q, []
        for a in pq:
            for b in g[a]:
                if b not in dists:
                    q.append(b)

        d += 1

    return max(dists, key=dists.get)


def part1(s):
    g = parse(s)
    return find_middle(g)


def build_grid(g):
    corners, edges, insides = classes(g)
    dim = int(sqrt(len(g)))
    grid = [[""] * dim for _ in range(dim)]

    placed = set()

    c = list(corners)[0]
    grid[0][0] = c
    placed.add(c)

    a = list(g[c])[0]
    grid[0][1] = a
    placed.add(a)
    
    def get(i, j):
        if i < 0 or i >= dim:
            return ""
        if j < 0 or j >= dim:
            return ""
        return grid[i][j]

    def neighbors(i, j):
        neighs = []
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            n = get(i+di, j+dj)
            if n:
                neighs.append(n)
        return neighs

    def corner(i, j):
        return ( i == 0 or i == dim - 1 ) and ( j == 0 or j == dim - 1 )

    def edge(i, j):
        return i == 0 or i == dim - 1 or j == 0 or j == dim - 1

    for i in range(dim):
        for j in range(dim):
            if grid[i][j]:
                continue

            neighs = neighbors(i, j)

            if corner(i, j):
                candidates = set(corners)
            elif edge(i, j):
                candidates = set(edges)
            else:
                candidates = set(insides)

            for n in neighs:
                candidates &= g[n]
            candidates -= placed
            assert(len(candidates) == 1)

            c = list(candidates)[0]
            grid[i][j] = c
            placed.add(c)

    return grid


def resolve_coords(coords, targets, dim):

    def rot(coord):
        x,y = coord
        return dim - y - 1, x
    
    def flip(coord):
        x,y = coord
        return y,x

    xforms = [
        lambda c: c,
        lambda c: rot(c),
        lambda c: rot(rot(c)),
        lambda c: rot(rot(rot(c))),
        lambda c: flip(c),
        lambda c: rot(flip(c)),
        lambda c: rot(rot(flip(c))),
        lambda c: rot(rot(rot(flip(c)))),
    ]

    #print(f"{coords=}")
    #print(f"{targets=}")

    want = list(set(coords.keys()) - set(targets.keys()))[0]

    for xform in xforms:
        xcoords = {k: xform(c) for k, c in coords.items()}
        #print(f"{xcoords=}")
        gt_deltas = { k: complex(*targets[k]) - complex(*xcoords[k]) for k in targets.keys() }
        #print(gt_deltas)
        first, *rest = gt_deltas.values()
        print(first, rest)
        if all( first == d for d in rest ):
            return complex(*xform(coords[want])) + first

    return 0, 0


def part2(s, example=False):
    grid = build_grid(parse(s))
    dim = len(grid)

    nodes_of_interest = ["1", "2", "3"]
    if example:
        nodes_of_interest.append("7")
        target_coords = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    else:
        nodes_of_interest.append("2026")
        target_coords = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    
    coords = {}

    for i in range(dim):
        for j in range(dim):
            a = grid[i][j]
            if a in nodes_of_interest:
                coords[a] = (i, j)

    return resolve_coords(coords, target_coords, dim)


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

    print("Part 1 (1327)")
    before = time.perf_counter_ns()
    result = part1(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")
    print()

    for i, (a, b) in enumerate(ExamplesPart2):
        c = part2(a, example=True)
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
