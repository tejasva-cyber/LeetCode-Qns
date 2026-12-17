class Solution:
    def matrixScore(self, grid):
        m, n = len(grid), len(grid[0])
        result = 0

        for c in range(n):
            ones = sum(
                grid[r][c] == grid[r][0]
                for r in range(m)
            )

            result += max(ones, m - ones) * (1 << (n - c - 1))

        return result