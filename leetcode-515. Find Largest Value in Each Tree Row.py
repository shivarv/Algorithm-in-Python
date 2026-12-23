# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        output:list = list()    
        currentNode:deque = deque()
        currentNode.append(root)
        while currentNode:
            currentMax = float('-inf')
            for _ in range(len(currentNode)):
                node:TreeNode = currentNode.popleft()
                if currentMax < node.val:
                    currentMax = node.val
                if node.left is not None:
                    currentNode.append(node.left)
                if node.right is not None:
                    currentNode.append(node.right)
            output.append(currentMax)
        return output