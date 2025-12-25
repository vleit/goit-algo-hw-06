import networkx as nx
import matplotlib.pyplot as plt


# --Створюємо граф--


#Модель транспортної мережі (вузли — станції, ребра — маршрути між станціями)
G = nx.Graph()

#Додаємо вузли (станції)
stations = [
    "Central", "North", "South", "East", "West",
    "University", "Airport", "Mall", "Park", "Harbor"
]
G.add_nodes_from(stations)

#Додаємо ребра (маршрути між станціями)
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


# --Візуалізація графу--

plt.figure(figsize=(8,6))
pos = nx.spring_layout(G, seed=42) 
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1500, font_size=10, font_weight='bold')
nx.draw_networkx_edges(G, pos, edge_color='gray', width=2)
plt.title("Транспортна мережа міста")
plt.show()


# --Аналіз графу--

num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()
degrees = dict(G.degree())

print(f"Кількість вузлів (станцій): {num_nodes}")
print(f"Кількість ребер (маршрутів): {num_edges}")
print("Ступінь кожного вузла:")
for node, deg in degrees.items():
    print(f"  {node}: {deg}")

#Додатково можна знайти вузли з найбільшим ступенем
max_degree_node = max(degrees, key=degrees.get)
print(f"\nВузол з найбільшим ступенем: {max_degree_node} ({degrees[max_degree_node]})")
