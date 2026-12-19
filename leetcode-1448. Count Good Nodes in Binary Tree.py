# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        self.countGoodNodes(root, -float(inf))
        return self.count

    def countGoodNodes(self, root: TreeNode, max_so_far: int) -> int:
        if root is None: 
            return
        #great >= , question doesnt say it has to be strictly greater
        if root.val >= max_so_far:
            max_so_far = root.val
            self.count += 1
        self.countGoodNodes(root.left, max_so_far)
        self.countGoodNodes(root.right, max_so_far)