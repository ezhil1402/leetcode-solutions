class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        # c=0
        # for num in nums:
        #     dc=0
        #     while num>0:
        #         dc+=1
        #         num//=10
        #     if dc%2==0:
        #         c+=1
        # return c
        c=0
        for num in nums:
            n=str(num)
            if len(n)%2==0:
                c+=1
        return c