# Strategy — MST Blitz

## Algorithm

Kruskal's algorithm: sort all edges by weight ascending, then greedily add
an edge when its endpoints lie in different components (union-find).
The result is the exact MST total weight; when fewer than `n - 1` edges are
taken the graph is disconnected and the answer is `-1`.

## Optimisations (v2 — final)

- **Parsing:** the whole input is read as bytes once, split with C-level
  `bytes.split()`, and converted with `map(int, ...)` — no per-line Python
  I/O.
- **Packed-int sort (v2 change):** edges are packed into single ints
  `(weight << 32) | (u << 16) | (v)` and sorted as plain ints instead of
  `(weight, u, v)` tuples. Safe because `n <= 50,000 < 2**16`, so `u` and
  `v` each fit in 16 bits, and sorting by the packed int orders by weight
  first — exactly what Kruskal needs. Measured ~15% faster than v1 on
  max-size inputs (e.g. 0.266 s → 0.222 s on 50,000 v / 100,000 e).
  Alternatives tried and rejected (no measurable gain): C-level
  `map`/`operator` packing, index-based Kruskal loop, `divmod` unpacking.
- **Union-find:** iterative find with path halving and union by size —
  no recursion (safe on the 49,800-vertex chain test), near-constant
  amortised cost per operation.
- **Early exit:** Kruskal stops as soon as `n - 1` edges are taken, so
  the tail of a large sorted edge list is never scanned.
- **Edge cases:** loops (`u == v`) are naturally rejected by union-find
  (same root); repeated edges are handled by the sort; `n == 1` returns
  `0` immediately; weights up to `2^62 - 1` and totals past `2^63` are
  exact Python integers (never floats).

## Benchmarks (v2, final)

Measured locally (Python 3.12 on this VM, wall time incl. interpreter
start ~0.03 s; grader uses Python 3.13). Hidden-test caps are
1.05–1.28 s per test — every case below is 5–8x inside its cap.

| Test | Result | Wall time (median) |
| --- | --- | --- |
| ex1–ex6 (kit examples) | all correct | 0.025–0.030 s each |
| p1-practice (17,600 v / 50,600 e) | correct (16852277187083699135348) | 0.115 s |
| max random (50,000 v / 100,000 e) | correct, -1 (verified vs heap-Prim) | 0.216 s |
| max chain (49,800 v / 100,000 e) | correct (verified vs heap-Prim) | 0.184 s |
| dense (390 v / 77,865 e) | correct (verified vs heap-Prim) | 0.121 s |
| star (39,600 v / 58,080 e) | correct (verified vs heap-Prim) | 0.127 s |
| 60 random small graphs (n ≤ 40) | all correct vs naive Prim | 0.025–0.040 s each |
| edge cases: n=1, m=0, all loops, max weights, all-zero weights, one isolated vertex, repeated edges, total past 2^63 | all correct | 0.026 s each |

For reference, the kit's reference program took 0.23–0.32 s wall on the
hidden tests; this solver is faster than that on equivalent-size local
inputs.

## Revision history

- **v1:** initial Kruskal solver: tuple sort, `sorted(zip(...))`.
- **v2 (final):** packed-int edge sort + local bindings in the Kruskal
  loop, after profiling showed sort + loop dominated (~0.10 s + ~0.11 s
  on the max-size input). Verified: all 79 checks pass (7 kit examples,
  60 random small graphs vs naive Prim, 8 edge cases, 4 large graphs
  also verified against an independent heap-Prim implementation).
