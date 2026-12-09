from collections import defaultdict, deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        preReqAdj: dict[int, list[int]] = defaultdict(list)
        processed = 0
        inDegree = [0] * numCourses
        noIndegreeQueue:deque = deque()
        for u,v in prerequisites:
            preReqAdj[u].append(v)
            inDegree[v] += 1
        for course_idx, deg in enumerate(inDegree):
            if deg == 0:
                noIndegreeQueue.append(course_idx)
        while noIndegreeQueue:
            curr = noIndegreeQueue.popleft()
            processed += 1
            for adj in preReqAdj[curr]:
                inDegree[adj] -= 1
                if inDegree[adj] == 0:
                    noIndegreeQueue.append(adj)
        return processed == numCourses

        