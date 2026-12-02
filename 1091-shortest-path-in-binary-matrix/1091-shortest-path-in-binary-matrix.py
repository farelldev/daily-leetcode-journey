class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)
        d = [(0, 1), (1, 0), (1, 1), (0, -1), (-1, 0), (-1, -1), (1, -1), (-1, 1)]

        if grid[0][0] == 1 or grid[n-1][n-1] == 1: return -1
        if n == 1: return 1

        q = deque([[0, 0, 1]])

        while q:
            for _ in range(len(q)):
                curr = q.popleft()
                for x, y in d:
                    if 0<=curr[0]+x<n and 0<=curr[1]+y<n and not grid[curr[0]+x][curr[1]+y]:
                        coor = [curr[0]+x,curr[1]+y]

                        grid[coor[0]][coor[1]] = 1
                        if coor == [n-1, n-1]: return curr[2] + 1
                        q.append(coor + [curr[2]+1])

        return -1