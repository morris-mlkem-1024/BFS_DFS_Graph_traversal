from collections import deque

# Sample Graph
#       A
#      / \
#     B   C
#    / \   \
#   D   E   F

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# 1. BFS Implementation (Uses a Queue)
def bfs(graph, start):
    visited = set()              # Tracks visited nodes
    queue = deque([start])       # Initialize Queue with start node
    visited.add(start)

    print("BFS Traversal:", end=" ")
    while queue:
        current = queue.popleft()  # Dequeue from the front (FIFO)
        print(current, end=" ")

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)  # Enqueue unvisited neighbor
    print()

#  2. DFS Implementation (Uses Stack - Iterative version)
def dfs_iterative(graph, start):
    visited = set()              # Tracks visited nodes
    stack = [start]              # Initialize Stack with start node

    print("DFS Traversal (Iterative):", end=" ")
    while stack:
        current = stack.pop()    # Pop from the top (LIFO)

        if current not in visited:
            visited.add(current)
            print(current, end=" ")

            # Add neighbors in reverse order so smaller nodes are popped first
            for neighbor in reversed(graph[current]):
                if neighbor not in visited:
                    stack.append(neighbor)
    print()

#  3. DFS Implementation (Recursive version)
def dfs_recursive(graph, current, visited=None):
    if visited is None:
        visited = set()

    visited.add(current)
    print(current, end=" ")

    for neighbor in graph[current]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

#  Execution
if __name__ == "__main__":
    bfs(graph, 'A')
    dfs_iterative(graph, 'A')
    print("DFS Traversal (Recursive):", end=" ")
    dfs_recursive(graph, 'A')
    print()
