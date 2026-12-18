class Solution:
    def advantageCount(self, nums1, nums2):
        nums1.sort()
        result = [0] * len(nums2)

        order = sorted(range(len(nums2)), key=lambda i: nums2[i])
        left, right = 0, len(nums1) - 1

        for i in range(len(nums1)):
            if nums1[i] > nums2[order[left]]:
                result[order[left]] = nums1[i]
                left += 1
            else:
                result[order[right]] = nums1[i]
                right -= 1

        return result