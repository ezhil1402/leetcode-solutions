class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        arr1.sort()
        res=[]
        for i in range(len(arr2)):
            if arr2[i] in arr1:
                c=arr1.count(arr2[i])
                while c>0:
                    res.append(arr2[i])
                    arr1.remove(arr2[i])
                    c-=1
        temp=len(res)
        res.extend(arr1[:])
        return res