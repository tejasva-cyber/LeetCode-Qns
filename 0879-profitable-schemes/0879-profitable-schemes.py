class Solution:
    def profitableSchemes(self, n, minProfit, group, profit):
        MOD = 10**9 + 7
        dp = [[0] * (minProfit + 1) for _ in range(n + 1)]
        dp[0][0] = 1

        for members, earning in zip(group, profit):
            for people in range(n, members - 1, -1):
                for p in range(minProfit, -1, -1):
                    new_profit = min(minProfit, p + earning)
                    dp[people][new_profit] = (
                        dp[people][new_profit] +
                        dp[people - members][p]
                    ) % MOD

        return sum(dp[people][minProfit] for people in range(n + 1)) % MOD