from typing import List


class Solution:
    # 难点：下标不同即不同元素（相同数值也要分别计数）；按位或单调，最大或就是全集的 max_or，无需搜索
    # 思路：n<=16，DFS 逐下标做「不选 / 选」二分支（等价于 bitmask 枚举 0..(1<<n)-1），
    #       沿路径用 |= 累积 current_or，到叶节点若等于 max_or 则计数 +1
    # 复杂度：时间复杂度 O(2^n)（决策树 O(2^(n+1)) 个节点，每节点 O(1)），空间复杂度 O(n)（递归栈）
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        max_or = 0
        for num in nums:
            max_or |= num
        count = 0

        def dfs(index, current_or):
            nonlocal count
            if index == len(nums):
                if current_or == max_or:
                    count += 1
                return
            dfs(index + 1, current_or)
            dfs(index + 1, current_or | nums[index])

        dfs(0, 0)
        return count
