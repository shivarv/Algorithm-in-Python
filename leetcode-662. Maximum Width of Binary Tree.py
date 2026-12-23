# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None:
            return []
        currentNode:deque = deque()
        currentNode.append((root, 1))
        maxVal = 0
        while currentNode:
            firstIndex = currentNode[0][1]
            lastIndex = currentNode[-1][1]
            maxVal = max(maxVal, lastIndex - firstIndex + 1)
            for _ in range(len(currentNode)):
                node, index = currentNode.popleft()
                if node.left is not None:
                    currentNode.append((node.left, index * 2))
                if node.right is not None:
                    currentNode.append((node.right, index * 2 + 1))
        return maxVal