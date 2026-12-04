class Solution:
    def hitBricks(self, grid, hits):
        m, n = len(grid), len(grid[0])
        roof = m * n
        parent = list(range(roof + 1))
        size = [1] * (roof + 1)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        copy = [row[:] for row in grid]
        effective = []

        for r, c in hits:
            if copy[r][c] == 1:
                effective.append(True)
                copy[r][c] = 0
            else:
                effective.append(False)

        for r in range(m):
            for c in range(n):
                if copy[r][c] == 1:
                    idx = r * n + c
                    if r == 0:
                        union(idx, roof)
                    if r > 0 and copy[r - 1][c] == 1:
                        union(idx, (r - 1) * n + c)
                    if c > 0 and copy[r][c - 1] == 1:
                        union(idx, idx - 1)

        result = [0] * len(hits)
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(len(hits) - 1, -1, -1):
            if not effective[i]:
                continue

            before = size[find(roof)]
            r, c = hits[i]
            copy[r][c] = 1
            idx = r * n + c

            if r == 0:
                union(idx, roof)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and copy[nr][nc] == 1:
                    union(idx, nr * n + nc)

            after = size[find(roof)]
            result[i] = max(0, after - before - 1)

        return result