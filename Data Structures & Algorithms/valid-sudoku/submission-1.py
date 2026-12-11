class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            redProvera = [0] * 9
            for j in range(9):
                if board[i][j] == ".":
                    continue
                redProvera[int(board[i][j])-1]+=1
            
            for i in redProvera:
                if i > 1:
                    return False
        
        for i in range(9):
            kolProvera = [0] * 9
            for j in range(9):
                if board[j][i] == ".":
                    continue
                kolProvera[int(board[j][i]) - 1] += 1
            for i in kolProvera:
                if i > 1:
                    return False
        
        pomocnaMapa = {}
        for i in range(9):
            pomocnaMapa[i] = [0] * 9
        
        for i in range(9):
            for j in range(9):
                kockaI = i // 3 * 3
                kockaJ = j // 3 
                kocka = kockaI + kockaJ
                if board[i][j] == ".":
                    continue
                pomocnaMapa[kocka][int(board[i][j])-1] += 1
            
        for i in pomocnaMapa:
            niz = pomocnaMapa[i]
            for k in niz:
                if k > 1 :
                    return False
        
        return True
            