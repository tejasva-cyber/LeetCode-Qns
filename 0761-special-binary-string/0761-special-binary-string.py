class Solution:
    def makeLargestSpecial(self, s):
        parts = []
        count = start = 0

        for i, char in enumerate(s):
            count += 1 if char == '1' else -1

            if count == 0:
                inner = self.makeLargestSpecial(s[start + 1:i])
                parts.append('1' + inner + '0')
                start = i + 1

        parts.sort(reverse=True)
        return ''.join(parts)