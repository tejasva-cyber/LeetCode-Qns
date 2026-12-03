class Solution:
    def bestRotation(self, nums):
        n = len(nums)
        change = [0] * n

        for i, num in enumerate(nums):
            left = (i - num + 1) % n
            right = (i + 1) % n

            change[left] -= 1
            change[right] += 1

            if left > right:
                change[0] -= 1

        score = sum(num <= i for i, num in enumerate(nums))
        best_score = score
        best_rotation = 0

        for k in range(1, n):
            score += change[k]

            if score > best_score:
                best_score = score
                best_rotation = k

        return best_rotation