#!/usr/bin/env python3
"""Exact 0/1 knapsack solver (Python 3.13, stdlib only).

Reads the batch from /input/<id>.in (the only file in /input) and writes
one optimal total value per case to /output/<id>.out. stdin is closed and
stdout is not read.

Per case, the cheapest exact method is picked:
  * every usable item fits            -> sum of values
  * DP over capacities (n * W small)  -> list-comprehension DP
  * DP over values (n * totalV small) -> list-comprehension DP
  * n <= 30                           -> meet in the middle
"""

import os
from bisect import bisect_right

INF = float("inf")


def dp_capacity(items, W):
    """items: list of (weight, value); returns max value with weight <= W."""
    dp = [0] * (W + 1)
    L = W + 1
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v
                  for a, b in zip(dp[w:], dp[:L - w])]
    return dp[W]


def dp_value(items, W, total_v):
    """dp[x] = min weight achieving value x; returns max x with dp[x] <= W."""
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    L = total_v + 1
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp[:L - v])]
    best = 0
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            best = x
            break
    return best


def mitm(items, W):
    """Meet in the middle for n <= 30, with Pareto pruning."""
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        subs = [(0, 0)]
        for w, v in part:
            subs += [(sw + w, sv + v) for sw, sv in subs
                     if sw + w <= W]
        # Pareto prune: sort by weight, keep strictly increasing values.
        subs.sort()
        pruned = []
        best_v = -1
        for sw, sv in subs:
            if sv > best_v:
                pruned.append((sw, sv))
                best_v = sv
        return pruned

    L = subsets(left)
    R = subsets(right)
    r_weights = [sw for sw, _ in R]
    r_values = [sv for _, sv in R]
    best = 0
    for sw, sv in L:
        i = bisect_right(r_weights, W - sw) - 1
        if i >= 0:
            tot = sv + r_values[i]
            if tot > best:
                best = tot
    return best


def solve_case(items, W):
    """items: raw (weight, value) pairs; returns the optimal total value."""
    if W <= 0:
        return 0
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    cap_cost = n * W
    val_cost = n * total_v
    if n <= 30:
        # Meet in the middle beats both DPs when W and totalV are large;
        # a tiny DP wins when its table is smaller than 2**(n/2).
        if cap_cost < (1 << (n // 2)) and W <= 2_000_000:
            return dp_capacity(usable, W)
        if val_cost < (1 << (n // 2)) and total_v <= 2_000_000:
            return dp_value(usable, W, total_v)
        return mitm(usable, W)
    if cap_cost <= val_cost:
        return dp_capacity(usable, W)
    return dp_value(usable, W, total_v)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = [(next(it), next(it)) for _ in range(n)]
        out.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
