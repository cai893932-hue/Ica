# Definition for a binary tree node.
from __future__ import annotations
from typing import List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：单靠前序无法唯一定位左右子树（根后面一长串都属于哪边要看中序）；四个边界
    #       pre_start/pre_end/in_start/in_end 随 left_size 同步推进，差一格就越界或漏节点
    # 思路：前序首元素即根；哈希表预存「中序值→下标」O(1) 定位根，左子树节点数 = root_index - in_start，
    #       据此切分四个区间递归构建左右子树（LeetCode 保证节点值互异，故值可作哈希表键）
    # 复杂度：时间 O(n)（每节点建表+访问各一次），空间 O(n)（哈希表 + 递归栈最坏斜树 O(n)）
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        index_map = {val: i for i, val in enumerate(inorder)}

        def build(pre_start, pre_end, in_start, in_end):
            if pre_start > pre_end or in_start > in_end:
                return None
            root_val = preorder[pre_start]
            root = TreeNode(root_val)
            root_index = index_map[root_val]
            left_size = root_index - in_start
            root.left = build(
                pre_start + 1, pre_start + left_size, in_start, root_index - 1
            )
            root.right = build(
                pre_start + left_size + 1, pre_end, root_index + 1, in_end
            )
            return root

        n = len(preorder)
        return build(0, n - 1, 0, n - 1)
