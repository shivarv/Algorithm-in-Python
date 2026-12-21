"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
from collections import deque
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if root is None:
            return 
        currentNode:deque = deque()
        currentNode.append(root)
        while currentNode:
            prev: Node = None
            for _ in range(len(currentNode)):
                node:Node = currentNode.popleft()
                if node.left is not None:
                    currentNode.append(node.left)
                if node.right is not None:
                    currentNode.append(node.right)
                if prev is None:
                    prev = node
                    prev.next = None
                else:
                    prev.next = node
                    prev = node
            if prev is not None:
                prev.next = None
        return root