class Solution:
    # 难点：保证子数组的存在同时，任意两个元素按位与结果为0
    # 思路：滑动窗口+位运算
    # 复杂度：时间复杂度O(N),空间复杂度O(1)
    def longestNiceSubarray(self, nums: list[int]) -> int:
        ans = 0
        mask = 0
        left = 0
        for right, x in enumerate(nums):
            while mask & x:
                mask ^= nums[left]
                left += 1
            mask |= x
            ans = max(ans, right - left + 1)
        return ans
