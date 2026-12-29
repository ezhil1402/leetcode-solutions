class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * full_mask
        dp[0] = 0

        for mask in range(full_mask):
            cur_profit = dp[mask]
            if cur_profit == NEG_INF:
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                if not (mask & (1 << v)) and (mask & prereq[v]) == prereq[v]:
                    next_mask = mask | (1 << v)
                    candidate = cur_profit + score[v] * pos
                    if candidate > dp[next_mask]:
                        dp[next_mask] = candidate

        return dp[full_mask - 1]