class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for ch in s:
            d[ch]=d.get(ch,0)+1
        d=sorted(d.values())
        extra=len(d)-k
        return sum(d[:extra]) if extra>0 else 0
        