from collections import defaultdict, deque

class Solution:
    def numBusesToDestination(self, routes, source, target):
        if source == target:
            return 0

        stops = defaultdict(list)

        for bus, route in enumerate(routes):
            for stop in route:
                stops[stop].append(bus)

        queue = deque([(source, 0)])
        visited_stops = {source}
        visited_buses = set()

        while queue:
            stop, buses = queue.popleft()

            for bus in stops[stop]:
                if bus in visited_buses:
                    continue

                visited_buses.add(bus)

                for next_stop in routes[bus]:
                    if next_stop == target:
                        return buses + 1

                    if next_stop not in visited_stops:
                        visited_stops.add(next_stop)
                        queue.append((next_stop, buses + 1))

        return -1