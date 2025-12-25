import networkx as nx
from collections import deque


# --Створюємо граф (як у першому прикладі)--

G = nx.Graph()
stations = [
    "Central", "North", "South", "East", "West",
    "University", "Airport", "Mall", "Park", "Harbor"
]
G.add_nodes_from(stations)
edges = [
    ("Central", "North"),
    ("Central", "South"),
    ("Central", "East"),
    ("Central", "West"),
    ("North", "University"),
    ("South", "Airport"),
    ("East", "Mall"),
    ("West", "Park"),
    ("Airport", "Harbor"),
    ("Mall", "Park"),
    ("Park", "Harbor")
]
G.add_edges_from(edges)


# --DFS (пошук у глибину)--

def dfs_path(graph, start, goal, path=None, visited=None):
    if path is None:
        path = [start]
    if visited is None:
        visited = set()
    visited.add(start)
    
    if start == goal:
        return path
    
    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            new_path = dfs_path(graph, neighbor, goal, path + [neighbor], visited)
            if new_path:
                return new_path
    return None


# --BFS (пошук у ширину)--

def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()
    
    while queue:
        current, path = queue.popleft()
        if current == goal:
            return path
        visited.add(current)
        for neighbor in graph.neighbors(current):
            if neighbor not in visited and neighbor not in [p[0] for p in queue]:
                queue.append((neighbor, path + [neighbor]))
    return None


# --Знаходимо шляхи--

start_station = "University"
end_station = "Harbor"

dfs_result = dfs_path(G, start_station, end_station)
bfs_result = bfs_path(G, start_station, end_station)

print(f"DFS шлях від {start_station} до {end_station}: {dfs_result}")
print(f"BFS шлях від {start_station} до {end_station}: {bfs_result}")
