#!/usr/bin/env python3
"""Exact 0/1 knapsack solver (make.fun "0/1 Knapsack Blitz").

Reads a batch of cases from /input/<id>.in and writes one answer per case
(the maximum total value with total weight <= W) to /output/<id>.out.

Per case the cheapest exact method is picked:
  * every usable item fits          -> sum of values
  * few usable items                -> meet in the middle
  * otherwise                       -> DP over capacities or DP over values,
                                       whichever has the smaller n * range.
Standard library only. Deterministic.
"""

import os
import sys
from bisect import bisect_right

INF = 1 << 62


def solve_case(items, W):
    """items: list of (weight, value) already filtered to weight <= W, value > 0."""
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    if n == 1:
        return items[0][1]
    # Meet in the middle for small n unless a DP is clearly cheaper.
    if n <= 30 and n * W > 200000 and n * total_v > 200000:
        return mitm(items, W)
    if n * W <= n * total_v:
        return dp_capacity(items, W)
    return dp_value(items, W, total_v)


def dp_capacity(items, W):
    # dp[c] = best value with total weight <= c. The full range is updated
    # for every item: cells past the processed total weight still carry the
    # best-so-far value, so truncating the range would lose answers. The
    # inner update is a comprehension over zip (both sides are copies of the
    # old row) so the per-cell work runs at C speed.
    dp = [0] * (W + 1)
    for wi, vi in items:
        shifted = [x + vi for x in dp[:W + 1 - wi]]
        dp[wi:] = [a if a >= b else b for a, b in zip(dp[wi:], shifted)]
    return dp[W]


def dp_value(items, W, total_v):
    # dp[v] = smallest total weight achieving exactly value v (INF if none).
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    reach = 0
    for wi, vi in items:
        hi = reach + vi
        shifted = [x + wi for x in dp[:reach + 1]]
        dp[vi:hi + 1] = [a if a <= b else b
                         for a, b in zip(dp[vi:hi + 1], shifted)]
        reach = hi
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _subsets(items, W):
    # Enumerate subsets, dropping any that already exceed W (they can never
    # be part of a feasible answer).
    subs = [(0, 0)]
    for w, v in items:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    return subs


def mitm(items, W):
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    # Prune right to its Pareto frontier: increasing weight, increasing value.
    right.sort()
    frontier_w = []
    frontier_v = []
    best_v = -1
    for w, v in right:
        if v > best_v:
            frontier_w.append(w)
            frontier_v.append(v)
            best_v = v
    ans = 0
    for w, v in left:
        i = bisect_right(frontier_w, W - w) - 1
        if i >= 0:
            cand = v + frontier_v[i]
            if cand > ans:
                ans = cand
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        N = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        append = items.append
        for _ in range(N):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                append((w, v))
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out_lines))
        if out_lines:
            f.write("\n")


if __name__ == "__main__":
    sys.exit(main())
