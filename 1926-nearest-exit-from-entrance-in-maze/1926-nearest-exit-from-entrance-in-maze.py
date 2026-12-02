class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        r, c = entrance

        q = deque([(r, c, 0)])
        maze[r][c] = '+'

        directions = [(1, 0), (-1, 0),
                      (0, 1), (0, -1)]

        while q:
            r, c, steps = q.popleft()

            if steps > 0 and (
                r == 0 or r == m - 1 or
                c == 0 or c == n - 1
            ):
                return steps

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < m and
                    0 <= nc < n and
                    maze[nr][nc] == '.'):

                    maze[nr][nc] = '+'
                    q.append((nr, nc, steps + 1))

        return -1
        