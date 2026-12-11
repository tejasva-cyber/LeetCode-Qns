class Solution:
    def uniqueLetterString(self, s):
        positions = {}
        result = 0

        for i, char in enumerate(s):
            if char not in positions:
                positions[char] = [-1, -1]

            prev, last = positions[char]
            result += (i - last) * (last - prev)
            positions[char] = [last, i]

        n = len(s)

        for prev, last in positions.values():
            result += (n - last) * (last - prev)

        return result