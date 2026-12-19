class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total=sum(nums)
        mxs=mns=nums[0]
        cmx=cmn=0
        for num in nums:
            cmx=max(num,cmx+num)
            mxs=max(mxs,cmx)
            cmn=min(num,cmn+num)
            mns=min(mns,cmn)
        if mxs<0:
            return mxs
        return max(mxs,total-mns)