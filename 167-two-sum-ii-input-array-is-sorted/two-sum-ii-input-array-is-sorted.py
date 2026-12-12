class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n1=0
        n2=len(numbers)-1
        while(n1<n2):
            add=numbers[n1]+numbers[n2]
            if(add==target):
                return n1+1,n2+1
            elif add>target:
                n2-=1
            else:
                n1+=1
        return -1