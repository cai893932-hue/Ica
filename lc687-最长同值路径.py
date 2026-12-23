# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：路径上每个节点都必须同值，不能像 LC543 那样无条件累加左右子树高度
    # 思路：后序遍历，只在子节点与 node 同值时把子树单边长度 +1 接上来；
    #       用 left_arrow + right_arrow 更新全局最优（经过 node 可左右分叉），
    #       只向父节点返回 max(left_arrow, right_arrow)（单边，不能再带两条分支）
    # 复杂度：时间复杂度 O(n)，空间复杂度 O(h)（h 为树高，递归栈）
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        self.max_length = 0

        def dfs(node):
            if not node:
                return 0
            left_length = dfs(node.left)
            right_length = dfs(node.right)
            left_arrow = right_arrow = 0
            if node.left and node.left.val == node.val:
                left_arrow = left_length + 1
            if node.right and node.right.val == node.val:
                right_arrow = right_length + 1
            self.max_length = max(self.max_length, left_arrow + right_arrow)
            return max(left_arrow, right_arrow)

        dfs(root)
        return self.max_length
