class Solution:
    def scoreOfParentheses(self, s):
        stack = [0]

        for char in s:
            if char == '(':
                stack.append(0)
            else:
                value = stack.pop()
                stack[-1] += max(2 * value, 1)

        return stack[0]