class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r2, c2 = r, c

                    # Find the bottom edge of this rectangular group
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1

                    # Find the right edge of this rectangular group
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1

                    result.append([r, c, r2, c2])

                    # Mark the entire rectangle as visited
                    for row in range(r, r2 + 1):
                        for col in range(c, c2 + 1):
                            land[row][col] = 0

        return result