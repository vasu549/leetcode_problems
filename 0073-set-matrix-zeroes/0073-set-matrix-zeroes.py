class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r=len(matrix)
        c=len(matrix[0])
        row_track =[0 for _ in range(r)]
        col_track =[0 for _ in range(c)]
        for i in range(0,r):
            for j in range(0,c):
                if matrix[i][j]==0:
                    col_track[j]=-1
                    row_track[i]=-1

        for i in range(0,r):
            for j in range(0,c):      
                if col_track[j]==-1 or row_track[i]==-1:
                    matrix[i][j]=0
        return matrix 


