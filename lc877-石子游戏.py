from typing import List

class Solution:
    #难点：局部最优不代表全局最优，如何保证全局最优,结果只有输赢，所以最后返回比大小
    #思路：定义一个dp，表示先手者比对手多拿的最大石子数。但是存在先手必胜策略，直接return True也可以
    #复杂度：时间复杂度O(n^2),空间复杂度O(n^2)
    def stoneGame(self, piles: list[int]) -> bool:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = piles[i]
            for length in range(2, n + 1):
                for i in range(n - length + 1):
                    j = i + length - 1
                    dp[i][j] = max(piles[i] - dp[i + 1][j], piles[j] - dp[i][j - 1])
        return dp[0][n - 1] > 0