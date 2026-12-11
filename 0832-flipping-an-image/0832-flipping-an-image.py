class Solution:
    def flipAndInvertImage(self, image):
        return [[1 - pixel for pixel in row[::-1]] for row in image]