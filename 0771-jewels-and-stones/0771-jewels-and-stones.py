class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        # 'A' (65) to 'z' (122) spans 58 bits -> fits inside one 64-bit integer
        mask = 0
        for c in jewels:
            mask |= 1 << (ord(c) - 65)

        # Branchless O(1) bit-shift accumulation (zero hash overhead)
        count = 0
        for c in stones:
            count += (mask >> (ord(c) - 65)) & 1

        return count