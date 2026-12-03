from collections import defaultdict

class Solution:
    def numMatchingSubseq(self, s, words):
        waiting = defaultdict(list)

        for word in words:
            if word:
                waiting[word[0]].append((word, 0))

        answer = 0

        for char in s:
            current = waiting[char]
            waiting[char] = []

            for word, index in current:
                index += 1

                if index == len(word):
                    answer += 1
                else:
                    waiting[word[index]].append((word, index))

        return answer