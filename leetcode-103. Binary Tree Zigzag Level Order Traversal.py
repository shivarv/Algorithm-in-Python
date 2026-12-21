# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        currentItem:deque = deque()
        listOutput:list = list()
        currentItem.append(root)
        i = 0
        while currentItem:
            currentOutputList:list = list()
            for _ in range(len(currentItem)):
                node:TreeNode = currentItem.popleft()
                currentOutputList.append(node.val)
                if node.left is not None:
                    currentItem.append(node.left)
                if node.right is not None:
                    currentItem.append(node.right)
            if len(currentOutputList) != 0:
                if i % 2 == 1:
                    currentOutputList.reverse()
                listOutput.append(currentOutputList)
            i += 1
        return listOutput