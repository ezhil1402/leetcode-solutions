class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        rs=sum(nums)
        n=len(nums)
        mini=10**5
        ls=mini_idx=0
        for i in range(n):
            ls+=nums[i]
            rs-=nums[i]
            la=ls//(i+1)
            ra=(rs//(n-i-1) if i<n-1 else 0)
            temp=abs(la-ra)
            if temp<mini:
                mini=temp
                mini_idx=i
        return mini_idx