class Solution:
    def backspaceCompare(self, s, t):
        def process(string):
            stack = []

            for char in string:
                if char == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(char)

            return stack

        return process(s) == process(t)