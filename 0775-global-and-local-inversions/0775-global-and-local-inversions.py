class Solution:
    def isIdealPermutation(self, nums):
        maximum = -1

        for i in range(len(nums) - 2):
            maximum = max(maximum, nums[i])

            if maximum > nums[i + 2]:
                return False

        return True