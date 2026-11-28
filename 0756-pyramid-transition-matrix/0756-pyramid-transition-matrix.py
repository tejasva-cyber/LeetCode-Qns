from collections import defaultdict

class Solution:
    def pyramidTransition(self, bottom, allowed):
        transitions = defaultdict(list)

        for pattern in allowed:
            transitions[pattern[:2]].append(pattern[2])

        memo = {}

        def build(row):
            if len(row) == 1:
                return True

            if row in memo:
                return memo[row]

            def generate(index, upper):
                if index == len(row) - 1:
                    return build(''.join(upper))

                pair = row[index:index + 2]

                for char in transitions[pair]:
                    if generate(index + 1, upper + [char]):
                        return True

                return False

            memo[row] = generate(0, [])
            return memo[row]

        return build(bottom)