class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        # maxi=max(nums)
        # res=True
        # index=-1
        # for i in range(len(nums)):
        #     if maxi==nums[i]:
        #         index=i
        #     if nums[i]!=maxi:
        #         if maxi<nums[i]*2:
        #             res=False
        #             break
        # return (index if res else -1)

        maxi=max(nums)
        maxid=nums.index(maxi)
        for i in range(len(nums)):
            if nums[i]*2>maxi and nums[i]!=maxi:
                return -1
        return maxid
