class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        m=len(mat)
        n=len(mat[0])
        res=[]
        for s in range(m+n-1):
            diagonal=[]
            for i in range(m):
                j=s-i
                if 0<=j<n:
                    diagonal.append(mat[i][j])
            if s%2==0:
                diagonal.reverse()
            res.extend(diagonal)
        return res