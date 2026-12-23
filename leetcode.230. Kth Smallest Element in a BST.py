# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.k = k
        return self.kthSmallestHelper(root)
    def kthSmallestHelper(self, root: TreeNode | None) -> int:
        # this means we reached the end and no node found 
        if root is None:
            return -1
        left = self.kthSmallestHelper(root.left)
        if left != -1:
            return left
        self.k -= 1
        if self.k == 0:
            return root.val
        return self.kthSmallestHelper(root.right)
