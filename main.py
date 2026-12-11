"""Minimum spanning tree total weight (Kruskal), or -1 if disconnected.

Reads the single graph file in /input/<id>.in and writes the answer to
/output/<id>.out.  n <= 50000, m <= 100000, weights < 2**62, so the
total can exceed 2**63 and is kept as a Python int throughout.
"""
import os
from operator import itemgetter


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    # Build (weight, u, v) tuples straight from the flat number list.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort(key=itemgetter(0))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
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
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-2] + 'out', 'w') as f:
        f.write(str(solve(data)) + '\n')


if __name__ == '__main__':
    main()
