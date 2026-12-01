class Solution:
    def letterCasePermutation(self, s):
        result = ['']

        for char in s:
            if char.isalpha():
                result = [
                    prefix + option
                    for prefix in result
                    for option in (char.lower(), char.upper())
                ]
            else:
                result = [prefix + char for prefix in result]

        return result