class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        # self.matrica = [ 0 ] * len(matrix)
        # for i in range(len(matrix)):
        #     self.matrica[i] = [ 0 ] * len(matrix[1])
        self.m = len(matrix)
        self.n = len(matrix[0])
        self.matrica = [[0] * self.n for _ in range(self.m)] 
        # for i in range(len(matrix)):
        #     for j in range(len(matrix[0])):
        #         if i == 0 and j == 0:
        #             self.matrica[i][j] = matrix[i][j]
        #         elif i > 0:
        #             self.matrica[i][j] = self.matrica[i][j-1] + self.matrica[i][j]
        #         elif j > 0:
        #             self.matrica[i][j] = self.matrica[i-1][j] + self.matrica[i][j]
        #         else:
        #             self.matrica[i][j] = self.matrica[i-1][j] + self.matrica[i][j-1] + self.matrica[i][j] - self.matrica[i-1][j-1]
        for i in range(self.m):
            for j in range(self.n):
                gore = self.matrica[i-1][j] if i > 0 else 0
                levo = self.matrica[i][j-1] if j > 0 else 0
                ugao = self.matrica[i-1][j-1] if i > 0 and j > 0 else 0
                self.matrica[i][j] = matrix[i][j] + gore + levo - ugao


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        suma = self.matrica[row2][col2]
        if row1 > 0 and col1 > 0 :
            suma += self.matrica[row1-1][col1-1]
        if row1 > 0 :
            suma = suma - self.matrica[row1-1][col2]
        if col1 > 0:
            suma = suma - self.matrica[row2][col1-1]
        
        return suma
# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)