class Solution:
    #难点：回文串要连续且对称，且通过插入解决
    #思路：方法一，直接区间dp开始填表，直接法；方法二，先求最大公共子序列，再插入落单的字符串,间接法
    #复杂度：时间复杂度是O(n^2),空间复杂度是O(n^2)
    def minInsertions(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1]
                else:
                    dp[i][j] = min(dp[i + 1][j], dp[i][j - 1]) + 1
        return dp[0][n - 1]
    
    def mininsertions(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for i in range(n-2, -1, -1):
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j -1] + 2
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1]) 
        return n - dp[0][n - 1]
