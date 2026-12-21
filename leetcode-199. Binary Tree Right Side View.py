# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        output:list = list()
        if root is None:
            return output
        currentIterationNode: deque = deque()
        currentIterationNode.append(root)
        while currentIterationNode:
            currentList: list = list()
            for _ in range(len(currentIterationNode)):
                node:TreeNode = currentIterationNode.popleft()
                currentList.append(node.val)
                if node.left is not None:
                    currentIterationNode.append(node.left)
                if node.right is not None:
                    currentIterationNode.append(node.right)
            if len(currentList) != 0:
                output.append(currentList[-1])
        return output