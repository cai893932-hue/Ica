from typing import List

class Solution:
    #难点：如何给出-1的条件判定，贪心算法可能出错，硬币有无数种，所以一次+1
    #思路：这是一个“完全背包”的动态规划，假定初始值无限大，允许重复。
    #      条件判定就是遍历之后是否有解
    #复杂度：空间复杂度是o(n),时间复杂度是o(mn),m是硬币种类
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1