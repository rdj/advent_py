#!/usr/bin/env -S uv run --script

from pathlib import Path
from itertools import chain
from collections import deque
import networkx as nx


MultiLineExample = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

ExamplesPart1 = (
    (MultiLineExample, 19472200),
)


def addpt(a, b):
    x0, y0 = a
    x1, y1 = b
    return (x0 + x1, y0 + y1)


DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def doorpair(a, b):
    return min(a, b) + max(a, b)


class ProblemSpec:
    def __init__(self, s):
        self.recursives = recursives = {}
        self.mundanes = mundanes = {}
        
        for section in s.split("\n\n\n"):
            title, rs, ms = section.split("\n\n")
            name = title[-3]
            recursives[name] = [list(line) for line in rs.splitlines()]
            mundanes[name] = [list(line) for line in ms.splitlines()]
    
        assert "T" in mundanes
        assert "T" in recursives
    
        self.dim = dim = len(mundanes["T"])
        assert 1 == dim % 2
    
        for g in chain(mundanes.values(), recursives.values()):
          assert len(g) == dim
          assert len(g[0]) == dim
    
        last = dim - 1
        mid = last // 2
        self.doors = {
            "W": (0, mid),
            "N": (mid, 0),
            "S": (mid, last),
            "E": (last, mid),
        }
    
        for k, g in mundanes.items():
          for y in range(dim):
              for x in range(dim):
                  if not x in (0, last) and not y in (0, last):
                      continue
                  if (x, y) in self.doors.values():
                      assert g[y][x] == '.'
                  else:
                      assert g[y][x] == '#'
    
        # Established for all room definitions:
        #  - Same dimensions across rooms
        #  - Square
        #  - Odd size
        #
        # Established for mundane rooms:
        #  - Single door in the middle of each side
        #
        # If the real input follows the pattern of the example, the
        # fixed door locations will hold for the recursive rooms as
        # well. See scratch.txt for some of my exploration.


        # Base graph is a networkx graph with a node for each
        # connection between subrooms in a recursive room definition.
        #
        # The whole approach here is to reduce each room to a series
        # of weights, bottom-up, and then the top-level can be solved
        # at native size (19x19) instead of the unhinged recursive
        # expansion size.
        #
        # The simplicity of the connections made me think I was also
        # going to have to do some kind of node collapse graph
        # simplification, but that did not prove necessary.

        G = nx.Graph()
        for y0 in range(self.dim):
            for x0 in range(self.dim):
                if x0 + 1 < dim:
                    G.add_edge((x0, y0, "E"), (x0 + 1, y0, "W"), weight=1)
                if y0 + 1 < dim:
                    G.add_edge((x0, y0, "S"), (x0, y0 + 1, "N"), weight=1)
        self.base_graph = G


    def initial_weights(self):
        weights = {}
        for k, room in self.mundanes.items():
            weights[k] = compute_initial_weights(room, self.doors)
        
        return weights


    def next_weights(self, old_weights):
        new_weights = {}

        for k, room in self.recursives.items():
            new_weights[k] = self.compute_next_weights(room, old_weights)

        return new_weights


    def build_graph(self, room, weights):
        G = self.base_graph.copy()
        for y in range(self.dim):
            for x in range(self.dim):
                k = room[y][x]
                for (a, b), n in weights[k].items():
                    G.add_edge((x, y, a), (x, y, b), weight=n)
        return G


    def compute_next_weights(self, room, old_weights):
        G = self.build_graph(room, old_weights)

        # I should probably have some asserts here to validate my
        # observation from the example that the recursive room
        # definitions continue to only have one valid door per side.

        new_weights = {}
        queue = list(self.doors.items())
        while queue:
            ok, (ox, oy) = queue.pop()
            dist, _ = nx.single_source_dijkstra(G, (ox, oy, ok))
            for gk, (gx, gy) in queue:
                node = (gx, gy, gk)
                if node in dist:
                    new_weights[doorpair(ok, gk)] = dist[node]
        
        return new_weights


def compute_initial_weights(room, doors):
    weights = {}

    queue = list(doors.items())
    while queue:
        ok, o = queue.pop()
        dist = distances(room, o)
        for gk, g in queue:
            if g in dist:
                weights[doorpair(ok, gk)] = dist[g]

    return weights


def distances(room, origin):
    dim = len(room)
    dist = {origin: 0}
    queue = deque([origin])
    while queue:
        p = queue.popleft()
        for d in DIRS:
            n = addpt(p, d)
            x, y = n
            if not (0 <= x < dim and 0 <= y < dim):
                continue
            if room[y][x] != "#" and n not in dist:
                dist[n] = dist[p] + 1
                queue.append(n)
    return dist


def parse(s):
    return ProblemSpec(s)


def part1(s):
    spec = parse(s)
    weights = spec.initial_weights()
    for _ in range(9):
        weights = spec.next_weights(weights)
    return weights["T"]["EW"]


def part2(s):
    return "TODO"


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

    print("Part 1 (924438877889258)")
    before = time.perf_counter_ns()
    result = part1(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")
    print()


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
