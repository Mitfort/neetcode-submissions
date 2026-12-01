class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = defaultdict(list)
        
        for pre in prerequisites:
            # We can do that bcs all prerequisites pairs are unique 
            courses[pre[0]].append(pre[1])  

        visiting = set()

        def dfs(crs):
            if crs in visiting:
                return False # CYCLE 

            if courses[crs] == []:
                return True 

            visiting.add(crs)

            for pre in courses[crs]:
                if not dfs(pre):
                    return False 

            visiting.remove(crs)
            courses[crs] = []

            return True 


        for crs in range(numCourses):
            if not dfs(crs):
                return False 

        return True 

        