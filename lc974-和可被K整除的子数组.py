class Solution:
    # 难点：子数组和 S[i]-S[j] 可被 k 整除 ⇔ 两端前缀和同余（余数相同），
    #       本题只要配对个数、不需要区间下标，所以用长度为 k 的频次数组按余数分桶即可。
    # 思路：count[0]=1 代表空前缀和 0（统计从 nums[0] 开始的合法子数组）；
    #       每个元素先更新 prefix=(prefix+num)%k，再先 ans+=count[prefix]、后 count[prefix]+=1，
    #       避免把当前前缀和与自己配成空区间。Python 对负数取模恒返回非负余数，天然落入 [0,k-1]。
    # 复杂度：时间 O(n)，每个元素仅一次取余+查询+累加；空间 O(k)，count 桶数等于除数 k。
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count = [0] * k
        count[0] = 1
        prefix = ans = 0
        for num in nums:
            prefix = (prefix + num) % k
            ans += count[prefix]
            count[prefix] += 1
        return ans
