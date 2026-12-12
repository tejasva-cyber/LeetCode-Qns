class Solution:
    def numMagicSquaresInside(self, grid):
        m, n = len(grid), len(grid[0])
        answer = 0

        for r in range(m - 2):
            for c in range(n - 2):
                values = [
                    grid[i][j]
                    for i in range(r, r + 3)
                    for j in range(c, c + 3)
                ]

                if set(values) != set(range(1, 10)):
                    continue

                if (
                    all(sum(grid[r + i][c:c + 3]) == 15 for i in range(3)) and
                    all(sum(grid[r + i][c + j] for i in range(3)) == 15 for j in range(3)) and
                    grid[r][c] + grid[r + 1][c + 1] + grid[r + 2][c + 2] == 15 and
                    grid[r][c + 2] + grid[r + 1][c + 1] + grid[r + 2][c] == 15
                ):
                    answer += 1

        return answer