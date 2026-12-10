# Knapsack Blitz — exact 0/1 knapsack solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/joko30-maker/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/joko30-maker/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A fast, exact 0/1 knapsack solver in pure Python (standard library only),
built for the make.fun "0/1 Knapsack Blitz: Fastest Solver Wins" bounty.

For every case it picks the cheapest exact method:

- if every usable item fits, the answer is the sum of the values;
- for a small number of usable items, meet in the middle with a
  Pareto-frontier prune and binary search;
- otherwise a DP over capacities or a DP over values, whichever has the
  smaller estimated cost (n × W vs. n × total value).

## Run

The program is `main.py` at the repository root. It reads the batch of
cases from the only file in `/input` (`<id>.in`: first line `T`, then per
case a line `N W` followed by `N` lines of `weight value`) and writes one
answer per case to `/output/<id>.out`:

```sh
python3 main.py
```

No arguments, no standard input, no network. Python 3.13 (also runs on
3.12). Deterministic: the same input always produces the same output.
