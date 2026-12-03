# Definition for a binary tree node.

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：不能用「右子节点优先」DFS——同一层最右的可见节点，可能被更浅层左侧节点的右子树遮住；BFS 按层推进才稳
    # 思路：层序遍历，用 size = len(queue) 锁定当前层节点数，只把这一层的最后一个节点收进结果
    # 复杂度：时间 O(n) 每节点入出队一次；空间 O(w) w 为最大层宽（最坏 O(n)）
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([root])
        res = []
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if i == size - 1:
                    res.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return res
