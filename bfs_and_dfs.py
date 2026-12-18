from collections import deque


def bfs(graph, start):
    visited = []
    queue = deque()

    visited.append(start)
    queue.append(start)

    while len(queue) > 0:
        current = queue.popleft()
        print(current, end=" ")

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

def dfs(graph, current, visited):
    visited.append(current)
    print(current, end=" ")

    for neighbour in graph[current]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("BFS traversal:")
bfs(graph, 'A')

print("\n")

print("DFS traversal:")
dfs(graph, 'A', [])
print()                