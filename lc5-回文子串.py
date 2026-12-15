class Solution:
    #难点：回文子串怎么定义
    #思路：可以用二维DP来解决，dp[i][j] = dp[i+1][j+1];也可以用双指针法，左右相等就递归
    #复杂度：第一种方法是时间复杂度o(n^2),空间复杂度o(n^2),第二种方法是o(n^2),o(1)
    def longestPalindrome(self, s: str) -> str:
       n = len(s)
       if n < 2:
           return s
       dp = [[False] * n for _ in range(n)]
       start, max_length = 0, 1
       for i in range(n):
           dp[i][i] = True
           for length in range(2, n + 1):
               for i in range(n - length + 1):
                   j = i + length - 1
                   if s[i] == s[j]:
                       if length <= 3:  #此时首尾相等就是回文串
                           dp[i][j] = True
                        else:
                           dp[i][j] = dp[i + 1][j + 1]
                    if dp[i][j] and length > max_length:
                       max_length = length
                       start = i
        return s[start:start + max_length]

    
    def longestPalindromeindex(self, s: str) -> str:
         if not s:
            return ""
        start, max_length = 0, 1
        def expand_from_center(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return right - left - 1
        for i in range(len(s)):
            len1 = expand_from_center(i, i)
            len2 = expand_from_center(i, i+1)
            max_len = max(len1, len2)
            if max_len > max_length:
                max_length = max_len
                start = i - (max_len - 1)//2
            return s[start:start + max_length]
                           