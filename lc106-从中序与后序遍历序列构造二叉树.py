# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # 难点：单靠后序只能确定根，需要借助中序来找出左右子树
    # 思路：后序遍历是左右根，中序遍历是左根右，因此后序遍历的最后一个元素是根，再找出左右子树
    # 复杂度：时间 O(n)——每个节点恰好访问/构造一次；空间 O(n)——哈希表 O(n) + 递归栈最坏 O(n)（斜树）
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        index_map = {val: i for i, val in enumerate(inorder)}

        def build(post_start, post_end, in_start, in_end):
            if post_start > post_end or in_start > in_end:
                return None
            root_val = postorder[post_end]
            root = TreeNode(root_val)
            index = index_map[root_val]
            left_size = index - in_start
            root.left = build(
                post_start, post_start + left_size - 1, in_start, index - 1
            )
            root.right = build(post_start + left_size, post_end - 1, index + 1, in_end)
            return root

        n = len(postorder)
        return build(0, n - 1, 0, n - 1)
