class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # ans1=edges[0][0]
        # ans2=edges[0][1]
        # for edge in edges:
        #     if ans1 not in edge:
        #         return ans2
        #     elif ans2 not in edge:
        #         return ans1
        i,j=edges[0]
        if i in edges[1]:
            return i
        else:
            return j