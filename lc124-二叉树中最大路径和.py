# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    #难点：递归向上返回的只能是"单边最大贡献"——从当前节点往下最多带一条分支，
    #      否则到父节点就分叉成 Y 形、不再是路径；而"经过当前节点的最优路径"可以左右都算，
    #      所以在内部用 path_sum 更新答案、却不把它返回。节点可为负，用 max(...,0) 丢弃负贡献。
    #      max_sum 是外层函数的局部变量（闭包），靠 nonlocal 在递归里改写；若误当全局变量或在内部重置，
    #      会丢掉跨子树的全局最优（只剩以根为拐点的路径）。
    #思路：后序遍历——先拿左右子树的单边最大贡献，path_sum=当前值+左+右 更新全局答案，
    #      再 return 当前值+max(左,右) 给父节点（只带单边）。
    #复杂度：时间复杂度 O(n)，空间复杂度 O(h)（递归栈，斜树最坏 O(n)）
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