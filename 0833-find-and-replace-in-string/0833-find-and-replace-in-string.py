class Solution:
    def findReplaceString(self, s, indices, sources, targets):
        replacements = {}

        for i, source, target in zip(indices, sources, targets):
            if s[i:i + len(source)] == source:
                replacements[i] = (len(source), target)

        result = []
        i = 0

        while i < len(s):
            if i in replacements:
                length, target = replacements[i]
                result.append(target)
                i += length
            else:
                result.append(s[i])
                i += 1

        return ''.join(result)