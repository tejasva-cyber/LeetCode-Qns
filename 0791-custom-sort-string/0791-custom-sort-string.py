from collections import Counter

class Solution:
    def customSortString(self, order, s):
        count = Counter(s)
        result = []

        for char in order:
            result.append(char * count[char])
            count[char] = 0

        for char, frequency in count.items():
            result.append(char * frequency)

        return ''.join(result)