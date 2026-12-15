from collections import Counter

class Solution:
    def buddyStrings(self, s, goal):
        if len(s) != len(goal):
            return False

        if s == goal:
            return any(count > 1 for count in Counter(s).values())

        differences = [
            (a, b)
            for a, b in zip(s, goal)
            if a != b
        ]

        return (
            len(differences) == 2 and
            differences[0] == differences[1][::-1]
        )