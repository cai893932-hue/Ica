class Solution:
    # 难点：双方都采取最优策略，不能只看某一局谁拿得多，要比较整个局面的最优分差。
    # 思路：dp[i] 表示区间 [i, j] 上，当前玩家比对手多拿的最大石子数。
    # 取左端 piles[i] 后，轮到对手在 [i+1, j] 上取得 dp[i+1] 的优势；
    # 取右端 piles[j] 后，轮到对手在 [i, j-1] 上取得旧 dp[i] 的优势。
    # 按区间长度递增枚举，并在每一行内从左向右更新，保留尚未读取的旧状态。
    # 石子总数为偶数时先手必胜；这里仍用区间 DP 显式求最优分差，最后判断是否大于 0。
    # 复杂度：时间复杂度 O(n^2)，空间复杂度 O(n)。
    def stoneGame(self, piles: list[int]) -> bool:
        """
        >>> Solution().stoneGame([5, 3, 4, 5])
        True
        >>> Solution().stoneGame([3, 7, 2, 3])
        True
        >>> Solution().stoneGame([1, 2])
        True
        """
        n = len(piles)
        dp = piles.copy()
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i] = max(piles[i] - dp[i + 1], piles[j] - dp[i])
        return dp[0] > 0
