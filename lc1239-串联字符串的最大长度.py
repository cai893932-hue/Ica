class Solution:
    # 难点：子序列要顺序且不能重复
    # 思路：将字母转为位掩码，再回溯枚举所有子集
    # 复杂度：时间复杂度O(2^n)，空间复杂度O(n)
    def maxLength(self, arr: List[str]) -> int:
        masks = []
        for s in arr:
            m = 0
            ok = True
            for ch in s:
                bit = 1 << (ord(ch) - ord("a"))
                if m & bit:
                    ok = False
                    break
                m |= bit
            if ok:
                masks.append(m)
        ans = 0

        def dfs(i, cur_mask, cur_len):
            nonlocal ans
            ans = max(ans, cur_len)
            if i == len(masks):
                return
            if cur_mask & masks[i] == 0:
                dfs(i + 1, cur_mask | masks[i], cur_len + bin(masks[i]).count("1"))
            dfs(i + 1, cur_mask, cur_len)

        dfs(0, 0, 0)
        return ans
