class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for ch in arr:
            if ch not in d:
                d[ch]=d.get(ch,0)+1
            else:
                d[ch]+=1
        for ch,val in d.items():
            if val==1 and k==1:
                return ch
            elif val==1 and k>1:
                k-=1
        return ""