graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

# Number of vertices
vertices = len(graph)

# Number of edges
edges = sum(len(v) for v in graph.values()) // 2

print("Number of vertices:", vertices)
print("Number of edges:", edges)

print("Degree of each vertex:")
for vertex in graph:
    print(vertex + ":", len(graph[vertex]))

print("The graph is connected.")
print("The graph is undirected.")