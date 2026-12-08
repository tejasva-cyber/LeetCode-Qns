class Solution(object):
    def ambiguousCoordinates(self, s):
        digits = s[1:-1]
        n = len(digits)

        def generate(start, end):
            length = end - start
            # Single digit ('0'..'9') is always valid as-is
            if length == 1:
                return [digits[start]]

            first = digits[start]
            last = digits[end - 1]

            # Both ends '0' (e.g. "00", "010"): neither integer nor decimal is legal
            if first == '0' and last == '0':
                return []

            # Leading '0', non-zero end (e.g. "012"): only "0.12" is legal
            if first == '0':
                return ['0.' + digits[start + 1:end]]

            # Non-zero start, trailing '0' (e.g. "120"): integer only, no decimal allowed
            if last == '0':
                return [digits[start:end]]

            # Both ends non-zero (e.g. "123"): integer plus all L - 1 decimal splits
            res = [digits[start:end]]
            for dot in range(start + 1, end):
                res.append(digits[start:dot] + '.' + digits[dot:end])
            return res

        answer = []
        for split in range(1, n):
            left_vals = generate(0, split)
            if not left_vals:
                continue  # Fail-fast: skip right half if left half is invalid

            right_vals = generate(split, n)
            if not right_vals:
                continue

            for x in left_vals:
                prefix = '(' + x + ', '
                for y in right_vals:
                    answer.append(prefix + y + ')')

        return answer