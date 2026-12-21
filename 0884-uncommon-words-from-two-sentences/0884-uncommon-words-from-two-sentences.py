from collections import Counter

class Solution:
    def uncommonFromSentences(self, s1, s2):
        count = Counter((s1 + " " + s2).split())
        return [word for word, frequency in count.items() if frequency == 1]