class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS,COLS = len(heights), len(heights[0])

        pac,atl = set(), set() # Store the visited cells 

        def dfs(i,j, visited, prevHeight):
            if((i,j) in visited 
                or i < 0 or j < 0 or i >= ROWS or j >= COLS
                or heights[i][j] < prevHeight): return 
            
            visited.add((i,j))

            dfs(i-1,j,visited,heights[i][j])
            dfs(i+1,j,visited,heights[i][j])
            dfs(i,j+1,visited,heights[i][j])
            dfs(i,j-1,visited,heights[i][j])

        for c in range(COLS):
            dfs(0,c, pac, heights[0][c])
            dfs(ROWS-1,c,atl, heights[ROWS-1][c])

        for r in range(ROWS):
            dfs(r,0, pac, heights[r][0])
            dfs(r,COLS-1,atl, heights[r][COLS-1])
        
        res = []

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])

        return res