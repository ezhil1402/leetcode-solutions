class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxi=1
        for i in range(len(accounts)):
            s=sum(accounts[i])
            maxi=max(maxi,s)
        return maxi