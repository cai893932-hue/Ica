class Solution:
    #难点：dp[i][j] 定义为 text1 前 i 个字符与 text2 前 j 个字符的 LCS 长度；
    #      末尾字符相等时必能同时用上 → dp[i-1][j-1]+1；不等时只能舍弃一方 → max(上, 左)
    #思路：双重 for 让 i、j 从小到大，保证每个状态依赖的左上/上/左都已算好
    #复杂度：时间复杂度 O(mn)，空间复杂度 O(mn)（完整二维表 dp[m+1][n+1]；压一维可降到 O(n)）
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
