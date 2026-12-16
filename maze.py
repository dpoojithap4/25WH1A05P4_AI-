
from collections import deque

maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

queue = deque([(start, [start])])
visited = {start}

while queue:
    current, path = queue.popleft()

    if current == goal:
        print("Shortest Path:", path)
        print("Total Cost:", len(path) - 1)
        break

    x, y = current

    for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        nx = x + dx
        ny = y + dy

        if (0 <= nx < 5 and 0 <= ny < 5
            and maze[nx][ny] == 0
            and (nx, ny) not in visited):

            visited.add((nx, ny))
            queue.append(((nx, ny), path + [(nx, ny)]))

else:
    print("No path found!")

