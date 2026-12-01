# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：必须以「叶子节点」（左右均空）为判定终点——不能用 not root 当成功出口，
    # 否则只剩半条路径（某子树为空）也会误判 True；空树恒 False
    # 思路：目标值逐层减去当前节点值往下传，到叶子时比较剩余值是否恰好归零
    # 复杂度：时间 O(n) 每节点访问一次；空间 O(h) 递归栈深
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False
        if not root.left and not root.right:
            return root.val == targetSum
        remaining_sum = targetSum - root.val
        return self.hasPathSum(root.left, remaining_sum) or self.hasPathSum(
            root.right, remaining_sum
        )
