class Solution:
    #难点：每个位置只能走向下方相邻两格，需累加路径上的节点值并取最小值
    #思路：从底行开始，dp[j] 表示当前位置到已处理底行的最小路径和；逐层向上更新，最后 dp[0] 即答案
    #复杂度：时间复杂度 O(n²)，空间复杂度 O(n)，n 为三角形行数
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = triangle[-1][:]
        for i in range(len(triangle) -2, -1, -1):
            for j in range(i + 1):
                dp[j] = triangle[i][j] + min (dp[j], dp[j + 1])
        return dp[0]