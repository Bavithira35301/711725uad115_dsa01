from collections import deque


def num_islands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == "1":
                count += 1

                queue = deque()
                queue.append((r, c))

                # Mark as visited
                grid[r][c] = "0"

                while queue:
                    x, y = queue.popleft()

                    # Four directions
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        nr = x + dx
                        nc = y + dy

                        if (0 <= nr < rows and
                            0 <= nc < cols and
                            grid[nr][nc] == "1"):

                            grid[nr][nc] = "0"
                            queue.append((nr, nc))

    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"]
]

print(num_islands(grid))