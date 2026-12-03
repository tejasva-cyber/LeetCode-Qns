class Solution:
    def validTicTacToe(self, board):
        x_count = sum(row.count('X') for row in board)
        o_count = sum(row.count('O') for row in board)

        if x_count not in (o_count, o_count + 1):
            return False

        def wins(player):
            lines = (
                board +
                [''.join(board[r][c] for r in range(3)) for c in range(3)] +
                [''.join(board[i][i] for i in range(3))] +
                [''.join(board[i][2 - i] for i in range(3))]
            )
            return 'XXX' in lines if player == 'X' else 'OOO' in lines

        x_wins = wins('X')
        o_wins = wins('O')

        if x_wins and o_wins:
            return False
        if x_wins and x_count != o_count + 1:
            return False
        if o_wins and x_count != o_count:
            return False

        return True