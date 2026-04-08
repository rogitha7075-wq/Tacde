import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("data.csv")

# Create graph
G = nx.Graph()

# Add edges
for index, row in data.iterrows():
    G.add_edge(row['source'], row['target'])

# Draw graph
nx.draw(G, with_labels=True)
plt.show()
clusters = list(nx.connected_components(G))

print("\nFraud Detection:")

for c in clusters:
    if len(c) >= 4:
        print("⚠ Suspicious Network:", c)
