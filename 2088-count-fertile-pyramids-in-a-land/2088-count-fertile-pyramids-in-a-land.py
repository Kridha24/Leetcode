class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_normal(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            # Copy grid to use as our DP table
            dp = [row[:] for row in mat]
            total = 0
            
            # Traverse from second-to-last row up to row 0
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        total += dp[r][c] - 1
            return total

        # Normal pyramids + Inverse pyramids (counted by flipping the grid vertically)
        return count_normal(grid) + count_normal(grid[::-1])