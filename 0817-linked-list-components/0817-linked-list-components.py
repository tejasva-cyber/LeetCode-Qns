class Solution:
    def numComponents(self, head, nums):
        values = set(nums)
        count = 0
        inside = False

        while head:
            if head.val in values:
                if not inside:
                    count += 1
                inside = True
            else:
                inside = False

            head = head.next

        return count