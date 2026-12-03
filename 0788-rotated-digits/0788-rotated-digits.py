class Solution:
    def rotatedDigits(self, n):
        valid = {'0', '1', '2', '5', '6', '8', '9'}
        changed = {'2', '5', '6', '9'}
        answer = 0

        for num in range(1, n + 1):
            digits = set(str(num))

            if digits <= valid and digits & changed:
                answer += 1

        return answer