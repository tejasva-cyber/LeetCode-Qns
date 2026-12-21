class Solution:
    def decodeAtIndex(self, s, k):
        size = 0

        for char in s:
            if char.isdigit():
                size *= int(char)
            else:
                size += 1

        for char in reversed(s):
            k %= size

            if char.isdigit():
                size //= int(char)
            else:
                if k == 0:
                    return char
                size -= 1