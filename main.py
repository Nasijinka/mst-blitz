"""Minimum Spanning Tree Blitz solver.

Reads the only file in /input, writes the answer to /output/<id>.out.

Approach: Kruskal's algorithm.  All integers are parsed in bulk with
map(int, data.split()) and the edges are assembled as (weight, u, v)
tuples with zip over strided slices, so parsing and tuple building
run in C loops; list.sort then orders edges by exact integer weight
(weights reach 2**62 - 1 and the total can pass 2**63, so nothing
ever touches floating point).  Union-find is iterative with path
halving and union by size.  The scan stops as soon as n - 1 edges
have been taken; if the edges run out first the graph is
disconnected and the answer is -1.  Loops (u == v) are skipped
outright, repeated edges and equal weights need no special casing,
and a single vertex answers 0.
"""

import os
from operator import itemgetter


def solve(data):
    """Return the MST total weight for the graph in `data`, or -1."""
    # Header first: a single vertex needs no edges, and fewer than
    # n - 1 edges can never connect the graph, so both answers are
    # known without parsing (or sorting) the whole file.
    nl = data.index(b"\n")
    n_str, m_str = data[:nl].split()
    n = int(n_str)
    if n == 1:
        return 0
    if int(m_str) < n - 1:
        return -1
    nums = list(map(int, data.split()))
    # Edge i is (u, v, w) = nums[2+3i], nums[3+3i], nums[4+3i].
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums
    # Keying on the weight alone beats tuple comparison measurably
    # when weights are 60-bit integers; ties may stay in any order.
    edges.sort(key=itemgetter(0))
    parent = list(range(n))
    size = [1] * n
    need = n - 1
    taken = 0
    total = 0
    for w, u, v in edges:
        if u == v:
            continue
        # Find roots with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
