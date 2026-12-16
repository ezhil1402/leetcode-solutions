class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def backtracking(index,current):
            if len(nums)==index:
                res.append(current[:])
                return
            current.append(nums[index])
            backtracking(index+1,current)
            current.pop()
            backtracking(index+1,current)
        backtracking(0,[])
        return res