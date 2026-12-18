class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        s1=sum(nums1)
        s2=sum(nums2)
        c1=0
        c2=0
        for num in nums1:
            if num==0:
                c1+=1
        for num in nums2:
            if num==0:
                c2+=1
        s1=s1+c1
        s2=s2+c2
        if s1<s2:
            if c1>0:
                return s2
            else:
                return-1
        elif s2<s1:
            if c2>0:
                return s1
            else:
                return -1
        else:
            return s1