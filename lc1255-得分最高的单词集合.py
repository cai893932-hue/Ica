from collections import Counter


class Solution:
    # 难点：挑一个单词子集，使各字母用量不超过 letters 的供给且总分最大；
    #       同一字母被多个单词共用，选了某词就得扣减剩余供给，回溯时必须撤销
    # 思路：DFS 逐下标「不选 / 选」枚举 2^n 个子集；选前用 Counter 检查
    #       word_cnt[c] <= letter_cnt[c] 剪枝，可行则扣减计数、递归并累加该词得分，
    #       返回后恢复计数（回溯撤销），保证各分支互不污染
    # 复杂度：时间 O(2^n · L)（L 为单词平均长度，用于构造 Counter 与核对字母；
    #       也可用 26 位 bitmask 预处理降至 O(2^n + nL)）；空间 O(n + 26)（递归深度 + 计数表）
    def maxScoreWords(
        self, words: list[str], letters: list[str], score: list[int]
    ) -> int:
        letter_cnt = Counter(letters)

        def backtrack(i):
            if i == len(words):
                return 0
            res = backtrack(i + 1)
            word_cnt = Counter(words[i])
            if all(word_cnt[c] <= letter_cnt[c] for c in word_cnt):
                for c in words[i]:
                    letter_cnt[c] -= 1
                res = max(
                    res,
                    backtrack(i + 1)
                    + sum(score[ord(c) - ord("a")] * word_cnt[c] for c in word_cnt),
                )
                for c in word_cnt:
                    letter_cnt[c] += word_cnt[c]
            return res

        return backtrack(0)
