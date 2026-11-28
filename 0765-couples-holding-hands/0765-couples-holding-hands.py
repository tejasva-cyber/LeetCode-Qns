class Solution:
    def minSwapsCouples(self, row):
        n = len(row)
        position = [0] * n

        for i, person in enumerate(row):
            position[person] = i

        swaps = 0

        for i in range(0, n, 2):
            partner = row[i] ^ 1

            if row[i + 1] != partner:
                other = position[partner]
                displaced = row[i + 1]

                row[i + 1], row[other] = row[other], row[i + 1]
                position[partner] = i + 1
                position[displaced] = other

                swaps += 1

        return swaps