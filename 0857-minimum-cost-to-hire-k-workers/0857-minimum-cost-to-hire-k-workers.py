import heapq

class Solution:
    def mincostToHireWorkers(self, quality, wage, k):
        workers = sorted(
            (w / q, q)
            for q, w in zip(quality, wage)
        )

        heap = []
        quality_sum = 0
        answer = float('inf')

        for ratio, q in workers:
            heapq.heappush(heap, -q)
            quality_sum += q

            if len(heap) > k:
                quality_sum += heapq.heappop(heap)

            if len(heap) == k:
                answer = min(answer, ratio * quality_sum)

        return answer