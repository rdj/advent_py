#!/usr/bin/env -S uv run --script

from enum import Enum, IntEnum, auto
from pathlib import Path
import re
import z3


MultiLineExample = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

ExamplesPart1 = (
    (MultiLineExample, (10185, 13797)),
)


Operation = Enum('Operation', ['At', 'From', 'Between'])


def parse(s):
    for line in s.splitlines():
        toks = line.split()
        k, rest = toks[0], toks[2:]
        if "at" == rest[0]:
            coord = complex(*map(int, rest[1].split(",")))
            yield k, (Operation.At, coord)
        elif "between" == rest[0]:
            yield k, (Operation.Between, rest[1], rest[-1])
        else:
            delta = complex(*map(int, rest[0].split(",")))
            yield k, (Operation.From, rest[-1], delta)


def findr(want, data, locs):
    if want in locs:
        return locs[want]

    op, *args = data[want]
    match op:
        case Operation.At:
            loc = args[0]

        case Operation.From:
            ref, delta = args
            loc = findr(ref, data, locs) + delta

        case Operation.Between:
            a, b = args
            aloc = findr(a, data, locs)
            bloc = findr(b, data, locs)
            loc = ( aloc + bloc ) / 2

    locs[want] = loc
    return loc


def find_shovel(data):
    return findr("SHOVEL", data, {})


def part1(s):
    c = find_shovel(dict(parse(s)))
    return (int(c.real), int(c.imag))


def cull(s):
    s = s.splitlines()

    want = ["X"]
    refcount = 1

    resym = re.compile(r"([A-Z]+)")

    while True:
        finder = re.compile(r"\b(" + "|".join(want) + r")\b")
        need = [_ for _ in s if re.search(finder, _)]
        want = resym.findall("\n".join(need))
        if len(want) == refcount:
            break
        refcount = len(want)

    return "\n".join(need)


def part2(s):
    # Could not get this to work with sympy/linsolve
    solver = z3.Solver()

    def coords(name):
        return z3.Real(name + "_x"), z3.Real(name + "_y")

    for name, (op, *args) in parse(s):
        x, y = coords(name)
        match op:
            case Operation.At:
                solver.add(
                    x == int(args[0].real),
                    y == int(args[0].imag)
                )
            case Operation.From:
                ref, delta = args
                rx, ry = coords(ref)
                solver.add(
                    x == rx + int(delta.real),
                    y == ry + int(delta.imag)
                )
            case Operation.Between:
                ax, ay = coords(args[0])
                bx, by = coords(args[1])
                solver.add(
                    2 * x == ax + bx,
                    2 * y == ay + by
                )

    if solver.check() != z3.sat:
        raise ValueError("Could not solve location constraints")
    model = solver.model()
    x, y = coords("X")
    return (model.eval(x).as_long(), model.eval(y).as_long())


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

    print("Part 1 ()")
    before = time.perf_counter_ns()
    result = part1(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")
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
