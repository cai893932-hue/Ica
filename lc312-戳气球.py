from typing import List,Collection

class Solution:
    #难点：气球顺序影响到硬币数量,边界情况也不好处理
    #思路：先戳哪个不好办，那就处理哪个最后戳，逆向思维解决。边界加两个1，方便处理
    #复杂度：时间复杂度O(n^3),空间复杂度O(n^2)
    def maxCoins(self, nums: list[int]) -> int:
        val = [1] + nums + 1
        n = len(val)
        dp = [[0] * n for _ in range(n)]
        
        for i in range(n - 2, -1, -1):
            for j in range(i + 2, -1):
                for k in range(i + 1, j):
                    coins = val[i] * val[k] * val[j]
                    coins += dp[i][k] + dp[k][j]
                    dp[i][j] = max(dp[i][j], coins)
        return dp[0][n - 1]