class Solution:
    # 难点：下标不同，可认为是不同元素，因此需要记下标
    # 思路：观察到n<=16,直接dfs枚举
    # 复杂度：时间复杂度O(2^n),空间复杂度O(n)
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
