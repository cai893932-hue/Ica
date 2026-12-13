class Solution:
    #难点：子序列的保序性以及公共子序列的表示方法很重要
    #思路：利用for循环进行遍历，保证保序性；再用if的条件判定来表示公共子序列
    #复杂度：时间复杂度o(mn),空间复杂度o(n)
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1)for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
