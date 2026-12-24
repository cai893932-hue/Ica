# Definition for a binary tree node.

from collections import defaultdict


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：路径只要求「祖先→后代」连续、起点任意，所以不能只从根累加；用根到当前节点的
    #       前缀和之差表示任意祖先→后代段。离开当前节点必须撤销它的前缀和计数，否则左子树
    #       残留的前缀和会被右子树误当成自己的祖先，跨左右子树拼出非法路径。
    # 思路：prefix_count[0]=1 作为「从根开始」的基准；先查 prefix_count[cur-targetSum] 得
    #       以当前节点结尾的路径数，再记入 cur，递归左右子树，回溯时 prefix_count[cur]-=1。
    # 复杂度：时间复杂度 O(n) 每节点访问一次；空间复杂度 O(h)（哈希表与递归栈都只留当前路径，
    #         h 为树高，最坏 O(n)）
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1

        def dfs(node, current_sum):
            if not node:
                return 0
            current_sum += node.val
            result = prefix_count[current_sum - targetSum]
            prefix_count[current_sum] += 1
            result += dfs(node.left, current_sum)
            result += dfs(node.right, current_sum)
            prefix_count[current_sum] -= 1  # 回溯撤销：离开该子树后，其前缀和不再是任何后代的祖先
            return result

        return dfs(root, 0)
