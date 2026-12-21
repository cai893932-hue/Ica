# Definition for a binary tree node.
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    #难点：直径可能藏在任意一棵子树里；给父节点用的单边高度不能带两条分支
    #思路：后序分别求左右单边高度，用 left+right 更新全局直径，只返回 1+max(left,right)
    #复杂度：时间复杂度是o(n),空间复杂度是o(h)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def max_gain(node):
            if not node:
                return 0
            left = max_gain(node.left)
            right = max_gain(node.right)
            self.ans = max(self.ans, left + right)
            return 1 + max(left, right)
        max_gain(root)
        return self.ans