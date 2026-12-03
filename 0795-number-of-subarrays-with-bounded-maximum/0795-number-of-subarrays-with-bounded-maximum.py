class Solution:
    def numSubarrayBoundedMax(self, nums, left, right):
        def count(bound):
            result = current = 0

            for num in nums:
                if num <= bound:
                    current += 1
                else:
                    current = 0

                result += current

            return result

        return count(right) - count(left - 1)