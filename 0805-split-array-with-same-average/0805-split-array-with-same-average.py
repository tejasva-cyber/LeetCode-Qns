class Solution:
    def splitArraySameAverage(self, nums):
        n = len(nums)
        total = sum(nums)

        if n == 1:
            return False

        possible = any(
            total * k % n == 0
            for k in range(1, n // 2 + 1)
        )

        if not possible:
            return False

        nums = [num * n - total for num in nums]
        dp = [set() for _ in range(n // 2 + 1)]
        dp[0].add(0)

        for num in nums:
            for size in range(n // 2, 0, -1):
                for prev_sum in dp[size - 1]:
                    dp[size].add(prev_sum + num)

            if 0 in dp[1]:
                return True

        return any(0 in dp[size] for size in range(1, n // 2 + 1))