class Solution:
    #难点：子序列不要求连续，但要保持相对顺序；在此基础上进行回文的调整
    #思路：根据区间两端字符的异同来进行条件判定，相同则长度+2，不同则取长度大的一方
    #复杂度：空间复杂度是O(n^2),时间复杂度是O(n^2)
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1] + 2
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
        return dp[0][n - 1]
    