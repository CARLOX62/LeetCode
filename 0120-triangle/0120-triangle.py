class Solution:
    def func(self,i,j,triangle,dp):
        if i == len(triangle) - 1:
            return triangle[i][j]
        if dp[i][j] is not None:
            return dp[i][j]    
        down = triangle[i][j] + self.func(i + 1,j,triangle,dp)
        diagonal = triangle[i][j] + self.func(i + 1, j + 1,triangle,dp)
        dp[i][j] = min(down,diagonal)
        return dp[i][j]    
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        dp = [[None] * n for _ in range(n)]
        return self.func(0,0,triangle,dp)