from collections import deque

class Solution:
    def shortestSubarray(self, nums, k):
        n = len(nums)
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num)

        queue = deque()
        answer = n + 1

        for i, current in enumerate(prefix):
            while queue and current - prefix[queue[0]] >= k:
                answer = min(answer, i - queue.popleft())

            while queue and prefix[queue[-1]] >= current:
                queue.pop()

            queue.append(i)

        return answer if answer <= n else -1