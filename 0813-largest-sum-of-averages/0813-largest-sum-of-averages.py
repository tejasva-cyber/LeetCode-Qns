class Solution:
    def largestSumOfAverages(self, nums, k):
        n = len(nums)
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num)

        dp = [0.0] * (n + 1)

        for i in range(n):
            dp[i] = (prefix[n] - prefix[i]) / (n - i)

        for groups in range(2, k + 1):
            for i in range(n - groups + 1):
                best = 0.0

                for j in range(i + 1, n - groups + 2):
                    average = (prefix[j] - prefix[i]) / (j - i)
                    best = max(best, average + dp[j])

                dp[i] = best

        return dp[0]