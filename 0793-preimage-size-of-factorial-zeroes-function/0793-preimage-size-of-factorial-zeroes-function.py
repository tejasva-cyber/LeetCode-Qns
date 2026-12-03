class Solution:
    def preimageSizeFZF(self, k):
        def trailing_zeros(n):
            count = 0

            while n:
                n //= 5
                count += n

            return count

        left, right = 0, 5 * (k + 1)

        while left < right:
            mid = (left + right) // 2

            if trailing_zeros(mid) < k:
                left = mid + 1
            else:
                right = mid

        return 5 if trailing_zeros(left) == k else 0