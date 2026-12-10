class Solution:
        #难点：每个格子的最小代价取决于上方和左方，且首行/首列只有一条来路
        #思路：dp[j] 保存上一行到第 j 列的最小代价；本行 new_dp[j] 由 min(上方 dp[j], 左方 new_dp[j-1])+grid[i][j] 转移
    #复杂度：时间复杂度o(mn),空间复杂度o(n)
    def minPathSum(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [float('inf')] * n
        dp[0] = 0
        for i in range(m):
            new_dp = [float('inf')] * n
            for j in range(n):
                new_dp[j] = grid[i][j] + min(dp[j], new_dp[j - 1] if j > 0 else float('inf'))
            dp = new_dp
        return dp[n - 1]
