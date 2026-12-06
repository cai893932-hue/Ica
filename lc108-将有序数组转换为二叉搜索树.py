# Definition for a binary tree node.
from __future__ import annotations


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：升序数组要构出平衡 BST，就得每次选区间中点作根（不是端点），否则退化成链表
    # 思路：中点 mid = left+(right-left)//2 把数组均分，左半递归建左子树、右半递归建右子树；
    #       取中点让树高≈log n，递归深度才是 O(log n)（该写法在 C/Java 里还能防 left+right 整数溢出，Python 整数无上限则无所谓）
    # 复杂度：时间 O(n)——每个元素恰作一次根；空间 O(log n)——平衡树的递归栈深度
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def helper(left, right):
            if left > right:
                return None
            mid = left + (right - left) // 2
            root = TreeNode(nums[mid])
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)
            return root

        return helper(0, len(nums) - 1)
