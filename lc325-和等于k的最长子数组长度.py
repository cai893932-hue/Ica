class Solution:
    # 难点：数组初始化为{0,-1},只记首次出现的下标，不覆盖
    # 思路：利用if条件判定,取得首次下标，并达到不覆盖的效果
    # 复杂度：时间复杂度O(n),空间复杂度O(n)
    def maxSubArraylen(self, nums: list[int], k: int) -> int:
        pre_sum = {0: -1}
        curr_sum = 0
        max_len = 0
        for i, num in enumerate(nums):
            curr_sum += num
            if curr_sum - k in pre_sum:
                max_len = max(max_len, i - pre_sum[curr_sum - k])
            if curr_sum not in pre_sum:
                pre_sum[curr_sum] = i
        return max_len
