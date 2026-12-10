class Solution:
    WHITE = 0
    GREY = 1
    BLACK = 2
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        colorState:list = [0] * len(graph)
        safe_nodes = []
        for i in range(len(graph)):
            if self.isSafe(graph, i, colorState) == True:
                safe_nodes.append(i)
        return safe_nodes

    def isSafe(self, graph, index, colorState) -> bool:
        if colorState[index] != self.WHITE:
            return colorState[index] == self.BLACK
        colorState[index] = self.GREY
        for neighbor in graph[index]:
            if not self.isSafe(graph, neighbor, colorState):
                return False
        colorState[index] = self.BLACK
        return True

        