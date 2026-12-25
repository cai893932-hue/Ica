from collections import defaultdict


class Solution:
    # 难点：遍历节点的返回值难以达到实际所需目标值，数组可能包含负数和0,不能用双指针法
    # 思路：前缀和+哈希表解决
    # 复杂度：时间复杂度O(n),空间复杂度O(n)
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
