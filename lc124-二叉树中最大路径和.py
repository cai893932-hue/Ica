# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    #难点：父节点要和当前节点连成一条线，所以不能分叉，想到了有机化学中化合物的命名；节点值可能为负的条件判定。
    #      max_sum要先定义，作为全局变量，若是直接等于path_sum，只会返回以根节点为拐点的路径和
    #思路：后序遍历，先算左子树的最大值，再算右子树的最大值，最后算当前节点
    #复杂度：时间复杂度O(n),空间复杂度O(h)
    def maxPathSum(self, root: TreeNode | None) -> int:
        max_sum = float('-inf')
        def max_gain(node):
            nonlocal max_sum
            if not node:
                return 0
            left_gain = max(max_gain(node.left), 0)
            right_gain = max(max_gain(node.right), 0)
            path_sum = node.val + left_gain + right_gain
            max_sum = max(max_sum, path_sum)
            return node.val + max(left_gain, right_gain)
        max_gain(root)
        return max_sum