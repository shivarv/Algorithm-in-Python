from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj: dict[int, list[int]] = defaultdict(list) 
        state:list = [0] * numCourses
        order:list = []
        for u, v in prerequisites:
            adj[v].append(u) #becz v is prerequisite of u
        
        for i in range(numCourses):
            if state[i] == 0:
                if self.checkForLoops(i, state, adj, order) == True:
                    return []
        return order[::-1] # reversing and sending it

    def checkForLoops(self,i: int, state: list[int], adj: dict[int, list[int]], order: list) -> bool:
        state[i] = 1
        for adjV in adj[i]:
            if state[adjV] == 1 :
                return True
            elif state[adjV] == 0:
                if self.checkForLoops(adjV, state, adj, order):
                    return True
        state[i] = 2
        order.append(i)
        return False
