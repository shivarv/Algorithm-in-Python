# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        outputlist = list()
        min_node_count = float('inf')
        max_node_count = float('-inf')
        verticalMap = {}
        currentNode:deque = deque()
        currentNode.append((root, 0))
        while currentNode:
            #this is needed to sort the values
            #lets say node left of root has right child and node right of root has left child, technically the values should be sorted in this case
            level_map = {}
            for _ in range(len(currentNode)):
                node, col = currentNode.popleft()

                if col not in level_map:
                    level_map[col] = list()
                if col < min_node_count:
                    min_node_count = col
                if col > max_node_count:
                    max_node_count = col
                level_map[col].append(node.val)
                if node.left is not None:
                    currentNode.append((node.left, col -1))
                if node.right is not None:
                    currentNode.append((node.right, col + 1))
            #this layer handles the sorting of array in samelevel
            for col, vals in level_map.items():
                if col not in verticalMap:
                    verticalMap[col] = []
                #extend here,not append
                verticalMap[col].extend(sorted(vals))
        for i in range(min_node_count, max_node_count + 1):
            outputlist.append(verticalMap[i])
        return outputlist