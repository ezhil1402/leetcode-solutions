class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=[]
        for bulb in bulbs:
            if bulbs.count(bulb)%2==1 and bulb not in res:
                res.append(bulb)
        res.sort()
        return res