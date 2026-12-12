class Solution(object):
    def sumOfDistancesInTree(self, n, edges):
        if n <= 1:
            return [0] * n

        # 1. Build undirected adjacency list (zero external imports)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # 2. Pre-allocated iterative BFS ordering rooted at 0 (stack-safe)
        parent = [-1] * n
        order = [0] * n
        write = 1
        for read in range(n):
            u = order[read]
            pu = parent[u]
            for v in adj[u]:
                if v != pu:
                    parent[v] = u
                    order[write] = v
                    write += 1

        # 3. Bottom-up pass: fold subtree sizes and path sums into root 0
        sub = [1] * n
        ans = [0] * n
        for i in range(n - 1, 0, -1):
            u = order[i]
            p = parent[u]
            su = sub[u]
            sub[p] += su
            ans[p] += ans[u] + su

        # 4. Top-down rerooting pass: O(1) root shift along flat parent links
        for i in range(1, n):
            u = order[i]
            ans[u] = ans[parent[u]] + n - (sub[u] << 1)

        return ans