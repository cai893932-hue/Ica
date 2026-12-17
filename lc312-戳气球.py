from typing import List


class Solution:
    # 难点：直接枚举“先戳哪个”会让左右邻居不断变化，状态难以定义；
    # 逆向思考“哪个最后戳”，它的左右邻居就固定为区间两端，可以拆成两个独立子问题。
    # 思路：两端补 1 作为哨兵；dp[i][j] 表示戳开开区间 (i, j) 内所有气球的最大得分。
    # 枚举 k 为 (i, j) 中最后戳破的气球，得分 = 左区间 + 右区间 + val[i]*val[k]*val[j]。
    # i 倒序保证 dp[k][j] 已算好，j 正序保证同一行中 dp[i][k] 已算好。
    # 复杂度：时间复杂度 O(n^3)，空间复杂度 O(n^2)。
    def maxCoins(self, nums: List[int]) -> int:
        val = [1] + nums + [1]
        n = len(val)
        dp = [[0] * n for _ in range(n)]

        for i in range(n - 2, -1, -1):
            for j in range(i + 2, n):
                for k in range(i + 1, j):
                    coins = dp[i][k] + dp[k][j] + val[i] * val[k] * val[j]
                    dp[i][j] = max(dp[i][j], coins)

        return dp[0][n - 1]
