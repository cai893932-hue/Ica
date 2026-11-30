from __future__ import annotations
from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：中序遍历天然升序，数到第 k 个即答案；递归数够 k 个后要停止继续深入（剪枝）
    # 思路：递归中序遍历，访问节点时计数，第 k 个即答案；另附显式栈的迭代中序写法对比
    # 复杂度：时间 O(h+k)（只走到第 k 个节点所在深度），空间 O(h)（递归栈/显式栈深）
    # 注：iterkthSmallest 为本地对比学习用，LeetCode 只调用 kthSmallest
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        self.result = 0

        def inorder(node: Optional[TreeNode]) -> None:
            if not node or self.count >= k:
                return
            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.result = node.val
                return
            inorder(node.right)

        inorder(root)
        return self.result

    def iterkthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # 迭代中序：一路压左链，弹出即"访问"，访问够 k 个就返回
        stack: list[TreeNode] = []
        curr = root
        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val
            curr = curr.right
        return -1
