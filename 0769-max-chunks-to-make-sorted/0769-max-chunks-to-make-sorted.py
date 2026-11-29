class Solution:
    def maxChunksToSorted(self, arr):
        maximum = chunks = 0

        for i, num in enumerate(arr):
            maximum = max(maximum, num)

            if maximum == i:
                chunks += 1

        return chunks