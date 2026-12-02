from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            # Iterative path compression to avoid recursion depth issues
            root = x
            while parent[root] != root:
                root = parent[root]
            while parent[x] != root:
                parent[x], x = root, parent[x]
            return root

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        # 1. Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # 2. Group indices and characters by their connected component root
        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        for i, ch in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(ch)

        # 3. Sort characters within each component and place them back
        res = [""] * n
        for root in comp_indices:
            indices = comp_indices[root]  # Already sorted in ascending order
            chars = sorted(comp_chars[root])
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)