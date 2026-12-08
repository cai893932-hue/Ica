class Solution:
    # 难点：「相邻不能偷」如何进入转移方程——关键不是「取两个前驱的较大值」，而是
    #       状态 dp[i] 定义为「考虑到第 i 家为止的最优值」，于是只有两种决策：
    #       不偷 i → 沿用 dp[i-1]；偷 i → 必须放弃 i-1，取 dp[i-2] + nums[i]。
    #       （注意别写成「偷第一家/不偷第一家」，那是环形 LC213 的拆解，本题是线性的）
    # 思路：dp[i] = max(dp[i-1], dp[i-2] + nums[i])；滚动版用 a=dp[i-2]、b=dp[i-1]，
    #       a, b = b, max(b, a + nums[i]) 依赖元组赋值右侧先整体求值（与 LC509 同款）。
    # 复杂度：rob（数组版）时间 O(n)/空间 O(n)；rob_optimized（滚动版）时间 O(n)/空间 O(1)
    # 说明：LeetCode 只调用入口 rob；rob_optimized 为本地对比学习用，非入口。
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, n):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        return dp[n - 1]

    def rob_optimized(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        a, b = nums[0], max(nums[0], nums[1])
        for i in range(2, n):
            a, b = b, max(b, a + nums[i])
        return b
