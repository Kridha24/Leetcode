from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        visited = [[False] * n for _ in range(m)]
        ans: List[List[int]] = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1 and not visited[r][c]:
                    r1, c1 = r, c

                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            visited[i][j] = True

                    ans.append([r1, c1, r2, c2])

        return ans