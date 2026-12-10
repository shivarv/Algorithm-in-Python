from collections import defaultdict
class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        adj: dict[int, list[int]] = defaultdict(list) 
        leaves = deque()
        edgeCount = {}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        for src, neighbors in adj.items():
            if len(neighbors) == 1:
                leaves.append(src)
            edgeCount[src] = len(neighbors)
        while leaves:
            if n <= 2:
                return list(leaves)
            for _ in range(len(leaves)):
                node = leaves.popleft()
                n -= 1 #is necessary cant depend on leaves length becz there is a possibility only 2 leaves found in iteration 1 and we return that
                for nei in adj[node]:
                    edgeCount[nei] -= 1
                    if edgeCount[nei] == 1:
                        leaves.append(nei)
        return [0] #no edges