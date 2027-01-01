class Solution:
    # 难点：在16个单词中选或不选，最终得出最大值
    # 思路：16个单词不多，直接遍历
    # 复杂度：O(2^n)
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
                    letter_cnt[c] += 1
            return res

        return backtrack(0)
