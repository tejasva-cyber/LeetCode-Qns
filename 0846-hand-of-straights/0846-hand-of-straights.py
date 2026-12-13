from collections import Counter

class Solution:
    def isNStraightHand(self, hand, groupSize):
        if len(hand) % groupSize:
            return False

        count = Counter(hand)

        for card in sorted(count):
            if count[card] > 0:
                frequency = count[card]

                for value in range(card, card + groupSize):
                    if count[value] < frequency:
                        return False

                    count[value] -= frequency

        return True