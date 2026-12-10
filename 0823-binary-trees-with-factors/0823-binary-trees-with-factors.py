class Solution(object):
    def numFactoredBinaryTrees(self, arr):
        MOD = 1000000007
        nums = sorted(arr)
        n = len(nums)

        dp = {}
        roots = []  # Finalized (factor, ways) pairs where factor^2 <= current x
        sq_idx = 0
        total = 0

        for i in range(n):
            x = nums[i]
            while sq_idx < i and nums[sq_idx] * nums[sq_idx] <= x:
                val = nums[sq_idx]
                roots.append((val, dp[val]))
                sq_idx += 1

            ways = 1
            for a, ways_a in roots:
                if x % a == 0:
                    b = x // a
                    ways_b = dp.get(b)
                    if ways_b is not None:
                        prod = ways_a * ways_b
                        # Distinct children form two ordered trees: (a, b) and (b, a)
                        ways += prod if a == b else (prod << 1)

            ways %= MOD
            dp[x] = ways
            total = (total + ways) % MOD

        return total