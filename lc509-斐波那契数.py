class Solution:
    # 难点：滚动更新 a, b = b, a + b 依赖 Python 元组赋值「右侧先整体求值」——
    #       若拆成 a=b 再 b=a+b，第二步的 a 已被改掉，结果就错；另一个坑是
    #       return 必须放在循环外，写在循环里第一次迭代就返回，n>=2 恒为 1。
    # 思路：三重解法（朴素递归指数 → 记忆化搜索 O(n) 空间 → 迭代滚动 O(1) 空间），
    #       选迭代：只留前两项 a/b，每轮同步前推，省下整张 memo 表。
    # 复杂度：时间 O(n)，空间 O(1)
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
