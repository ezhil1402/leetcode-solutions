# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        bad=n
        l=1
        r=n
        if n==1 and isBadVersion(n):
            return n
        while(l<=r):
            mid=(l+r)//2
            if isBadVersion(mid):
                bad=mid
                r=mid-1
            else:
                l=mid+1
        return bad