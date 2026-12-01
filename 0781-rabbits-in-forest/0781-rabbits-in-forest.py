from collections import Counter

class Solution:
    def numRabbits(self, answers):
        count = Counter(answers)
        result = 0

        for answer, frequency in count.items():
            group_size = answer + 1
            groups = (frequency + group_size - 1) // group_size
            result += groups * group_size

        return result