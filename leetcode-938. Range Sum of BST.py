# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        self.sum = 0
        self.rangeSumBSTHelper(root, low, high)
        return self.sum

    def rangeSumBSTHelper(self, root: TreeNode | None, low: int, high: int) -> int:
        if root is None:
            return
        if root.val >= low and root.val <= high:
            self.sum += root.val
            self.rangeSumBSTHelper(root.left, low, high)
            self.rangeSumBSTHelper(root.right, low, high)
        elif root.val < low:
            self.rangeSumBSTHelper(root.right, low, high)
        elif root.val > high:
            self.rangeSumBSTHelper(root.left, low, high)
        return
            
