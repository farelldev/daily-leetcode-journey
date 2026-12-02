class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)
        d = [(0, 1), (1, 0), (1, 1), (0, -1), (-1, 0), (-1, -1), (1, -1), (-1, 1)]
        visited = {(0, 0)}

        if grid[0][0] == 1 or grid[n-1][n-1] == 1: return -1
        if n == 1: return 1

        q = deque([[0, 0, 1]])

        while q:
            for _ in range(len(q)):
                curr = q.popleft()
                for x, y in d:
                    if 0<=curr[0]+x<n and 0<=curr[1]+y<n and not grid[curr[0]+x][curr[1]+y] and (curr[0]+x,curr[1]+y) not in visited:
                        coordinate = [curr[0]+x,curr[1]+y]

                        if coordinate == [n-1, n-1]: return curr[2] + 1
                        visited.add(tuple(coordinate))
                        q.append(coordinate + [curr[2]+1])

        return -1