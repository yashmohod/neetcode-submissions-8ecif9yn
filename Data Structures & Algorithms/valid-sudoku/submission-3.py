class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:


        for i in range(9):
            s = set()
            k = set()
            for j in range(9):
                if board[i][j] not in s:
                    if board[i][j] != ".":
                        s.add(board[i][j])
                else:
                    return False
                
                if board[j][i] not in k:
                    if board[j][i] != ".":
                        k.add(board[j][i])
                else:
                    return False
        
                if i % 3 == 0 and j % 3 == 0:
                    mm = set()
                    for ii in range(3):
                        for jj in range(3):
                            if board[i+ii][j+jj] not in mm:
                                if board[i+ii][j+jj] != ".":
                                    mm.add(board[i+ii][j+jj])
                            else:
                                return False

        return True