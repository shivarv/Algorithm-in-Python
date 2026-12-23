# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.isValidBSTHelper(root , float('-inf'), float('inf'))
    def isValidBSTHelper(self, root:TreeNode | None, minVal, maxVal) -> bool:
        if root is None:
            return True
        if root.val <= minVal or root.val >= maxVal:
            return False
        return (self.isValidBSTHelper(root.left, minVal, root.val) and
                self.isValidBSTHelper(root.right, root.val, maxVal))