# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        left_h = self.get_left_height(root)
        right_h = self.get_right_height(root)

        # If heights match, this is a perfect binary tree: 2^h - 1 nodes
        if left_h == right_h:
            return (1 << left_h) - 1

        # Otherwise, recurse on both subtrees
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)

    def get_left_height(self, node: Optional[TreeNode]) -> int:
        height = 0
        while node is not None:
            height += 1
            node = node.left
        return height

    def get_right_height(self, node: Optional[TreeNode]) -> int:
        height = 0
        while node is not None:
            height += 1
            node = node.right
        return height

###another solution
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        leftHeight = self.height(root, False)
        rightHeight = self.height(root, True)
        if leftHeight == rightHeight:
            return 2 ** leftHeight - 1
        #trickypart
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
        
    def height(self, root: TreeNode, isRight: bool):
        currentHeight = 0
        while root is not None:
            if isRight == False:
                root = root.left
            else:
                root = root.right
            currentHeight += 1
        return currentHeight   


## lil bad algo
 def countNodes(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return (1 + self.countNodes(root.left) + 
        self.countNodes(root.right))     