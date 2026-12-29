from collections import defaultdict


class Solution:
    # 难点：与 lc1371 同用前缀 bitmask，但求最长只需留最早下标，求个数要对同状态出现次数累加；
    #       且「至多一个字符奇数次」除 state 本身，还要累加恰好翻转 1 个 bit 的 10 个状态
    # 思路：10 位 bitmask 记 a-j 奇偶（ord(c)-ord('a') 直接定位，无需字符映射表）；
    #       cnt[state] 统计此前各状态出现次数，cnt[0]=1 作空前缀基准，先累加答案再登记当前状态
    # 复杂度：时间 O(10n)=O(n)，空间 O(2^10)=O(1)（状态数固定 1024，与 n 无关）
    def wonderfulSubstrings(self, word: str) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1
        state = 0
        ans = 0
        for c in word:
            state ^= 1 << (ord(c) - ord("a"))
            ans += cnt[state]
            for i in range(10):
                ans += cnt[state ^ (1 << i)]
            cnt[state] += 1
        return ans
