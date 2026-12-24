class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)

        def checkRow(row):
            numset = set()
            for i in range(n):
                if board[row][i] == '.':
                        continue
                if board[row][i] in numset:
                    return False
                numset.add(board[row][i])
            return True
        
        def checkCol(col):
            numset = set()
            for i in range(n):
                if board[i][col] == '.':
                        continue
                if board[i][col] in numset:
                    return False
                numset.add(board[i][col])
            return True
        
        def checkGrid(x1, x2, y1, y2):
            numset = set()
            for i in range(x1, x2):
                for j in range(y1, y2):
                    if board[i][j] == '.':
                        continue
                    if board[i][j] in numset:
                        return False
                    numset.add(board[i][j])
            return True

        for i in range(0, len(board), 3):
            for j in range(0, len(board[0]), 3):
                if not checkGrid(i, i + 3, j, j + 3):
                    return False
        
        for i in range(0, len(board)):
            if not (checkRow(i) and checkCol(i)):
                return False
        return True