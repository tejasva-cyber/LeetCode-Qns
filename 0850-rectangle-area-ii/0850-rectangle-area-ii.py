class Solution:
    def rectangleArea(self, rectangles):
        MOD = 10**9 + 7
        xs = sorted({x for x1, y1, x2, y2 in rectangles for x in (x1, x2)})
        area = 0

        for i in range(len(xs) - 1):
            x1, x2 = xs[i], xs[i + 1]
            intervals = []

            for a, b, c, d in rectangles:
                if a <= x1 and c >= x2:
                    intervals.append((b, d))

            intervals.sort()
            covered = 0

            if intervals:
                start, end = intervals[0]

                for y1, y2 in intervals[1:]:
                    if y1 > end:
                        covered += end - start
                        start, end = y1, y2
                    else:
                        end = max(end, y2)

                covered += end - start

            area += (x2 - x1) * covered

        return area % MOD