class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m < 2 or n < 3:
            return 0

        def count_for_direction(rows_iter) -> int:
            total = 0
            # prev_dp[c] stores max pyramid height with apex at column c in the previous row processed
            prev_dp = [0] * n

            for row in rows_iter:
                curr_dp = [0] * n
                for c in range(n):
                    if row[c] == 1:
                        if 0 < c < n - 1:
                            curr_dp[c] = 1 + min(
                                prev_dp[c - 1], prev_dp[c], prev_dp[c + 1]
                            )
                        else:
                            curr_dp[c] = 1
                        if curr_dp[c] > 1:
                            total += curr_dp[c] - 1
                prev_dp = curr_dp

            return total

        # Forward pyramids: apex is topmost, so sweep from bottom row up to top row
        forward = count_for_direction(reversed(grid))
        # Inverse pyramids: apex is bottommost, so sweep from top row down to bottom row
        inverse = count_for_direction(grid)

        return forward + inverse