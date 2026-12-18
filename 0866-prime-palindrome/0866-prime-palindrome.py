class Solution:
    def primePalindrome(self, n):
        def is_prime(num):
            if num < 2:
                return False

            if num % 2 == 0:
                return num == 2

            d = 3
            while d * d <= num:
                if num % d == 0:
                    return False
                d += 2

            return True

        if n <= 11:
            for num in (2, 3, 5, 7, 11):
                if num >= n:
                    return num

        length = len(str(n))

        for digits in range(length, 10, 2):
            pass

        for half_length in range((length + 1) // 2, 6):
            start = 10 ** (half_length - 1)
            end = 10 ** half_length

            for half in range(start, end):
                s = str(half)
                palindrome = int(s + s[-2::-1])

                if palindrome >= n and is_prime(palindrome):
                    return palindrome