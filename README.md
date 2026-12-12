# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nasijinka/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Nasijinka/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

The exact total weight of a minimum spanning tree of the whole graph, or `-1` when the graph is not connected.

## Approach

Kruskal's algorithm tuned for bulk C-speed work: the header is checked first (one vertex answers 0; fewer than `n - 1` edges answers -1 without parsing the file), then all integers are parsed with `map(int, data.split())`, edges are assembled as `(weight, u, v)` tuples with `zip` over strided slices, and sorted keyed on the weight alone. Weights reach 2^62 - 1 and the total can pass 2^63, so everything stays in exact Python integers, never floating point. Union-find is iterative with path halving and union by size; loops are skipped, repeated edges and equal weights need no special casing, and the scan stops as soon as `n - 1` edges are taken.

Verified against all seven public examples (including the 17,600-vertex practice graph).

## Run

```sh
python3 main.py
```

Reads the only file in `/input/<id>.in` and writes the answer to `/output/<id>.out`.
