# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif  key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            succ = self.findSucc(root)
            root.val = succ.val
            root.right = self.deleteNode(root.right, succ.val)
        return root
    
    def findSucc(self, root: TreeNode):
        root = root.right
        while root is not None and root.left is not None:
            root = root.left
        return root