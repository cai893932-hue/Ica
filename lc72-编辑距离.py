class Solution:
    #难点：如何在替换，删除，插入中选择，边界条件如何确立。以及看起来是一维的问题，结果是二维处理
    #思路：删除和插入的边界条件是谁更长，而替换是恰好相等；不满足上述条件再用min来取值
    #复杂度：时间复杂度O(nm),空间复杂度O(nm)
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[0] * (n + 1)for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[j][0] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j - 1],dp[i - 1][j],dp[i][j - 1]) + 1
        return dp[m][n]