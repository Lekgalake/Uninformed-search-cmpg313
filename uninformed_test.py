import networkx as nx
import matplotlib.pyplot as plt
from bfs import bfs
from dfs import dfs
import importlib
iddfs_module = importlib.import_module("id-dfs")
iddfs = iddfs_module.iddfs


# Your graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

# Create directed graph
G = nx.DiGraph()

# Add edges
for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

# Draw
plt.figure(figsize=(6, 5))
# Hierarchical layout for a clearer tree structure
pos = {
    'A': (0, 3),
    'B': (-1, 2), 'C': (1, 2),
    'D': (-1.5, 1), 'E': (-0.5, 1), 'F': (1.5, 1),
    'G': (-0.5, 0)
}

nx.draw(
    G, pos,
    with_labels=True,
    node_color='#A0CBE8',
    node_size=2500,
    font_size=14,
    font_weight='bold',
    edge_color='gray',
    width=2,
    arrowsize=20,
    connectionstyle='arc3,rad=0.1'
)

plt.title("Graph Representation")
plt.savefig('graph_visualization.png')
plt.show()

print("BFS:", bfs(graph, 'A')) 
print("DFS:", dfs(graph, 'A'))
print("IDDFS:", iddfs(graph, 'A', 3))