from __future__ import annotations


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点： BST 不只要求「左 < 根 < 右」（那只比较了父子），而是整棵左子树都 < 根 < 整棵右子树。
    #      例如 [5,4,6,None,None,7,8]：6 的左子 7 > 5，只比父子会误判为 BST。
    # 思路：解法一中序——左根右遍历结果必须严格递增，用 self.prev 记录上一个值；
    #      解法二递归上下界——每个节点值必须落在开区间 (lower, upper) 内，向左收紧上界、向右收紧下界。
    # 复杂度：时间 O(n)，空间 O(h)（h 为树高，递归栈；中序最坏 O(n) 斜树）
    # 说明：LeetCode 只调用入口 isValidBST；isValidBST_bounds 是本地对比学习用，手动调用。
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.prev = float("-inf")

        def inorder(node):
            if node is None:
                return True
            if not inorder(node.left):
                return False
            if node.val <= self.prev:
                return False
            self.prev = node.val
            return inorder(node.right)

        return inorder(root)

    def isValidBST_bounds(self, root: TreeNode | None) -> bool:
        def validate(node, lower=float("-inf"), upper=float("inf")):
            if node is None:
                return True
            val = node.val
            if val <= lower or val >= upper:
                return False
            if not validate(node.left, lower, val):
                return False
            if not validate(node.right, val, upper):
                return False
            return True

        return validate(root)
