class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r=len(matrix)
        c=len(matrix[0])
        for i in range(0,r):
            for j in range(0,c):
                if i<j:
                    ele1=matrix[i][j]
                    ele2=matrix[j][i]
                    matrix[i][j]=ele2
                    matrix[j][i]=ele1
        for row in matrix:
            row.reverse()