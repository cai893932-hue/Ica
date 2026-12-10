class Solution:
    #难点：如何表达起点和终点，迭代关系怎么表示
    #思路：假设是一个无限大的数组，起点是dp[0]，最后一步一定是自身加上上一步的最小值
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
