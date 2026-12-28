class Solution:
    # 难点：元音字母有五个，难道遍历并做五个判定，还是前缀和？如何检验奇偶个数以及如何初始化
    # 思路：状态压缩+前缀奇偶性，5个元音可以用5位二进制数表示,映射。
    # 复杂度：时间复杂度O(n),空间复杂度O(1)，数组固定
    def findTheLongestSubstring(self, s: str) -> int:
        first = [-2] * 32
        first[0] = -1
        state = 0
        ans = 0
        vowel_bits = {"a": 0, "e": 1, "i": 2, "o": 3, "u": 4}
        for i, ch in enumerate(s):
            if ch in vowel_bits:
                state ^= 1 << vowel_bits[ch]
            if first[state] != -2:
                ans = max(ans, i - first[state])
            else:
                first[state] = i
        return ans
