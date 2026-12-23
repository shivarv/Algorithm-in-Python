# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

#rational is start from root, if the p and q are both in lower than root..
# keep goin left to find the common, current is the highest common
# same step for reverse in going right
# in else which means if p is left and q is right or q is left and p is left, then that node is the lca
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        while root:
            if  p.val < root.val and q.val <  root.val:
                root = root.left
            elif  p.val > root.val and q.val > root.val:
                root = root.right
            else:
                return root
        return root