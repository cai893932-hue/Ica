class Solution:
    #难点：编辑距离的三种操作对应二维表三个前驱——删 dp[i-1][j]、插 dp[i][j-1]、换 dp[i-1][j-1]；
    #      边界是两个串为空时只能全删/全插，必须显式初始化第 0 行和第 0 列
    #思路：末尾字符相等时无需操作继承 dp[i-1][j-1]；不等时三种操作各 +1 取 min
    #复杂度：时间复杂度 O(mn)，空间复杂度 O(mn)（完整二维表；可压一维但要 prev 保存左上角）
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i          # word2 为空：word1 前 i 个字符全删
        for j in range(n + 1):
            dp[0][j] = j          # word1 为空：word2 前 j 个字符全插
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j - 1],dp[i - 1][j],dp[i][j - 1]) + 1
        return dp[m][n]