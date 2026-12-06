#!/usr/bin/env -S uv run --script

from pathlib import Path
from itertools import product    ## Cartesian product


MultiLineExample = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

ExamplesPart1 = (
    (MultiLineExample, 4268),
)

ExamplesPart2 = (
    (MultiLineExample, 35332647),
)


def parse(s):
    buts = []

    for b in s.split():
        b = b[1:-1]

        if b == "bksp":
            buts.append(
                lambda before: "0" if len(before) == 1 else before[:-1]
            )

        elif b == "oct":
            buts.append(
                lambda before: f"{int(before):o}"
            )

        elif b.startswith("*"):
            buts.append(
                lambda before, n=int(b[1:]): str(n * int(before))
            )

        elif b.startswith("/"):
            buts.append(
                lambda before, n=int(b[1:]): str(int(before) // n)
            )

        elif b.isdigit():
            buts.append(
                lambda before, b=b: b if before == "0" else before + b
            )

        elif "->" in b:
            fro, to = b.split("->")
            buts.append(
                lambda before, fro=fro, to=to: before.replace(fro, to)
            )

        else:
            raise ValueError(f"Unknown button: {b!r}")

    return buts


def result(seq = [], before="0"):
    if len(seq) == 0:
        return before

    b, seq = seq[0], seq[1:]
    return result(seq, b(before))


def part1(s):
    return sum(int(n) for n in set(result(seq) for seq in product(*([parse(s)] * 3))))


def part2(s):
    buttons = parse(s)
    seen = set(["0"])
    q = [("0", b) for b in buttons]

    while q:
        before, b = q.pop()
        r = b(before)
        if len(r) > 4:
            continue
        if r in seen:
            continue
        seen.add(r)
        q += [(r, b) for b in buttons]

    return sum(int(n) for n in seen)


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

    print("Part 1 (17925)")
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

    print("Part 2 (41404222)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
