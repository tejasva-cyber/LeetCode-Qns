class Solution:
    def intersectionSizeTwo(self, intervals):
        intervals.sort(key=lambda x: (x[1], -x[0]))

        first = second = -1
        answer = 0

        for start, end in intervals:
            if start > second:
                answer += 2
                first, second = end - 1, end
            elif start > first:
                answer += 1
                first, second = second, end

        return answer