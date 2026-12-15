class Solution:
    #难点：回文子串的状态定义与枚举顺序——dp[i][j] 是「s[i..j] 是否回文」，大区间由内层小区间推出
    #思路：二维 DP，首尾 s[i]==s[j] 时看内层 dp[i+1][j-1]（长度<=3 时内层必回文），
    #      按区间长度 2→n 递增枚举；另附中心扩散法对照（LeetCode 不调用，本地手动调用）
    #复杂度：DP 时间 O(n²) 空间 O(n²)；中心扩散 时间 O(n²) 空间 O(1)
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s
        dp = [[False] * n for _ in range(n)]
        start, max_length = 0, 1
        for i in range(n):
            dp[i][i] = True
        for length in range(2, n + 1):          # 区间长度从小到大
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    if length <= 3:             # 首尾相等且长度<=3，内层必回文
                        dp[i][j] = True
                    else:
                        dp[i][j] = dp[i + 1][j - 1]   # 关键：查内层 [i+1, j-1]
                    if dp[i][j] and length > max_length:
                        max_length = length
                        start = i
        return s[start:start + max_length]

    def longestPalindromeindex(self, s: str) -> str:
        # LeetCode 不调用，本地对照：中心扩散法
        if not s:
            return ""
        start, max_length = 0, 1
        def expand_from_center(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return right - left - 1
        for i in range(len(s)):
            len1 = expand_from_center(i, i)       # 奇数长度中心
            len2 = expand_from_center(i, i + 1)   # 偶数长度中心
            max_len = max(len1, len2)
            if max_len > max_length:
                max_length = max_len
                start = i - (max_len - 1) // 2
        return s[start:start + max_length]
