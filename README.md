# MST Blitz — Fastest Minimum Spanning Tree Solver

[![Competition](https://make.fun/badge/competition/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/rank/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mst-blitz)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/reward/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## The task

Read one undirected weighted graph and write the total weight of its minimum
spanning tree — or `-1` when the graph is not connected.

- Input: `/input/<id>.in` — first line `n m`, then `m` lines `u v w`
  (0-based vertices, `0 <= w < 2^62`).
- Output: `/output/<id>.out` — one line, the exact MST total weight, or `-1`.
- Limits: `n <= 50,000`, `m <= 100,000`, per-test wall cap ~1.05–1.28 s
  (Python start included).

## Solution

`main.py` — Kruskal's algorithm with a union-find (path halving + union by
size), byte-level input parsing (`bytes.split` + `map(int, ...)`), and a
single C-level `sorted()` over the edge list. Pure Python 3.13 standard
library, no dependencies, no network. See [STRATEGY.md](STRATEGY.md) for the
algorithm, the optimisations, and benchmark results.

## Files

- `main.py` — the solver (entrypoint)
- `STRATEGY.md` — algorithm, optimisations, benchmarks
- `LICENSE` — MIT

## License

MIT © 2026 NASRUL HADAD
