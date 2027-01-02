from typing import List


class Solution:
    # 难点：选出的多个字符串两两不能有公共字母，且单个字符串内部也不能自带重复字母
    # 思路：先把每个无内部重复的字符串压成 26 位掩码（自带重复的词须整词剔除，位压不出重复），
    #       再 DFS 逐下标「选/不选」枚举子集，用 (cur & m) == 0 判互斥、cur | m 累积新状态
    # 复杂度：设有效词数 m、总字符数 L，时间 O(L + 2^m)，空间 O(m)（masks 与递归栈）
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
