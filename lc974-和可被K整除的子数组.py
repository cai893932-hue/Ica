class Solution:
    # 难点：如何遍历并构造满足子数组的列表，列表的初始化
    # 思路：用哈希表先存着，自身能被整除，那么在此基础上进行sum达到要求，先算达到要求的，再计算
    # 复杂度：时间复杂度O(n),空间复杂度O(k)
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        count = [0] * k
        count[0] = 1
        prefix = ans = 0
        for i in nums:
            prefix = (prefix + x) % k
            ans += count[prefix]
            count[prefix] += 1
        return ans
