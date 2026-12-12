class Solution:
    def pushDominoes(self, dominoes):
        forces = [0] * len(dominoes)
        force = 0

        for i, char in enumerate(dominoes):
            if char == 'R':
                force = len(dominoes)
            elif char == 'L':
                force = 0
            else:
                force = max(force - 1, 0)

            forces[i] += force

        force = 0

        for i in range(len(dominoes) - 1, -1, -1):
            char = dominoes[i]

            if char == 'L':
                force = len(dominoes)
            elif char == 'R':
                force = 0
            else:
                force = max(force - 1, 0)

            forces[i] -= force

        return ''.join(
            'R' if force > 0 else 'L' if force < 0 else '.'
            for force in forces
        )