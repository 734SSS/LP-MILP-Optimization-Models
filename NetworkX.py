import networkx as nx

G = nx.Graph()
print(G)

G.add_node("A")
G.add_node("B")
G.add_node("C")

print(G.nodes)

G.add_edge("A", "B")
G.add_edge("A", "C")
G.add_edge("B", "D")
G.add_edge("C", "D")

print(G.edges)

G = nx.Graph()

G.add_edge("A", "B", weight=3)
G.add_edge("A", "C", weight=1)
G.add_edge("B", "D", weight=6)
G.add_edge("C", "D", weight=2)

print(G["A"]["C"]["weight"])

#shortest path
path=nx.shortest_path(G,"A","D",weight="weight")
path_len =nx.shortest_path_length(G,"A","D",weight="weight")
print(path)
print(path_len)

#max flow
G = nx.DiGraph()

G.add_edge("S", "A", capacity=6)
G.add_edge("S", "B", capacity=4)
G.add_edge("A", "T", capacity=3)
G.add_edge("B", "T", capacity=5)

flow_value, flow_dict = nx.maximum_flow(G, "S", "T")
print(flow_value)


import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_edge("A", "B")
G.add_edge("A", "C")
G.add_edge("B", "D")
G.add_edge("C", "D")

nx.draw(G, with_labels=True)
plt.show()


G = nx.Graph()

G.add_edge("A", "B", weight=3)
G.add_edge("A", "C", weight=1)
G.add_edge("B", "D", weight=6)
G.add_edge("C", "D", weight=2)

pos = nx.spring_layout(G)

nx.draw(G, pos, with_labels=True)

labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.show()



nx.draw(G, with_labels=True, arrows=True)
plt.show()