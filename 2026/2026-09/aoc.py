#!/usr/bin/env -S uv run --script

from pathlib import Path

## Things I used in previous years

# from colors import color  ## pip install py-colors

# from bitstring import Bits, BitStream
# from collections import Counter
# from collections import defaultdict
# from collections import deque
# from copy import deepcopy
# from dataclasses import dataclass, astuple, replace
# from enum import Enum, IntEnum, auto
# from fractions import Fraction
# from functools import cache, cached_property
# from functools import cmp_to_key
# from functools import lru_cache
# from functools import partial
# from functools import reduce
# from heapq import heappush, heappop
# from heapq import nlargest # works on any iterable
# from itertools import combinations
# from itertools import count
# from itertools import cycle
# from itertools import groupby
# from itertools import islice
# from itertools import pairwise
# from itertools import permutations
# from itertools import product    ## Cartesian product
# from math import log
# from math import prod
# from math import sqrt
# from more_itertools import batched
# from more_itertools import chunked
# from more_itertools import ilen
# from more_itertools import sliding_window
# from multiprocessing import Pool
# from numpy import transpose
# #from scipy.signal import convolve2d ## pypy3 unsupported
# from shapely import Polygon
# from shapely.geometry import box
# from typing import NamedTuple
# import _md5
# import cProfile
# import functools as ft
# import itertools as it
# import json
# import math
# import networkx as nx
# import numpy as np
# import operator as op
# import pygraphviz as pgv
# import re
# import regex # supports overlapped matches, recursive subpatterns (?<foo>...(?&foo)*...)
# import sympy
# import z3 # pip install z3-solver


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
    (MultiLineExample1, None),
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

    
def deduce(a):

    def get(c):
        x, y = int(c.real), int(c.imag)
        if 0 <= x < len(a[0]) and 0 <= y < len(a):
            return a[y][x]
        return None
        
    
    changes = 0
    for y in range(len(a)):
        for x in range(len(a[0])):
            c = complex(x, y)
            if get(c) != ".":
                continue
            
            open = []
            forced = []
            for d in DIRECTIONS:
                if n := get(c+d):
                    if n == "#":
                        continue
                    if n == ".":
                        open.append(d)
                    elif -d in SYMS_TO_DIRS[n]:
                        forced.append(d)
            t = None
            if len(forced) == 2:
                t = DIRS_TO_SYMS[sort_dirs(forced)]
            elif len(forced) + len(open) == 2:
                t = DIRS_TO_SYMS[sort_dirs(forced + open)]

            if t:
                a[y][x] = t
                changes += 1
                
    return changes > 0


def part1(s):
    a = parse(s)
    while deduce(a): pass
    return print_time(a)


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

    print("Part 2 ()")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
