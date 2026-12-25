from collections import defaultdict


class Solution:
    # 难点：nums 含负数和 0，前缀和不再单调，滑动窗口/双指针不成立
    # 思路：设前缀和 S[i] 为 nums[:i+1] 之和，子数组 (j+1..i) 和为 k 等价于 S[i]-S[j]=k；
    #       故遍历到 i 时，以 i 结尾的合法子数组个数 = 此前 S[i]-k 的出现次数。
    #       prefix_count[0]=1 是空前缀基准，覆盖从下标 0 开始的子数组；
    #       与 LC437 不同：数组子数组是连续的，前缀和只累加不撤销，留给后续 i 复用。
    # 复杂度：时间复杂度 O(n)，空间复杂度 O(n)（哈希表存不同前缀和计数）
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1
        current_sum = 0
        count = 0
        for num in nums:
            current_sum += num
            count += prefix_count[current_sum - k]
            prefix_count[current_sum] += 1
        return count
