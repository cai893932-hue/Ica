class Solution:
    #难点：用「插入」补成回文——首尾相等时无需插入，不等时要在「左边补一个」和「右边补一个」里二选一
    #思路：区间 DP（直接法）。dp[i][j]=把 s[i..j] 变成回文串的最少插入次数：
    #      首尾相等 → 继承内层 dp[i+1][j-1]；不等 → min(dp[i+1][j], dp[i][j-1]) + 1；
    #      小区间先算，i 倒序、j 正序（依赖内层 / 下方 / 左方状态）。
    #      附 mininsertions：最长回文子序列(LPS)间接法，答案 = n - LPS（LeetCode 不调用，本地对照）
    #复杂度：时间 O(n²)，空间 O(n²)
    def minInsertions(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1]
                else:
                    dp[i][j] = min(dp[i + 1][j], dp[i][j - 1]) + 1
        return dp[0][n - 1]

    # 第二解法（LeetCode 不调用、本地手动调用）：LPS 间接法
    # LPS[i][j]=s[i..j] 的最长回文子序列长度，首尾相等 +2，不等取 max(去左, 去右)；答案 n - LPS
    def mininsertions(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1] + 2
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
        return n - dp[0][n - 1]
