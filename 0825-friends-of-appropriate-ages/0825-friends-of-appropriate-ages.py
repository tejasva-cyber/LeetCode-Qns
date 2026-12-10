class Solution(object):
    def numFriendRequests(self, ages):
        # Bounded integer domain [1, 120] -> fixed 121-slot array (O(1) space)
        prefix = [0] * 121
        for age in ages:
            prefix[age] += 1

        # Build inclusive prefix sums in place
        for age in range(1, 121):
            prefix[age] += prefix[age - 1]

        total = 0
        # Below age 15, (age >> 1) + 7 >= age, so no target satisfies the rule
        for age in range(15, 121):
            count = prefix[age] - prefix[age - 1]
            if count:
                low = (age >> 1) + 7
                in_range = prefix[age] - prefix[low]
                # Exclude each sender from requesting itself
                total += count * (in_range - 1)

        return total