class Solution:
    def largestIsland(self, grid):
        n = len(grid)
        island_size = {}
        island_id = 2

        def dfs(r, c, idx):
            if not (0 <= r < n and 0 <= c < n):
                return 0
            if grid[r][c] != 1:
                return 0

            grid[r][c] = idx
            return (
                1
                + dfs(r + 1, c, idx)
                + dfs(r - 1, c, idx)
                + dfs(r, c + 1, idx)
                + dfs(r, c - 1, idx)
            )

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    island_size[island_id] = dfs(r, c, island_id)
                    island_id += 1

        answer = max(island_size.values(), default=0)

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    neighbors = {
                        grid[nr][nc]
                        for nr, nc in (
                            (r + 1, c), (r - 1, c),
                            (r, c + 1), (r, c - 1)
                        )
                        if 0 <= nr < n and 0 <= nc < n
                        and grid[nr][nc] > 1
                    }

                    size = 1 + sum(island_size[i] for i in neighbors)
                    answer = max(answer, size)

        return answer