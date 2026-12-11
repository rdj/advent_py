#!/usr/bin/env -S uv run --script

from pathlib import Path
from collections import Counter
import re


MultiLineExample = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

ExamplesPart1 = (
    (MultiLineExample, 3545),
)

ExamplesPart2 = (
    (MultiLineExample, 40),
)


def part1(s):
    # Part 2 seems likely to be something crazy I can't predict, so
    # just braindead part 1.
    prog = re.sub(r"(\bif\b.*)", r"\1 else acc", s)
    locals = {"acc": 2026}
    exec(prog, locals=locals)
    return locals["acc"]


# Here we "merge" a list of interval counts so that the resulting list
# reflects the sums of any overlapping parts.
#
# For example, given these intervals: 
#
#     [(None, 0, 1), (-5, 7, 5), (5, None, 2), (3, 8, 1)]
#
# It's easy to see how the four intervals overlap on a number line:
#
#          -9876543210123456789
#       <------------------------------->
#       11111111111111
#               5555555555555
#                         222222222222222
#                       111111
#       <===============================>
#       111111116666665566888322222222222
#
# And how our "merged" set in this case has more intervals than before:
# 
#   [(None, -6, 1), (-5, 0, 6), (1, 2, 5), (3, 4, 6), (5, 7, 8), (8, 8, 3), (9, None, 2)]
#
def merge_interval_counts(intervals):
    boundaries = Counter()
    initial = 0

    for a, b, count in intervals:
        if a is None:
            initial += count
        else:
            boundaries[a] += count

        if b is not None:
            boundaries[b + 1] -= count

    merged = []
    start = None
    current = initial
    for point, delta in sorted(boundaries.items()):
        if delta == 0: # merge intervals with same value
            continue 
        if current: # omit intervals with 0 count
            merged.append((start, point - 1, current))
        current += delta
        start = point

    if current:
        merged.append((start, None, current))

    return merged


def ltsplit(intervals, ref):
    lt = []
    gte = []

    for interval in intervals:
        lo, hi, n = interval
        if hi is not None and hi < ref:
            lt.append(interval)
        elif lo is not None and lo >= ref:
            gte.append(interval)
        else:
            lt.append((lo, ref - 1, n))
            gte.append((ref, hi, n))

    return lt, gte


def gtsplit(intervals, ref):
    return reversed(ltsplit(intervals, ref + 1))


def addop(intervals, c):
    return [
        (
            lo + c if lo is not None else None,
            hi + c if hi is not None else None,
            n
        )
        for lo, hi, n in intervals
    ]


def subop(intervals, c):
    return [
        (
            c - hi if hi is not None else None,
            c - lo if lo is not None else None,
            n
        )
        for lo, hi, n in reversed(intervals)
    ]
    

# Modeling data as tuples: (lo, hi, count)
#
# Finite endpoints are inclusive. None for unbounded.
#
# The count is the number of distinct starting integers that reach
# each individual value in the interval.
#
# We begin with (None, None, 1) to represent the identity function
# where each integer in the output has one corresponding input --
# itself.
#
# There are two simple transformations:
#
# - For acc = acc + c, each interval yields (lo + c, hi + c, count)
#
# - For acc = c - acc, each interval yields (c - hi, c - lo, count)
#
# Conditionals split the intervals on the pivot value, then apply the
# transformation to only the matching intervals.
#
# After a conditional transformation, the resulting intervals may
# overlap or have gaps.
#
# Intervals are "merged" so that where they overlap their counts are
# summed. Gaps indicate regions where the count is effectively 0.
#
# Once all the steps have been applied, the answer is the count of the
# interval containing the target value.
def part2(s, target=2026):
    intervals = [(None, None, 1)]

    for line in s.splitlines():
        body, _, cond = line.partition(" if ")
        left, op, right = body.split()[2:]

        update = intervals
        ignore = []

        if cond:
            cmp, ref = cond.split()[1:]
            ref = int(ref)

            if cmp == "<":
                update, ignore = ltsplit(intervals, ref)
            else:
                update, ignore = gtsplit(intervals, ref)

        if op == "+":
            update = addop(update, int(right))
        else:
            update = subop(update, int(left))

        intervals = merge_interval_counts(update + ignore)

    for lo, hi, c in intervals:
        if (lo is None or lo <= target) and (hi is None or hi >= target):
            return c

    return 0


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

    print("Part 1 (74046096)")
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

    print("Part 2 (211809317128816)")
    before = time.perf_counter_ns()
    result = part2(real_input())
    elapsed = time.perf_counter_ns() - before
    print(f"{result} ({elapsed//1_000_000} ms)")


if __name__ == "__main__":
    # import cProfile
    # cProfile.run('part2(real_input())', sort="cumulative")
    run_all()
