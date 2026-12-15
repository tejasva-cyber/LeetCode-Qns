import heapq

class ExamRoom:

    def __init__(self, n):
        self.n = n
        self.occupied = []

    def seat(self):
        if not self.occupied:
            self.occupied.append(0)
            return 0

        best_dist = self.occupied[0]
        seat = 0

        for i in range(len(self.occupied) - 1):
            left, right = self.occupied[i], self.occupied[i + 1]
            dist = (right - left) // 2

            if dist > best_dist:
                best_dist = dist
                seat = left + dist

        if self.n - 1 - self.occupied[-1] > best_dist:
            seat = self.n - 1

        self.occupied.append(seat)
        self.occupied.sort()
        return seat

    def leave(self, p):
        self.occupied.remove(p)