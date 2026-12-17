class Solution:
    def func(self,i,j,matrix,r,c,dp):
        if j < 0 or j >= c:
            return float('inf')
        if i == 0:
            return matrix[0][j]
        if dp[i][j] != None:
            return dp[i][j]    
        up = matrix[i][j] + self.func(i - 1,j,matrix,r,c,dp)
        left = matrix[i][j] + self.func(i - 1, j - 1, matrix,r,c,dp)
        right = matrix[i][j] + self.func(i - 1, j + 1,matrix,r,c,dp)     
        dp[i][j] = min(up,left,right) 
        return dp[i][j]  

    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        c = len(matrix[0])
        r = len(matrix)
        mini = float('inf')
        dp = [[None for _ in range(c)]for _ in range(r)]
        for j in range(c):
            mini = min(mini,self.func(r - 1,j,matrix,r,c,dp))
        return mini    