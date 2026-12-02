# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    # 难点：出口 root == p/q 是「找到即返回」——p/q 互为祖先时提前截断，
    #       不必继续下探；只有 left、right 都非空才说明 p/q 分居两侧，
    #       当前节点才是 LCA；单侧非空直接把结果上抛（祖先链上的节点）
    # 思路：后序遍历自底向上（左右中）递归查找
    # 复杂度：时间 O(n)，n 是节点数；空间 O(h)，h 是树高（递归栈深，斜树最坏 O(n)）
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        if not root or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        return left or right
