from collections import Counter

class Solution:
    def reorderedPowerOf2(self, n):
        target = Counter(str(n))

        for i in range(31):
            if Counter(str(1 << i)) == target:
                return True

        return False