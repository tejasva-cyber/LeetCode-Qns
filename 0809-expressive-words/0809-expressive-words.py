class Solution:
    def expressiveWords(self, s, words):
        def is_stretchy(word):
            i = j = 0

            while i < len(s) and j < len(word):
                if s[i] != word[j]:
                    return False

                start_i, start_j = i, j

                while i < len(s) and s[i] == s[start_i]:
                    i += 1

                while j < len(word) and word[j] == word[start_j]:
                    j += 1

                len_s = i - start_i
                len_w = j - start_j

                if len_s < len_w:
                    return False

                if len_s != len_w and len_s < 3:
                    return False

            return i == len(s) and j == len(word)

        return sum(is_stretchy(word) for word in words)