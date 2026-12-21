# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        if root is None:
            return []
        output:list[float] = list()
        currentNode:deque = deque()
        currentNode.append(root) #important step
        while currentNode:
            currentList:list = list()
            for _ in range(len(currentNode)):
                node:TreeNode = currentNode.popleft()
                currentList.append(node.val)
                if node.left is not None:
                    currentNode.append(node.left)
                if node.right is not None:
                    currentNode.append(node.right)
            if len(currentList) != 0:
                output.append(sum(currentList)/ len(currentList))
        return output