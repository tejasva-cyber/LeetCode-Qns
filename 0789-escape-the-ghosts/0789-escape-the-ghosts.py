class Solution:
    def escapeGhosts(self, ghosts, target):
        distance = abs(target[0]) + abs(target[1])

        for x, y in ghosts:
            ghost_distance = abs(x - target[0]) + abs(y - target[1])

            if ghost_distance <= distance:
                return False

        return True