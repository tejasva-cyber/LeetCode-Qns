class Solution:
    def orderOfLargestPlusSign(self, n, mines):
        blocked = {tuple(mine) for mine in mines}
        dp = [[n] * n for _ in range(n)]

        for r in range(n):
            count = 0
            for c in range(n):
                count = 0 if (r, c) in blocked else count + 1
                dp[r][c] = min(dp[r][c], count)

            count = 0
            for c in range(n - 1, -1, -1):
                count = 0 if (r, c) in blocked else count + 1
                dp[r][c] = min(dp[r][c], count)

        for c in range(n):
            count = 0
            for r in range(n):
                count = 0 if (r, c) in blocked else count + 1
                dp[r][c] = min(dp[r][c], count)

            count = 0
            for r in range(n - 1, -1, -1):
                count = 0 if (r, c) in blocked else count + 1
                dp[r][c] = min(dp[r][c], count)

        return max(max(row) for row in dp)