import heapq
from collections import Counter

class Solution:
    def reorganizeString(self, s):
        count = Counter(s)

        if max(count.values()) > (len(s) + 1) // 2:
            return ""

        heap = [(-freq, char) for char, freq in count.items()]
        heapq.heapify(heap)

        result = []

        while len(heap) >= 2:
            f1, c1 = heapq.heappop(heap)
            f2, c2 = heapq.heappop(heap)

            result.extend([c1, c2])

            if f1 + 1 < 0:
                heapq.heappush(heap, (f1 + 1, c1))
            if f2 + 1 < 0:
                heapq.heappush(heap, (f2 + 1, c2))

        if heap:
            result.append(heap[0][1])

        return ''.join(result)