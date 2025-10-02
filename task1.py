import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# --------------------------------
# Побудова графа для візуалізації
# --------------------------------
G = nx.DiGraph()

edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),

    ("Склад 1", "Магазин 1", 15), ("Склад 1", "Магазин 2", 10), ("Склад 1", "Магазин 3", 20),
    ("Склад 2", "Магазин 4", 15), ("Склад 2", "Магазин 5", 10), ("Склад 2", "Магазин 6", 25),
    ("Склад 3", "Магазин 7", 20), ("Склад 3", "Магазин 8", 15), ("Склад 3", "Магазин 9", 10),
    ("Склад 4", "Магазин 10", 20), ("Склад 4", "Магазин 11", 10), ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),  ("Склад 4", "Магазин 14", 10),
]

G.add_weighted_edges_from(edges)

# Позиції вузлів (зверху вниз)
pos = {}
x = 0
for i in range(1, 7):
    pos[f"Магазин {i}"] = (x, 5); 
    x += 1

pos["Склад 1"] = (1, 4)
pos["Склад 2"] = (3, 4)

pos["Термінал 1"] = (1, 3)
pos["Термінал 2"] = (3, 3)

pos["Склад 3"] = (1, 2)
pos["Склад 4"] = (3, 2)

x = 0
for i in range(7, 15):
    pos[f"Магазин {i}"] = (x, 1); 
    x += 1

plt.figure(figsize=(16, 10))

nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue",
        font_size=9, font_weight="bold", arrows=True)

labels = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=8)

plt.title("Логістична мережа: термінали – склади – магазини", fontsize=14, fontweight="bold")
plt.axis("off")
plt.show()


# --------------------------------
# Алгоритм Едмондса-Карпа
# --------------------------------
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True
    while queue:
        u = queue.popleft()
        for v in range(len(capacity_matrix)):
            if not visited[v] and capacity_matrix[u][v] - flow_matrix[u][v] > 0:
                parent[v] = u
                visited[v] = True
                if v == sink:
                    return True
                queue.append(v)
    return False

def edmonds_karp(capacity_matrix, source, sink):
    n = len(capacity_matrix)
    flow_matrix = [[0]*n for _ in range(n)]
    parent = [-1]*n
    max_flow = 0
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity_matrix[u][v] - flow_matrix[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            flow_matrix[u][v] += path_flow
            flow_matrix[v][u] -= path_flow
            v = u
        max_flow += path_flow
    return max_flow, flow_matrix


# --------------------------------
# Індексація вузлів
# --------------------------------
node_names = {
    0:"Super Source", 1:"Термінал 1", 2:"Термінал 2",
    3:"Склад 1", 4:"Склад 2", 5:"Склад 3", 6:"Склад 4",
    7:"Магазин 1", 8:"Магазин 2", 9:"Магазин 3",
    10:"Магазин 4", 11:"Магазин 5", 12:"Магазин 6",
    13:"Магазин 7", 14:"Магазин 8", 15:"Магазин 9",
    16:"Магазин 10", 17:"Магазин 11", 18:"Магазин 12",
    19:"Магазин 13", 20:"Магазин 14", 21:"Super Sink"
}

num_nodes = 22
super_source, super_sink = 0, 21

# Матриця пропускних здатностей
capacity_matrix = [[0]*num_nodes for _ in range(num_nodes)]
capacity_matrix[0][1] = 1000; capacity_matrix[0][2] = 1000
capacity_matrix[1][3] = 25; capacity_matrix[1][4] = 20; capacity_matrix[1][5] = 15
capacity_matrix[2][5] = 15; capacity_matrix[2][6] = 30; capacity_matrix[2][4] = 10
capacity_matrix[3][7] = 15; capacity_matrix[3][8] = 10; capacity_matrix[3][9] = 20
capacity_matrix[4][10] = 15; capacity_matrix[4][11] = 10; capacity_matrix[4][12] = 25
capacity_matrix[5][13] = 20; capacity_matrix[5][14] = 15; capacity_matrix[5][15] = 10
capacity_matrix[6][16] = 20; capacity_matrix[6][17] = 10; capacity_matrix[6][18] = 15
capacity_matrix[6][19] = 5;  capacity_matrix[6][20] = 10
for s in range(7, 21): capacity_matrix[s][21] = 1000

# Запуск
max_flow, flow_matrix = edmonds_karp(capacity_matrix, super_source, super_sink)
print(f"Максимальний потік у мережі: {max_flow}")


# --------------------------------
# Звіт "Термінал -> Магазин"
# --------------------------------
terminals = [1,2]; warehouses = [3,4,5,6]; shops = range(7,21)
print("\nТаблиця фактичних потоків:")
print("{:<12} {:<12} {:<20}".format("Термінал","Магазин","Фактичний Потік"))

for t in terminals:
    for w in warehouses:
        if capacity_matrix[t][w]>0:
            for m in shops:
                if capacity_matrix[w][m]>0:
                    actual_flow = flow_matrix[w][m]
                    print("{:<12} {:<12} {:<20}".format(node_names[t], node_names[m], actual_flow))

# Вузькі місця визначають ефективність усієї системи. Щоб збільшити загальний потік, варто:
# розширити канали від терміналів до складів (особливо «Термінал 1 → Склад 1» і «Термінал 2 → Склад 4»),