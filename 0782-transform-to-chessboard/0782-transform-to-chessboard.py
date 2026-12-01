class Solution(object):
    def movesToChessboard(self, board):
        n = len(board)
        row0 = board[0]
        b00 = row0[0]

        # 1. Single-pass GF(2) 4-corner parity invariant (O(1) space)
        for i in range(1, n):
            row_i = board[i]
            row_parity = b00 ^ row_i[0]
            for j in range(1, n):
                if (row0[j] ^ row_i[j]) != row_parity:
                    return -1

        # 2. O(N) balance and mismatch audit on row 0 and col 0 only
        row_sum = 0
        col_sum = 0
        col_swap = 0
        row_swap = 0

        for i in range(n):
            r_bit = row0[i]
            c_bit = board[i][0]
            row_sum += r_bit
            col_sum += c_bit
            expected = i & 1
            if r_bit != expected:
                col_swap += 1
            if c_bit != expected:
                row_swap += 1

        half = n >> 1
        upper = (n + 1) >> 1
        if not (half <= row_sum <= upper and half <= col_sum <= upper):
            return -1

        # 3. Parity-locked optimal swap selection
        if n & 1:
            if col_swap & 1:
                col_swap = n - col_swap
            if row_swap & 1:
                row_swap = n - row_swap
        else:
            if n - col_swap < col_swap:
                col_swap = n - col_swap
            if n - row_swap < row_swap:
                row_swap = n - row_swap

        return (col_swap + row_swap) >> 1