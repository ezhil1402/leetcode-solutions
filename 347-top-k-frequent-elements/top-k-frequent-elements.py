import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # freq:dict[int,int]={}
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        # heap:list[tuple[int,int]]=[]
        heap=[]
        for num,count in freq.items():
            heapq.heappush(heap,(count,num))
            if len(heap)>k:
                heapq.heappop(heap)
        return [num for count,num in heap]