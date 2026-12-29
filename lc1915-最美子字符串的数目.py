from collections import defaultdict


class Solution:
    # 难点：与lc1371类似，但前者是求最长子字符串，但这题是求字符串的数目，所以要+=1
    # 思路：状态压缩+前缀异或，哈希表降低时间复杂度，使用内置语言ord，就不用手动映射了
    # 复杂度：空间复杂度O(10n),时间复杂度O(10n)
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
