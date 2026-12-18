class Solution:
    def binaryGap(self, n):
        last = -1
        answer = 0
        index = 0

        while n:
            if n & 1:
                if last != -1:
                    answer = max(answer, index - last)
                last = index

            n >>= 1
            index += 1

        return answer