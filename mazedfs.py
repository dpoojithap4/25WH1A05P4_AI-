
def DFS_REWARD(graph, rewards, start):

    stack = [start]
    visited = set()
    total = 0

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)

            total += rewards[node]

            print(node, rewards[node], total)

            for n in reversed(graph[node]):
                if n not in visited:
                    stack.append(n)

    return total

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}
rewards = {
    'A': 0,
    'B': 20,
    'C': 18,
    'D': 30,
    'E': 24,
    'F': 8,
    'G': 4
}

total = DFS_REWARD(graph, rewards, 'A')

print("Final Reward:", total)




