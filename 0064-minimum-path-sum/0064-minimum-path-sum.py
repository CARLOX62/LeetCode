class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        dp = [[-1 for _ in range(m)]for _ in range(n)]
        dp[0][0] = grid[0][0] 
        for i in range(n):
            for j in range(m):
                if i == 0 and j == 0:
                    continue
                # If no row above, set up = inf; else, use value above
                if i == 0:
                    up = float("inf")
                else:
                    up = dp[i - 1][j]
                # If no col to left, set left = inf; else, use value to left
                if j == 0:
                    left = float("inf")
                else:
                    left = dp[i][j - 1]
                # Current cell = its value + min path sum from up or left
                dp[i][j] = grid[i][j] + min(up, left)
        return dp[n - 1][m - 1]    