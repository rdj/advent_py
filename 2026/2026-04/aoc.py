#!/usr/bin/env -S uv run --script

from pathlib import Path


MultiLineExample = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

ExamplesPart1 = (
    (MultiLineExample, 16),
)


MultiLineExample2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

ExamplesPart2 = (
    (MultiLineExample2, 16),
)


def isgood(proglen, code):
    for i in range(proglen):
        subset = set(code[i::proglen])
        if "?" in subset:
            if len(subset) > 2:
                return False
        elif len(subset) > 1:
            return False

    return True


def shortest_proglen(code):
    for n in range(1, len(code)):
        if isgood(n, code):
            return n

    return len(code)


def part1(s):
    return sum(shortest_proglen(code) for code in s.splitlines())


def part2(s):
    return shortest_proglen("".join(s.splitlines()))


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

    print("Part 1 (7947)")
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

    print("Part 2 (1759)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
