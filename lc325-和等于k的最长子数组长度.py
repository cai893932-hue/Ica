class Solution:
    # 难点：1) 空前缀和 0 必须记在下标 -1，才能统计从 nums[0] 开始的子数组；
    #       2) 同一前缀和只保留最早下标，若覆盖，后续本可更长的区间就会变短。
    # 思路：S[i]-S[j]=k，故查 curr_sum-k 的最早下标 j，用 i-j 更新答案；
    #       必须先查询、后登记 curr_sum，且仅当它未出现时才记入 i，保证绝不覆盖。
    # 复杂度：时间 O(n)，每个元素只查询/登记一次；空间 O(n)，最多存 n+1 个前缀和。
    def maxSubArrayLen(self, nums: list[int], k: int) -> int:
        first_index = {0: -1}
        curr_sum = 0
        max_len = 0
        for i, num in enumerate(nums):
            curr_sum += num
            if curr_sum - k in first_index:
                max_len = max(max_len, i - first_index[curr_sum - k])
            if curr_sum not in first_index:
                first_index[curr_sum] = i
        return max_len
