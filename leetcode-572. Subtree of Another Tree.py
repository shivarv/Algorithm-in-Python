# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False
        if self.isTreeMatch(root, subRoot) == True:
            return True
        #interesting layer here, we recurse if it's false till root is None
        return (self.isSubtree(root.left, subRoot) or 
                self.isSubtree(root.right, subRoot))


    def isTreeMatch(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if root is None and subRoot is None:
            return True
        if root is None or subRoot is None:
            return False
        if root.val != subRoot.val:
            return False
        return (self.isTreeMatch(root.left, subRoot.left)
                     and self.isTreeMatch(root.right, subRoot.right))
        