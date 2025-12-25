import networkx as nx
import matplotlib.pyplot as plt
import heapq


# --Створюємо граф з вагами--

G = nx.Graph()

stations = [
    "Central", "North", "South", "East", "West",
    "University", "Airport", "Mall", "Park", "Harbor"
]
G.add_nodes_from(stations)

#Ребра з вагами (наприклад, відстань у км)
edges_with_weights = [
    ("Central", "North", 2),
    ("Central", "South", 3),
    ("Central", "East", 4),
    ("Central", "West", 5),
    ("North", "University", 1),
    ("South", "Airport", 6),
    ("East", "Mall", 2),
    ("West", "Park", 3),
    ("Airport", "Harbor", 4),
    ("Mall", "Park", 2),
    ("Park", "Harbor", 3)
]
G.add_weighted_edges_from(edges_with_weights)


# --Алгоритм Дейкстри--

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.nodes}
    previous = {node: None for node in graph.nodes}
    distances[start] = 0
    queue = [(0, start)]
    
    while queue:
        current_distance, current_node = heapq.heappop(queue)
        
        if current_distance > distances[current_node]:
            continue
        
        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]['weight']
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (distance, neighbor))
    
    return distances, previous


# --Відновлення шляху--

def get_path(previous, start, end):
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    if path[0] == start:
        return path
    return None


# --Знаходимо найкоротші шляхи між всіма вершинами--

all_shortest_paths = {}
for node in G.nodes:
    distances, previous = dijkstra(G, node)
    paths_from_node = {}
    for target in G.nodes:
        if node != target:
            path = get_path(previous, node, target)
            paths_from_node[target] = (path, distances[target])
    all_shortest_paths[node] = paths_from_node


# --Вивід прикладу найкоротших шляхів--

for start, paths in all_shortest_paths.items():
    print(f"\nНайкоротші шляхи від {start}:")
    for end, (path, dist) in paths.items():
        print(f"  До {end}: шлях {path}, відстань {dist}")


# --Візуалізація графа з вагами--

plt.figure(figsize=(10,7))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_color='lightgreen', node_size=1500, font_weight='bold')
nx.draw_networkx_edges(G, pos, width=2)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Транспортна мережа з вагами ребер")
plt.show()
