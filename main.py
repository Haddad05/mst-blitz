"""Minimum Spanning Tree solver (Kruskal + union-find).

Reads the graph from /input/<id>.in (the only file in /input) and writes
the total weight of a minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out.

Input format: first line n m; then m lines "u v w" (0-based vertices,
0 <= w < 2**62). A graph with one vertex is connected with answer 0.

Speed notes (see STRATEGY.md for benchmarks):
- Input is read as bytes once, split and converted with C-level
  bytes.split() + map(int, ...).
- Edges are packed into single ints (weight << 32 | u << 16 | v) so the
  sort compares plain ints instead of tuples -- about 15% faster than
  sorting (weight, u, v) tuples on max-size inputs. This is safe because
  n <= 50,000 < 2**16, so u and v each fit in 16 bits, and sorting by the
  packed int orders by weight first, exactly what Kruskal needs.
- Union-find is iterative with path halving + union by size (no recursion,
  safe on the 49,800-vertex chain test). Kruskal stops as soon as n - 1
  edges are taken.
- Weights up to 2**62 - 1 and totals past 2**63 are exact Python ints
  (never floats); loops (u == v) are naturally rejected by union-find.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    else:
        # nums[2::3] = u, nums[3::3] = v, nums[4::3] = w
        ws = nums[4::3]
        us = nums[2::3]
        vs = nums[3::3]
        edges = sorted((w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs))

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for pk in edges:
            w = pk >> 32
            u = (pk >> 16) & 0xFFFF
            v = pk & 0xFFFF
            # find(u) with path halving
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            # find(v) with path halving
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                # union by size
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
