class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            seenrow = set()
            seencol = set()

            for j in range(len(board[i])):

                # Check row
                if board[i][j] != ".":
                    if board[i][j] in seenrow:
                        return False
                    seenrow.add(board[i][j])

                # Check column
                if board[j][i] != ".":
                    if board[j][i] in seencol:
                        return False
                    seencol.add(board[j][i])

        # Check 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                box = set()

                for i in range(box_row, box_row + 3):
                    for j in range(box_col, box_col + 3):

                        if board[i][j] != ".":
                            if board[i][j] in box:
                                return False
                            box.add(board[i][j])

        return True


        