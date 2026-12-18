# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        return self.heightMethod(root) != -1
        
    def heightMethod(self, root:TreeNode | None) -> int:
        if root is None:
            return 0
        leftHeight = self.heightMethod(root.left)
        rightHeight = self.heightMethod(root.right)
        if leftHeight == - 1 or rightHeight == -1:
            return -1
        if abs(leftHeight - rightHeight) > 1:
            return -1
        return 1 + max(leftHeight, rightHeight)