class Solution:
    def flipgame(self, fronts, backs):
        forbidden = {
            front
            for front, back in zip(fronts, backs)
            if front == back
        }

        candidates = [
            card
            for card in fronts + backs
            if card not in forbidden
        ]

        return min(candidates, default=0)