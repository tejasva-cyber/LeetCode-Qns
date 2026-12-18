import heapq

class Solution:
    def minRefuelStops(self, target, startFuel, stations):
        heap = []
        fuel = startFuel
        previous = 0
        stops = 0

        for position, capacity in stations + [[target, 0]]:
            fuel -= position - previous

            while fuel < 0 and heap:
                fuel += -heapq.heappop(heap)
                stops += 1

            if fuel < 0:
                return -1

            heapq.heappush(heap, -capacity)
            previous = position

        return stops