class Solution:
    def splitIntoFibonacci(self, num):
        n = len(num)
        result = []

        def backtrack(index):
            if index == n:
                return len(result) >= 3

            for end in range(index + 1, min(n, index + 10) + 1):
                part = num[index:end]

                if len(part) > 1 and part[0] == '0':
                    break

                value = int(part)

                if value > 2**31 - 1:
                    break

                if len(result) >= 2:
                    expected = result[-1] + result[-2]

                    if value < expected:
                        continue
                    if value > expected:
                        break

                result.append(value)

                if backtrack(end):
                    return True

                result.pop()

            return False

        return result if backtrack(0) else []