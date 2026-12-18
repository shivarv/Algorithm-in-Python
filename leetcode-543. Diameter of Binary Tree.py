# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_diameter = 0
        self.findDiameter(root)
        return self.max_diameter
    
    #longest distance between any 2 nodes
    def findDiameter(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        leftHeight = self.findDiameter(root.left)
        rightHeight = self.findDiameter(root.right)
        self.max_diameter = max(self.max_diameter, leftHeight + rightHeight)
        return 1 + max(leftHeight, rightHeight)