from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            """Return (numeric_value, next_index) for 1..3 consecutive digits."""
            res = []
            val = 0
            for k in range(idx, min(idx + 3, len(s))):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                res.append((val, k + 1))
            return res

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Consume digits from s1 (adds to s1's lead)
            if i < n1 and s1[i].isdigit():
                for val, ni in parse_lengths(s1, i):
                    if dp(ni, j, diff + val):
                        return True
                return False

            # Consume digits from s2 (adds to s2's lead -> decreases diff)
            if j < n2 and s2[j].isdigit():
                for val, nj in parse_lengths(s2, j):
                    if dp(i, nj, diff - val):
                        return True
                return False

            # Both s1[i] and s2[j] are letters (or one reached the end)
            if diff < 0:
                # s2 has extra wildcard length; s1[i] must exist to match it
                return i < n1 and dp(i + 1, j, diff + 1)

            if diff > 0:
                # s1 has extra wildcard length; s2[j] must exist to match it
                return j < n2 and dp(i, j + 1, diff - 1)

            # diff == 0: both must have a matching letter at current indices
            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dp(i + 1, j + 1, 0)

            return False

        return dp(0, 0, 0)