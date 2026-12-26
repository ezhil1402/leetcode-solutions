class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        lo=0
        hi=m*n-1
        while(lo<=hi):
            mid=(lo+hi)//2
            val=matrix[mid//n][mid%n]
            if val==target:
                return True
            elif val>target:
                hi=mid-1
            else:
                lo=mid+1
        return False
