# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Alim-14-code/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-r1/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Alim-14-code/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-r1/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A fast exact 0/1 knapsack solver in Python 3.13, standard library only, no
network. It reads a batch of cases from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes one optimal total value per case to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

## Method choice (per case)

Each case is solved by the cheapest exact method for its shape:

- **All usable items fit** (total weight ≤ W): the answer is the sum of values.
- **DP over capacities** when `n × W` is the smaller table: a
  list-comprehension DP over `W + 1` cells.
- **DP over values** when `n × total value` is smaller: `dp[x]` is the
  minimum weight achieving value `x`, answered by the largest `x` with
  `dp[x] ≤ W`.
- **Meet in the middle** when `n ≤ 30` and both tables are large: both halves
  enumerated, Pareto-pruned, combined with binary search.

Unusable items (weight > W) and zero-value items are dropped up front. Edge
cases handled: `N = 0`, `W = 0`, every item too heavy, exact fits,
`W = 10^18`.

## Run

```sh
python3 main.py
```

Input: first line `T`, then per case a line `N W`, then `N` lines
`weight value`. Output: one line per case, the exact optimal total value.

## Grade

`grade-local --driver process`: 100/100, all 4 dev examples pass
(ex1-brief, ex2-brief, ex3-edges, p1-practice). p1-practice runs in ~0.10 s
locally.
