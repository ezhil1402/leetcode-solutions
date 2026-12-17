class Solution:
    def minimizeArrayValue(self, nums: list[int]) -> int:
        total=0
        answer=0
        for i in range(len(nums)):
            total+=nums[i]
            answer=max(answer,ceil(total/(i+1)))
        return answer