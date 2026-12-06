from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        # Build the directed graph and track degrees
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Find the starting node:
        # Either the unique node with (out_degree - in_degree == 1),
        # or any node with an outgoing edge if the graph is an Eulerian circuit.
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        # Iterative Hierholzer's algorithm
        stack = [start_node]
        path = []

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        # Reconstruct pairs in forward order (path is recorded in reverse)
        return [[path[i], path[i - 1]] for i in range(len(path) - 1, 0, -1)]