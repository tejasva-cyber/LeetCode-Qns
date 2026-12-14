class Solution:
    def maxDistToClosest(self, seats):
        n = len(seats)
        last = -1
        answer = 0

        for i, seat in enumerate(seats):
            if seat:
                if last == -1:
                    answer = i
                else:
                    answer = max(answer, (i - last) // 2)

                last = i

        answer = max(answer, n - 1 - last)
        return answer