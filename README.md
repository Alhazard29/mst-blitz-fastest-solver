# mst-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Alhazard29/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Alhazard29/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun.

`main.py` reads one weighted undirected graph and writes the exact total
weight of its minimum spanning tree, or `-1` when the graph is not
connected. It uses Kruskal's algorithm (sort edges by weight, union-find
with path halving and union by size), exact Python integers only — never
floats, so weights up to 2^62 − 1 and totals past 2^63 stay exact.

## Run it

```sh
python3 main.py
```

The program reads the single graph file from `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes the answer to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). Python 3.13, standard library only, no network.

---

Built for [make.fun](https://make.fun/?ref=4zhb3zrh).
