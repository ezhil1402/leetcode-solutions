class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        n=len(nums)
        diff=[0]*(k+2)
        pairs=n//2
        for i in range(pairs):
            a=nums[i]
            b=nums[n-1-i]
            lo=min(a,b)
            hi=max(a,b)
            current=hi-lo
            limit=max(hi,k-lo)
            diff[0]-=1
            diff[limit+1]+=1
            diff[current]-=1
            diff[current+1]+=1
        changes=2*pairs
        ans=float('inf')
        for i in range(k+1):
            changes+=diff[i]
            ans=min(ans,changes)
        return ans

