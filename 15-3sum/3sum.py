class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        n=len(nums)
        if n<3:
            return ans
        nums.sort()
        for i in range(0,n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            r=n-1
            while l<r:
                temp=nums[i]+nums[l]+nums[r]
                if temp>0:
                    r-=1
                elif temp<0:
                    l+=1
                else:
                    ans.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
                    while l<r and nums[r]==nums[r+1]:
                        r-=1
        return ans