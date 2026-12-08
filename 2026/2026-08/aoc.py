#!/usr/bin/env -S uv run --script

from pathlib import Path
from math import isqrt


MultiLineExample = """\
Seed: abcde
Password start: 60
Password length: 8
"""

ExamplesPart1 = (
    (MultiLineExample, "dceacbed"),
)

ExamplesPart2 = (
    (MultiLineExample, "edebcaac"),
)



# Triangular Numbers: https://oeis.org/A000217
def triangular(k):
    return k * (k + 1) // 2


# n = x * (x + 1) / 2
# 2*n = x^2 + x
# 0 = x^2 + x - 2*n
# [Quadratic formula:]
# x = (-b ± sqrt(b^2 - 4*a*c)) / (2*a)
#     where a = 1, b = 1, c = -2*n
# x = (-1 ± sqrt(1 - 4*1*(-2*n))) / 2
# [For positive n, only the positive root is relevant.]
# x = (-1 + sqrt(1 + 8*n)) / 2
# x = (sqrt(8*n + 1) - 1) / 2
def triangular_bounds(n):
    lo = (isqrt(8 * n + 1) - 1) // 2
    hi = lo if triangular(lo) == n else lo + 1

    return (lo, triangular(lo)), (hi, triangular(hi))


def triangular_floor(n):
    lo, hi = triangular_bounds(n)
    return lo


def triangular_ceil(n):
    lo, hi = triangular_bounds(n)
    return hi


def parse(s):
    vals = (line.split()[-1] for line in s.splitlines())
    seed, start, length = vals
    return seed, int(start), int(length)


def part1(s):
    return extract(*parse(s))


def extract(seed, start, length):
    # Ugh there's probably some kind of closed-form thing here but
    # because of the reversing thing, I'm just going to try sparse
    # memoization first. I sure hope all this work pays off in part 2
    # lol. [EDIT: Oh, good, I guessed correctly.]

    mem = {}
    for i, c in enumerate(seed):
        mem[i] = c

    def charat(n):
        # Note, the math formulas are 1-indexed, which adds a lot of random +1/-1
        if n not in mem:
            after_seed = n - len(seed)
            step, _ = triangular_ceil(after_seed+1)
            if step == 1:
                step_first_index = 0
            else:
                step_first_index = triangular(step - 1)
            index_within_step = after_seed - step_first_index
            index_within_mirror = step - index_within_step - 1
            index = (step - 1) + index_within_mirror
            # print(f"{n=} {after_seed=} {step=} {step_first_index=} {index_within_step=} {index_within_mirror=} {index=}")
            mem[n] = charat(index)
        return mem[n]

    start -= 1 # god the one-indexing
    return "".join(charat(n) for n in range(start, start + length))


def part2(s):
    seed, start, length = parse(s)
    start += 100000000000000
    return extract(seed, start, length)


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

    print("Part 1 (sdpbwhcbpghcssbw)")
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

    print("Part 2 (dppcsdpghwbsdpgc)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
