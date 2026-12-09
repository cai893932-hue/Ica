class Solution:
    # 难点：一维 dp[j] 覆盖前是 dp[i-1][j]（上一行，从上方来的路径数），
    #       覆盖后是 dp[i][j]（当前行，含从左边来的路径）。
    #       因此 dp[j-1] 必须取本行已更新的值，j 只能从小到大遍历；
    #       若倒序，dp[j-1] 还是上一行的值，会漏掉从左边过来的路径。
    # 思路：只能向右或向下，到 (i,j) 的路径数 = 上方 dp[j] + 左方 dp[j-1]；
    #       第一行/第一列只有一条路，初始化为 1。
    # 复杂度：时间 O(mn)，空间 O(n)
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                dp[j] = dp[j] + dp[j - 1]
        return dp[n - 1]
