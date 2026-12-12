from typing import List

class Solution:
    #难点：如何判定无解返回 -1（贪心会出错，如 coins=[2] amount=3）
    #思路：完全背包 DP，dp[x]=凑出金额 x 的最少硬币数；初始 inf 表示"不可达"（不是估计上界，
    #      而是 min 的单位元：任何有限合法值都比它小，会自动淘汰它）。每种硬币可用无限次，
    #      正序遍历让 dp[i-coin]+1 复用已算好的小金额。遍历后若仍是 inf 就返回 -1。
    #复杂度：时间 O(amount×硬币种类数)，空间 O(amount)——dp 长度只跟 amount 有关，与硬币种类无关
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1