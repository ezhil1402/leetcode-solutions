from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * n
        pref_cost = [0] * n

        acc_n = 0
        acc_c = 0
        for i in range(n):
            acc_n += nums[i]
            acc_c += cost[i]
            pref_nums[i] = acc_n
            pref_cost[i] = acc_c

        total_cost = pref_cost[-1]

        # Lines for Convex Hull Trick: y = m * x + b
        # We want to minimize over previous split points j (representing cut before j).
        # Using Li Chao / simple hull over queries x = pref_nums[i] + k (monotonically increasing).
        lines = []  # (slope, intercept)

        def eval_line(line, x):
            return line[0] * x + line[1]

        # Maintain lower envelope for monotonically increasing query x
        # Since slopes m = -pref_cost[j-1] are strictly decreasing as j increases,
        # we can use a deque (Li Chao is also super clean if slopes aren't strictly monotone).
        from collections import deque
        dq = deque()

        def bad(l1, l2, l3):
            # Check if l2 is obsolete between l1 and l3 (slopes decreasing: m1 > m2 > m3)
            m1, b1 = l1
            m2, b2 = l2
            m3, b3 = l3
            return (b3 - b1) * (m1 - m2) <= (b2 - b1) * (m1 - m3)

        def add_line(m, b):
            line = (m, b)
            while len(dq) >= 2 and bad(dq[-2], dq[-1], line):
                dq.pop()
            dq.append(line)

        def query(x):
            while len(dq) >= 2 and eval_line(dq[0], x) >= eval_line(dq[1], x):
                dq.popleft()
            return eval_line(dq[0], x)

        dp = [0] * n
        for i in range(n):
            x = pref_nums[i] + k
            # Option 1: single subarray [0..i]
            best = x * pref_cost[i]

            # Option 2: best previous split j in [1..i]
            if dq:
                best = min(best, x * pref_cost[i] + k * total_cost + query(x))

            dp[i] = best

            # Add line corresponding to splitting right after i (so next subarray starts at i+1)
            m = -pref_cost[i]
            b = dp[i] - k * pref_cost[i]
            add_line(m, b)

        return dp[-1]