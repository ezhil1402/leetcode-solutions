from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        def compare(a,b):
            a=str(a)
            b=str(b)
            if a+b>b+a:
                return -1
            if a+b<b+a:
                return 1
            return 0
        nums.sort(key=cmp_to_key(compare))
        res=''.join(map(str,nums))
        if res[0]=='0':
            return "0"
        else:
            return res